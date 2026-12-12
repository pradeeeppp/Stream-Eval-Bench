"""Score exact responses and report independent checkpoint diagnostics."""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
from layer_probes import score_probes

HERE = Path(__file__).resolve().parent
RUN = HERE / 'runs/qwen3b_probes'


def read(p):
    return json.loads(p.read_text())


def analyze():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true', help='Freeze available local responses before scoring')
    args = parser.parse_args()
    dest = HERE/'qwen3b_results'
    dest.mkdir(exist_ok=True)
    source = HERE/'annotation_layer_inputs.json'
    signature = hashlib.sha256(source.read_bytes()).hexdigest()
    plan = read(source)
    gold = read(HERE/'annotation_layer_expected.json')
    tasks = plan['tasks']
    if args.snapshot:
        execution = read(RUN/'execution.json')
        assert execution['inputs_sha256'] == signature
        assert execution['runner'] == hashlib.sha256((HERE/'run_probes.py').read_bytes()).hexdigest()
        responses = {}
        for path in sorted(RUN.glob('[0-9][0-9][0-9][0-9].json')):
            record = read(path)
            tid = tasks[int(path.stem)]['task_id']
            assert tid == record['task_id'] and tid not in responses
            responses[tid] = record['raw']
        assert responses
        data = dict(inputs_sha256=signature, execution=execution, predictions=responses)
        (dest/'predictions.json').write_text(json.dumps(data,indent=2)+'\n')
    predictions = read(dest/'predictions.json')
    assert signature == predictions['inputs_sha256'] == gold['inputs_sha256']
    p = predictions['predictions']
    y = {k:v['answer'] for k,v in gold['tasks'].items()}
    assert p.keys() <= y.keys()
    scores = score_probes(plan,gold,p)
    result = dict(status=scores['status'], observed=len(p), planned=len(tasks), execution=predictions['execution'], exact=scores['by_layer'])
    for layer, stats in result['exact'].items():
        ids = [t['task_id'] for t in tasks if t['layer']==layer and t['task_id'] in p]
        if not ids:
            continue
        stats['majority'] = max(Counter(y[i] for i in ids).values())
        stats['confusion'] = {label:dict(Counter(p[i] for i in ids if y[i]==label))
                              for label in sorted({y[i] for i in ids})}
        stats['case_insensitive_correct'] = sum(y[i].lower()==p[i].lower() for i in ids)
        if layer=='E':
            stats['frame_count_rule_correct'] = sum(
                y[t['task_id']]==('succeeded' if len(t['frames'])==1 else 'unobservable')
                for t in tasks if t['layer']=='E' and t['task_id'] in p)
    result['checkpoints'] = {}
    result['target_relations'] = {}
    for layer, suffix in [('A','probe'),('C','relevance_probe')]:
        for role in range(1,6):
            counts = Counter()
            for ep in read(HERE/'annotations.json')['episodes']:
                cid = ep['case_id']
                ids = [f'{cid}:C{role}:{stage}:sufficiency:{suffix}'
                       for stage in ('prefix','reveal','followup')]
                if not all(i in p for i in ids):
                    continue
                hits = [p[i]==y[i] for i in ids]
                counts['episodes'] += 1
                for name, hit in zip(('prefix','reveal','followup'),hits):
                    counts[name] += hit
                counts['all_three'] += all(hits)
                counts['prefix_and_reveal'] += all(hits[:2])
                counts['changed_prediction_at_reveal'] += p[ids[0]]!=p[ids[1]]
                if layer=='C' and role==1:
                    result['target_relations'][cid] = dict(gold=[y[i] for i in ids],
                                                            predicted=[p[i] for i in ids])
            result['checkpoints'][f'{layer}_C{role}'] = dict(counts)
    (dest/'diagnostics.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    analyze()
