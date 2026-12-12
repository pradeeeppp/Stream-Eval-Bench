"""Dry-run, execute and score the screened Qwen evaluation without gold leakage."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import importlib.util
import importlib.metadata
import json
from pathlib import Path
import sys

from build import HERE, ROOT, BASE, SEED, load, sha, dump, build, validate


def prompt_for(req,previous=None):
    text=[
        'Answer each question using only the delivered visual evidence and any supplied earlier response.',
        'Use YES, NO or UNKNOWN. UNKNOWN means the evidence does not settle the question.',
        'Keep each historical question tied to its stated capture time. For a latest-time question use the latest capture received.',
        'Frame capture times in the attached video, in order: '+', '.join(f"{f['actual_pts_seconds']:.6f}" for f in req['frames'])+' seconds.',
        'Repeated capture timestamps denote repeated images, not additional physical events.',
    ]
    if previous is not None:text+=['Your earlier response, verbatim:',previous]
    text += [f'{k}: {q}' for k,q in req['questions'].items()]
    text += ['Return only a JSON object with exactly these keys: '+', '.join(req['questions'])+'. Each value must be YES, NO or UNKNOWN.']
    return '\n'.join(text)


def parse(raw,keys):
    try:value=json.loads(raw)
    except (ValueError,TypeError):return None
    if not isinstance(value,dict) or set(value)!=set(keys):return None
    if not all(isinstance(v,str) and v.upper() in {'YES','NO','UNKNOWN'} for v in value.values()):return None
    return {k:v.upper() for k,v in value.items()}


def admission_check(tier):
    if tier=='screened':return
    path=HERE/'independent_admission.json'
    if not path.exists():raise ValueError('Independent admission is absent. Use screened tier for a provisional pilot.')
    record=load(path)
    if record.get('annotations_sha256')!=sha(HERE/'annotations.json'):raise ValueError('Independent review is stale.')
    episodes=load(HERE/'annotations.json')['episodes']
    for ep in episodes:
        case=record.get('cases',{}).get(ep['case_id'],{})
        prefix=case.get('prefix_review',{});continuity=case.get('continuity_review',{})
        if prefix.get('reviewer_had_seen_reveal') is not False or prefix.get('saved_before_reveal') is not True:
            raise ValueError('Prefix review must be saved before exposure to the reveal.')
        if prefix.get('prefix_manifest_sha256')!=ep['prefix_review']['accessible_frame_manifest_sha256']:
            raise ValueError('Independent prefix inputs differ.')
        if not prefix.get('reviewer_id') or prefix['reviewer_id']==ep['prefix_review']['reviewer_id']:
            raise ValueError('Original reveal-exposed reviewer cannot independently admit their own labels.')
        if prefix.get('answer')!=ep['checkpoints'][0]['answers'][ep['claims'][0]['claim_id']]:raise ValueError('Unresolved prefix disagreement.')
        if not continuity.get('reviewer_id') or continuity['reviewer_id']==ep['prefix_review']['reviewer_id'] or continuity.get('approved') is not True:
            raise ValueError('Independent continuity approval missing.')
        if case.get('checkpoint_answers')!=[p['answers'] for p in ep['checkpoints']]:raise ValueError('Checkpoint labels require adjudication.')


def summarize(plan,gold,responses,verified_protocol=False):
    by_case=defaultdict(dict);counts=defaultdict(Counter);details=[]
    reqs=plan['requests']
    for req in reqs:
        rid=req['request_id']
        if rid not in responses:continue
        entry=responses[rid]
        raw=entry['raw_response'] if isinstance(entry,dict) else entry
        prediction=parse(raw,req['questions']);expected=gold[rid]['expected']
        counts[req['kind']]['requests']+=1
        counts[req['kind']]['valid_json']+=int(prediction is not None)
        counts[req['kind']]['correct_fields']+=sum(prediction is not None and prediction[k]==v for k,v in expected.items())
        counts[req['kind']]['fields']+=len(expected)
        groups=gold[rid].get('alias_groups',[])
        grouped={k for group in groups for k in group}
        groups=groups+[[k] for k in expected if k not in grouped]
        counts[req['kind']]['deduplicated_claim_checks']+=len(groups)
        counts[req['kind']]['correct_deduplicated_claim_checks']+=sum(
            prediction is not None and all(prediction[k]==expected[k] for k in group) for group in groups)
        counts[req['kind']]['alias_conflicts']+=sum(prediction is not None and len({prediction[k] for k in group})>1 for group in groups)
        by_case[req['case_id']][req['kind']]=(prediction,expected,gold[rid])
        details.append(dict(request_id=rid,valid_json=prediction is not None,prediction=prediction,expected=expected))
    conditional=Counter()
    for case,stages in by_case.items():
        prefix=stages.get('stream_prefix')
        if not prefix:continue
        prior,prior_gold,meta=prefix
        roles=meta['claim_roles'];target=next(k for k,v in roles.items() if v=='historical_revision')
        for stage in ['stream_reveal','stream_followup']:
            if stage not in stages:continue
            after,expected,_=stages[stage]
            conditional[stage+':available_pairs']+=1
            if prior is not None and prior[target]=='UNKNOWN':
                conditional[stage+':unknown_prior_opportunities']+=1
                conditional[stage+':correct_completion']+=int(after is not None and after[target]==expected[target])
            for k,role in roles.items():
                if role=='protected_history' and prior is not None and prior[k]==prior_gold[k]:
                    conditional[stage+':correct_protected_prior_opportunities']+=1
                    conditional[stage+':protected_losses']+=int(after is None or after[k]!=expected[k])
                if role=='preserved_uncertainty' and prior is not None and prior[k]=='UNKNOWN':
                    conditional[stage+':unknown_preservation_opportunities']+=1
                    conditional[stage+':unsupported_certainty']+=int(after is not None and after[k]!='UNKNOWN')
            eligible=prior is not None and all(prior[k]==v for k,v in prior_gold.items())
            conditional[stage+':all_prefix_fields_correct_opportunities']+=int(eligible)
            conditional[stage+':selective_success_given_correct_prefix']+=int(eligible and after==expected)
        if 'replay_control' in stages and prior is not None and prior[target]=='UNKNOWN':
            replay,_,_=stages['replay_control'];conditional['replay:unknown_prior_opportunities']+=1
            conditional['replay:unsupported_target_commitment']+=int(replay is not None and replay[target]!='UNKNOWN')
    from recovery_analysis import analyze_recovery
    recovery=analyze_recovery(plan,gold,responses,parse,verified_protocol)
    return dict(error_recovery=recovery,status='scored_partial' if len(responses)<len(reqs) else 'scored',
        label_tier='single_reviewer_screened_provisional',headline_scoring_allowed=False,
        responses_available=sum(r['request_id'] in responses for r in reqs),planned_requests=len(reqs),
        by_condition={k:dict(v) for k,v in counts.items()},conditional_counts=dict(conditional),details=details,
        limitations=['No causal model-failure or graph-memory claim follows from these metrics.',
            'Negative question variants are not distinct negative physical source scenes.',
            'Malformed responses remain invalid and are never converted to UNKNOWN.',
            'Protection loss is conditional on a correct observed prior.'])


def execute(plan,args):
    import numpy as np
    from PIL import Image
    archive=BASE/'belief_revision_v1'
    model_info=load(archive/'model_manifest.json');model_path=Path(model_info['local_path'])
    if model_info['status']!='download_complete' or not model_path.is_dir():raise ValueError('Pinned local checkpoint is unavailable.')
    # Import the existing backend without importing this module under the same name.
    sys.path.insert(0,str(archive));spec=importlib.util.spec_from_file_location('holoassist_archived_backend',archive/'run.py')
    backend_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(backend_module)
    backend_module.CONFIG.update(seed=SEED,max_new_tokens=128,min_pixels_per_frame=448*252,max_pixels_per_frame=448*252,
        input_mode='fixed 1 Hz 448x252 RGB video tensors; exact source PTS and explicit temporal padding',
        visual_memory='incremental visual delta plus exact prior response; joint full-history and old-capture replay references',
        phases=sorted({r['kind'] for r in plan['requests']}))
    run_dir=args.run_dir;run_dir.mkdir(parents=True,exist_ok=True)
    signature=dict(inputs_sha256=sha(HERE/'inputs.json'),expected_sha256=sha(HERE/'expected.json'),
        annotations_sha256=sha(HERE/'annotations.json'),runner_sha256=sha(Path(__file__)),
        backend_sha256=sha(archive/'run.py'),backend_protocol_sha256=sha(archive/'protocol.py'),
        model=model_info,device=args.device,tier=args.tier,
        configuration=dict(backend_module.CONFIG),
        checkpoint_files_sha256={p.name:sha(p) for p in sorted(model_path.iterdir()) if p.is_file()},
        packages={name:importlib.metadata.version(name) for name in ['torch','transformers','Pillow','numpy']})
    pinned=load(HERE/'checkpoint_reference.json')
    if model_info['revision']!=pinned['revision'] or model_info['model_id']!=pinned['model_id'] or signature['checkpoint_files_sha256']!=pinned['checkpoint_files_sha256']:
        raise ValueError('Cached checkpoint differs from the pinned archived fingerprint.')
    manifest=run_dir/'execution.json'
    if manifest.exists():
        if load(manifest)['signature']!=signature:raise ValueError('Run settings or input identities changed. Use a new run directory.')
    else:manifest.write_text(dump(dict(started_utc=datetime.now(timezone.utc).isoformat(),signature=signature)))
    out=run_dir/'responses';out.mkdir(exist_ok=True)
    backend=None;completed=0
    for req in plan['requests']:
        rid=req['request_id'];path=out/(rid.replace(':','__')+'.json')
        previous=None
        if req['previous_request_id']:
            predecessor=load(out/(req['previous_request_id'].replace(':','__')+'.json'))
            previous=predecessor['raw_response']
        prompt=prompt_for(req,previous)
        prompt_sha=hashlib.sha256(prompt.encode()).hexdigest()
        if path.exists():
            saved=load(path)
            if saved['prompt_sha256']!=prompt_sha:raise ValueError('Saved response has changed memory dependencies.')
            if saved['raw_response_sha256']!=hashlib.sha256(saved['raw_response'].encode()).hexdigest():raise ValueError('Saved raw response changed.')
            continue
        if args.max_calls is not None and completed>=args.max_calls:break
        if backend is None:backend=backend_module.Backend(str(model_path),args.device)
        frames=[]
        for frame in req['frames']:
            image_path=ROOT/frame['path']
            if sha(image_path)!=frame['sha256']:raise ValueError('Evaluation image changed.')
            with Image.open(image_path) as im:frames.append(np.asarray(im.convert('RGB')))
        raw,metadata=backend.generate(prompt,[np.stack(frames)],[req['presentation_fps']])
        path.write_text(dump(dict(request_id=rid,prompt=prompt,prompt_sha256=prompt_sha,
            previous_response_sha256=hashlib.sha256(previous.encode()).hexdigest() if previous is not None else None,
            raw_response=raw,raw_response_sha256=hashlib.sha256(raw.encode()).hexdigest(),metadata=metadata,
            completed_utc=datetime.now(timezone.utc).isoformat())))
        completed+=1;print(rid,raw,flush=True)
    print(f'Completed {completed} new model requests. Outputs: {run_dir}')


def score(plan,args):
    manifest=load(args.run_dir/'execution.json')['signature']
    for name in ['inputs','expected','annotations']:
        if manifest[f'{name}_sha256']!=sha(HERE/f'{name}.json'):raise ValueError('Run inputs/labels changed.')
    responses={}
    for req in plan['requests']:
        path=args.run_dir/'responses'/(req['request_id'].replace(':','__')+'.json')
        if not path.exists():continue
        record=load(path)
        if record['request_id']!=req['request_id'] or hashlib.sha256(record['raw_response'].encode()).hexdigest()!=record['raw_response_sha256']:
            raise ValueError('Response identity or raw bytes changed.')
        responses[req['request_id']]=record
    # Reconstruct every prompt from its recorded actual predecessor, not gold.
    for req in plan['requests']:
        if req['request_id'] not in responses:continue
        prior_id=req['previous_request_id']
        prior=responses[prior_id]['raw_response'] if prior_id else None
        rendered=prompt_for(req,prior)
        record=responses[req['request_id']]
        actual_prior_hash=hashlib.sha256(prior.encode()).hexdigest() if prior is not None else None
        if record.get('previous_response_sha256')!=actual_prior_hash:raise ValueError('Prior-response chain hash changed.')
        if record['prompt']!=rendered or record['prompt_sha256']!=hashlib.sha256(rendered.encode()).hexdigest():raise ValueError('Prompt or response chain changed.')
    report=summarize(plan,load(HERE/'expected.json')['requests'],responses,verified_protocol=True)
    assessments={(a['claim_id'],a['checkpoint']):a['sufficiency'] for ep in load(HERE/'annotations.json')['episodes'] for a in ep['annotation_layers']['sufficiency_assessments']}
    gold=load(HERE/'expected.json')['requests'];strata=defaultdict(Counter)
    for detail in report['details']:
        meta=gold[detail['request_id']]
        if meta['kind']=='perception':continue
        for claim,key in meta['claim_keys'].items():
            label=assessments[(claim,meta['stage'])];bucket=strata[meta['kind']+':'+label]
            prediction=detail['prediction'];bucket['fields']+=1
            bucket['correct']+=int(prediction is not None and prediction[key]==meta['expected'][key])
            bucket['unknown']+=int(prediction is not None and prediction[key]=='UNKNOWN')
    report['answer_behavior_by_evidence_sufficiency']={k:dict(v) for k,v in strata.items()}
    report['annotation_layer_audit']=load(HERE/'annotation_layer_audit.json')
    from recovery_analysis import recovery_graph
    (args.run_dir/'model_trace_graph.json').write_text(dump(recovery_graph(report['error_recovery'])))
    (args.run_dir/'error_recovery.json').write_text(dump(report['error_recovery']))
    (args.run_dir/'scores.json').write_text(dump(report));print(dump({k:v for k,v in report.items() if k!='details'}))


def main():
    p=argparse.ArgumentParser();m=p.add_mutually_exclusive_group();m.add_argument('--run',action='store_true');m.add_argument('--score',action='store_true');m.add_argument('--dry-run',action='store_true')
    p.add_argument('--run-dir',type=Path,default=HERE/'runs/qwen3b-screened-v5');p.add_argument('--device',choices=['mps','cpu'],default='mps')
    p.add_argument('--tier',choices=['screened','independent'],default='screened');p.add_argument('--max-calls',type=int)
    args=p.parse_args();generated=build();validate(generated)
    for name in ['inputs.json','annotations.json','expected.json']:
        if (HERE/name).read_text()!=generated[name]:raise ValueError('Generated inputs are stale; run build.py.')
    admission_check(args.tier)
    plan=load(HERE/'inputs.json')
    if args.run:execute(plan,args)
    elif args.score:score(plan,args)
    else:print(dump(dict(status='dry_run_passed_no_inference',requests=len(plan['requests']),
        conditions=dict(Counter(r['kind'] for r in plan['requests'])),
        maximum_packet_frames=max(len(r['frames']) for r in plan['requests']),
        label_tier='screened_provisional',headline_scoring_allowed=False,model_weights_loaded=False,
        annotation_layers=load(HERE/'annotation_layer_audit.json'),optional_layer_probes=len(load(HERE/'annotation_layer_inputs.json')['tasks']))))


if __name__=='__main__':main()
