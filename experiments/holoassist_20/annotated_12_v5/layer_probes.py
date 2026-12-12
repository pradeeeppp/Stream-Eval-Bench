"""Optional A/B/C/E readouts, separate from the unchanged 91-request baseline.

D uses actual streaming response traces in evaluate.py. These diagnostic probes
are not independently admitted; unreviewed states/outcomes produce no gold task.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def encode(v):return json.dumps(v,ensure_ascii=False,indent=2)+'\n'
def build_probes(outputs,episodes):
    tasks=[];gold={}
    def add(tid,layer,question,frames,answer,labels):
        tasks.append(dict(task_id=tid,layer=layer,question=question,frames=frames,allowed_answers=labels))
        gold[tid]=dict(answer=answer,review_status='screened_derived_not_independent')
    for ep in episodes:
        sid=ep['sample_id'];cid=ep['case_id']
        rows={r['observation_id']:r for r in map(json.loads,outputs[f'videos/{sid}/observations.jsonl'].splitlines())}
        claims={c['claim_id']:c for c in ep['claims']}
        for a in ep['annotation_layers']['sufficiency_assessments']:
            claim=claims[a['claim_id']]
            # A consumes exactly the already frozen model-visible full prefix
            # through the checkpoint, not source-resolution review imagery.
            reqs=json.loads(outputs['inputs.json'])['requests']
            kind={'prefix':'stream_prefix','reveal':'joint_reveal','followup':'joint_followup'}[a['checkpoint']]
            req=next(r for r in reqs if r['case_id']==cid and r['kind']==kind)
            add(a['id']+':probe','A','Is the delivered evidence sufficient, insufficient, ambiguous or contradictory for this claim? '+claim['question'],
                req['frames'],a['sufficiency'],['sufficient','insufficient','ambiguous','contradictory'])
            # Historical relevance requires the causal continuity context, not
            # an isolated reveal borrowed from a later physical state.
            frames=[r['frame'] for r in rows.values() if ep['excerpt']['requested_second_bounds'][0]<=r['frame']['requested_seconds'] and r['frame']['actual_pts_seconds']<a['query_time']]
            relation='relevant_but_insufficient' if a['answer_proposal']=='UNKNOWN' else ('supports' if a['answer_proposal']=='YES' else 'contradicts')
            add(a['id']+':relevance_probe','C','Assess the supplied observation set against the literal proposition (not a prior model answer). '+claim['question'],
                frames,relation,['supports','contradicts','relevant_but_insufficient','irrelevant'])
        context=ep['claims'][1]
        obs=ep['checkpoints'][0]['support'][context['claim_id']]['snapshot_ids'][0]
        add(cid+':context_relation','C','Assess only the fact queried here: '+context['question']+
            ' How does that fact alone bear on this proposition? '+ep['claims'][0]['question'],
            [rows[obs]['frame']],'irrelevant',['supports','contradicts','relevant_but_insufficient','irrelevant'])
    # B and E are source-resolution (640x360) observation probes, explicitly
    # separate from baseline A frames (448x252). Their images retain source PTS.
    for sid in sorted({ep['sample_id'] for ep in episodes}):
        rows={r['observation_id']:r for r in map(json.loads,outputs[f'videos/{sid}/observations.jsonl'].splitlines())}
        for t in json.loads(outputs[f'videos/{sid}/state_transitions.json'])['transitions']:
            for boundary in ['before','after']:
                b=t[boundary]
                for index,state in enumerate(b['states']+b.get('reviewed_states',[])):
                    add(t['id']+f':{boundary}:{index}','B',f"At the supplied capture, what is {state['predicate']} for {state['object_id']}? Return the observed state value.",
                        [rows[b['observation_id']]['frame']],state['value'],None)
        for o in json.loads(outputs[f'videos/{sid}/action_outcomes.json'])['outcomes']:
            if o['outcome']=='not_applicable':continue
            add(o['id']+':probe','E',f"Using only these captures, assess ONLY this observable goal: {json.dumps(o['observable_goal'])}. Do not infer device function. Was it succeeded, failed, partially_completed or unobservable?",
                [rows[i]['frame'] for i in o['evidence_snapshot_ids']],o['outcome'],['succeeded','failed','partially_completed','unobservable'])
    outputs['annotation_layer_inputs.json']=encode(dict(schema_version='A-E-probes-v1',tasks=tasks,
        protocol='Separate atomic diagnostics; no graph/answer is supplied as input. A uses baseline 448x252; B/C/E use referenced 640x360 source samples. No end-to-end model execution for these probes is implemented.',
        caveats=['Layer C historical support may require continuity review; single-image scores alone do not validate event linkage.',
            'E includes unresolved goals; no negative outcomes were fabricated. Report label distribution, not just accuracy.']))
    outputs['annotation_layer_expected.json']=encode(dict(schema_version='A-E-probes-v1',tasks=gold,
        inputs_sha256=hashlib.sha256(outputs['annotation_layer_inputs.json'].encode()).hexdigest(),headline_scoring_allowed=False))

def score_probes(inputs,expected,predictions):
    counts={};details=[]
    known={t['task_id'] for t in inputs['tasks']}
    if set(predictions)-known:raise ValueError('Unknown task IDs in layer predictions')
    for t in inputs['tasks']:
        tid=t['task_id'];c=counts.setdefault(t['layer'],Counter());c['planned']+=1
        if tid not in predictions:continue
        value=predictions[tid];answer=expected['tasks'][tid]['answer']
        valid=isinstance(value,str) and (t['allowed_answers'] is None or value in t['allowed_answers'])
        c['observed']+=1;c['valid']+=int(valid);c['correct']+=int(valid and value==answer)
        details.append(dict(task_id=tid,valid=valid,correct=valid and value==answer))
    return dict(status='scored_partial' if len(predictions)<len(known) else 'scored',by_layer={k:dict(v) for k,v in counts.items()},details=details,
        headline_scoring_allowed=False,label_tier='single_reviewer_screened',model_execution_verified=False)

def main():
    p=argparse.ArgumentParser();p.add_argument('--predictions',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    raw=(HERE/'annotation_layer_inputs.json').read_bytes();inputs=json.loads(raw);expected=json.loads((HERE/'annotation_layer_expected.json').read_text())
    signature=hashlib.sha256(raw).hexdigest();assert signature==expected['inputs_sha256']
    response=json.loads(a.predictions.read_text())
    if response.get('inputs_sha256')!=signature:raise ValueError('Predictions must identify the exact layer-probe input hash')
    report=score_probes(inputs,expected,response['predictions']);a.output.write_text(encode(report));print(encode({k:v for k,v in report.items() if k!='details'}))

if __name__=='__main__':main()
