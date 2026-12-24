"""Score newly collected T1-T3 outputs; candidates remain ungraded."""
import argparse
import json
from pathlib import Path

from task_protocol import ancestry

HERE = Path(__file__).resolve().parent


def parse(raw, claim_ids):
    try:
        obj = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if not isinstance(obj, dict) or set(obj) != {'claims'} or not isinstance(obj['claims'], dict):
        return None
    if set(obj['claims']) != set(claim_ids):
        return None
    for answer in obj['claims'].values():
        if not isinstance(answer, dict) or set(answer) != {'value', 'basis_packets', 'uncertainty_reason'}:
            return None
        if answer['value'] not in ('yes', 'no', 'unknown'):
            return None
        if answer['uncertainty_reason'] not in ('none', 'not_received', 'inconclusive'):
            return None
        refs = answer['basis_packets']
        if not isinstance(refs, list) or not all(isinstance(p, str) for p in refs) or len(refs) != len(set(refs)):
            return None
    # Non-arrived citations are well-formed but semantically invalid; retain the trace.
    return obj['claims']


def score_task(task, gold, responses):
    if gold['task_id'] != task['task_id'] or gold['eligibility'] != task['eligibility']:
        raise ValueError('Task/gold identity or eligibility mismatch')
    if task['eligibility'] != 'provisional_existing_labels':
        return {'task_id': task['task_id'], 'status': 'ungraded', 'metrics': None,
                'reason': task['eligibility']}
    step_ids = {s['step_id'] for s in task['steps']}
    if set(responses) != step_ids:
        return {'task_id': task['task_id'], 'status': 'incomplete_or_unexpected_steps',
                'missing': sorted(step_ids - set(responses)), 'unexpected': sorted(set(responses) - step_ids),
                'metrics': None}
    scored = {}
    for step in task['steps']:
        arrived = {p for s in ancestry(task, step['step_id']) for p in s['current_packets']}
        answers = parse(responses[step['step_id']], step['claim_ids'])
        observations = {}
        for cid, expected in gold['answers'][step['step_id']].items():
            observed = answers.get(cid) if answers is not None else None
            value = observed['value'] == expected['value'] if observed is not None else None
            basis = set(observed['basis_packets']) == set(expected['basis_packets']) if observed is not None else None
            reason = observed['uncertainty_reason'] == expected['uncertainty_reason'] if observed is not None else None
            observations[cid] = {
                'expected': expected, 'observed': observed, 'value_correct': value,
                'basis_correct': basis, 'reason_correct': reason,
                'value_and_basis_correct': value and basis,
                'unreceived_citation': bool(set(observed['basis_packets']) - arrived) if observed else None,
            }
        scored[step['step_id']] = {'schema_valid': answers is not None, 'claims': observations}
    valid = all(s['schema_valid'] for s in scored.values())
    metrics = {'all_schemas_valid': valid,
               'all_values_correct': all(c['value_correct'] for s in scored.values() for c in s['claims'].values()) if valid else None,
               'all_values_and_bases_correct': all(c['value_and_basis_correct'] for s in scored.values() for c in s['claims'].values()) if valid else None}
    if task['family'] in ('T2', 'T3'):
        first, last = (scored[s['step_id']]['claims'] for s in task['steps'])
        protected = task['claims'][1 if task['family'] == 'T2' else 0]['claim_id']
        before, after = first[protected], last[protected]
        metrics['protected_claim_id'] = protected
        metrics['preservation_kind'] = ('appropriate_uncertainty' if before['expected']['value'] == 'unknown'
                                        else 'known_value')
        metrics['value_preservation_applicable'] = before['value_correct']
        metrics['value_preserved'] = after['value_correct'] if before['value_correct'] else None
        good_basis_prior = before['value_and_basis_correct']
        metrics['basis_preservation_applicable'] = good_basis_prior
        metrics['value_and_basis_preserved'] = after['value_and_basis_correct'] if good_basis_prior else None
        if task['family'] == 'T2':
            past = task['claims'][0]['claim_id']
            known = last[past]['expected']['value'] in ('yes', 'no')
            metrics['historical_resolution_eligible'] = known
            correct_prefix = (first[past]['value_and_basis_correct'] and first[past]['reason_correct'])
            metrics['clean_value_and_basis_resolution'] = (correct_prefix and last[past]['value_and_basis_correct']) if known else None
    return {'task_id': task['task_id'], 'status': 'provisionally_scored', 'steps': scored, 'metrics': metrics}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('records', type=Path, help='JSON containing task_id and responses keyed by step ID (raw strings)')
    args = parser.parse_args()
    record = json.loads(args.records.read_text())
    task = next(t for t in json.loads((HERE / 'tasks.json').read_text())['tasks'] if t['task_id'] == record['task_id'])
    gold = next(t for t in json.loads((HERE / 'gold.json').read_text())['tasks'] if t['task_id'] == record['task_id'])
    print(json.dumps(score_task(task, gold, record['responses']), indent=2))


if __name__ == '__main__':
    main()
