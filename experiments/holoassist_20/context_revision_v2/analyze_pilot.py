"""Audit a context-revision pilot and summarize draft-label agreement by phase."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from run_pilot import HERE, digest, load, prompt_for, save


def decode(raw, question_keys):
    """Recover a single fenced JSON object while tracking exact schema compliance."""
    fenced = re.fullmatch(r'\s*```(?:json)?\s*([\s\S]*?)\s*```\s*', raw)
    try:
        obj = json.loads(fenced[1] if fenced else raw)
    except (TypeError, ValueError):
        return {}, False
    if not isinstance(obj, dict):
        return {}, False
    exact = fenced is None and set(obj) == set(question_keys) and all(isinstance(v, str) for v in obj.values())
    return obj, exact


def binary(value):
    if isinstance(value, bool):
        return 'yes' if value else 'no'
    if isinstance(value, str):
        value = value.strip().lower().rstrip('.')
        if value in {'yes', 'no', 'unknown'}:
            return value
    return None


def field_stats(items):
    stats = Counter('unparsed' if observed is None else 'match' if observed == expected else 'disagree'
                    for expected, observed in items)
    return {'opportunities': len(items), **{key: stats[key] for key in ('match', 'disagree', 'unparsed')}}


def analyze(run_dir):
    execution = load(run_dir / 'execution.json')['execution']
    inputs_path = run_dir / 'inputs.json'
    if digest(inputs_path) != execution['input_manifest_sha256']:
        raise ValueError('Input manifest does not match the execution')
    inputs = load(inputs_path)
    tasks = load(HERE / 'annotations.json')
    if inputs['annotations_sha256'] != digest(HERE / 'annotations.json'):
        raise ValueError('Draft task labels changed')
    annotations = {task['task_id']: task for task in tasks['tasks']}
    responses = {p.stem: load(p) for p in (run_dir / 'responses').glob('*.json')}
    request_ids = {req['request_id'] for req in inputs['requests']}
    if len(request_ids) != len(inputs['requests']) or set(responses) - request_ids:
        raise ValueError('Unexpected or duplicate request identity')
    requests = {req['request_id']: req for req in inputs['requests']}
    reveal_cases = {}
    for req in inputs['requests']:
        if req['phase'] != 'reveal_prefix':
            continue
        tid = req['request_id'].removesuffix('-prefix')
        task = annotations[tid]
        post, joint = (requests[f'{tid}-{step}'] for step in ('post', 'joint'))
        before, after = req['packets'][0], post['packets'][0]
        first = task['historical_target_seconds']
        last = task['later_observation_seconds']
        if (before[-1]['capture_seconds'] != first or after[-1]['capture_seconds'] != last
                or any(f['capture_seconds'] > first for f in before)
                or any(not first < f['capture_seconds'] <= last for f in after)
                or joint['packets'] != [before, after]
                or req['questions'] != post['questions'] or req['questions'] != joint['questions']
                or post['previous'] != req['request_id'] or req['previous'] or joint['previous']):
            raise ValueError(f'Invalid causal or matched reveal plan for {tid}')
        reveal_cases[tid] = {'prefix': req['request_id'], 'post': post['request_id'],
                             'joint': joint['request_id']}
    manual_path = run_dir / 'open_answer_review.json'
    manual = load(manual_path) if manual_path.exists() else {}
    labels = {'match', 'partial', 'disagree', 'unknown', 'unanswered'}
    if set(manual) - set(responses):
        raise ValueError('Manual review references a missing response')
    verified = set()
    scores = {}
    for req in inputs['requests']:
        rid = req['request_id']
        for packet in req['packets']:
            indexes = [f['native_frame_index'] for f in packet]
            if not indexes or sorted(set(indexes)) != indexes:
                raise ValueError(f'Unordered frames for {rid}')
            for frame in packet:
                key = (frame['file'], frame['sha256'])
                if key not in verified:
                    if digest(run_dir / key[0]) != key[1]:
                        raise ValueError(f'Changed frame {key[0]}')
                    verified.add(key)
        if rid not in responses:
            continue
        response = responses[rid]
        previous = responses[req['previous']]['raw_response'] if req['previous'] else None
        if (response['request_id'] != rid or response['previous_raw_response'] != previous
                or response['prompt'] != prompt_for(req, previous)):
            raise ValueError(f'Prompt or response chain differs for {rid}')
        keys = list(req['questions'])
        if req['phase'].startswith('reveal_'):
            keys += ['basis']
        parsed, exact = decode(response['raw_response'], keys)
        score = {'phase': req['phase'], 'exact_schema': exact, 'parsed': parsed,
                 'draft_expected': req['draft_expected']}
        if rid in manual:
            judgment = manual[rid]
            if judgment['response_sha256'] != digest(run_dir / 'responses' / f'{rid}.json') or judgment['grade'] not in labels:
                raise ValueError(f'Manual judgment does not match response {rid}')
            score['open_answer_review'] = judgment
        scores[rid] = score
    control_rows = defaultdict(list)
    for task in annotations.values():
        sid = task['sample_id']
        code = task['task_id'].split('-')[-1]
        if code not in {'S', 'H', 'U'}:
            continue
        for step in ['prefix', 'post']:
            score = scores.get(f'{sid}-controls-{step}')
            if score:
                key = 'S' if step == 'prefix' and code == 'H' else code
                label_key = 'proposed_prefix_answer' if step == 'prefix' else 'proposed_post_evidence_answer'
                control_rows[(code, step)].append((task[label_key], binary(score['parsed'].get(key))))
    controls = {f'{code}_{step}': field_stats(rows) for (code, step), rows in control_rows.items()}
    for code in ('H', 'U'):
        retained = []
        for task in annotations.values():
            if not task['task_id'].endswith(f'-{code}'):
                continue
            sid = task['sample_id']
            before, after = (scores.get(f'{sid}-controls-{step}') for step in ('prefix', 'post'))
            if before and after:
                initial = binary(before['parsed'].get('S' if code == 'H' else code))
                expected = task['proposed_prefix_answer']
                if initial == expected:
                    retained.append((expected, binary(after['parsed'].get(code))))
        controls[f'{code}_conditional_preservation'] = field_stats(retained)
    open_scores = defaultdict(Counter)
    format_counts = defaultdict(Counter)
    for score in scores.values():
        grade = score.get('open_answer_review', {}).get('grade')
        if score['phase'].startswith('reveal_') or score['phase'] == 'association':
            open_scores[score['phase']][grade or 'pending_manual_review'] += 1
        format_counts[score['phase']]['exact' if score['exact_schema'] else 'non_exact'] += 1
    protected = defaultdict(list)
    for rid, score in scores.items():
        if score['phase'] != 'reveal_prefix':
            continue
        for key in ('protected', 'unsettled'):
            if key not in score['draft_expected']:
                continue
            expected = score['draft_expected'][key]
            initial = binary(score['parsed'].get(key))
            protected[f'{key}_prefix'].append((expected, initial))
            for step in ('post', 'joint'):
                follow = scores.get(rid.removesuffix('prefix') + step)
                if follow:
                    updated = binary(follow['parsed'].get(key))
                    protected[f'{key}_{step}'].append((expected, updated))
                    if initial == expected:
                        protected[f'{key}_{step}_conditional'].append((expected, updated))
    reveal_grades = {
        tid: {step: scores.get(rid, {}).get('open_answer_review', {}).get('grade')
              for step, rid in phases.items()}
        for tid, phases in reveal_cases.items()
    }
    paired = [grades for grades in reveal_grades.values() if all(grades.values())]
    result = {'measurement': 'single-assistant exploratory agreement with draft answers',
              'planned_requests': len(request_ids), 'completed_requests': len(responses),
              'missing_requests': sorted(request_ids - set(responses)), 'unique_verified_frames': len(verified),
              'generation_seconds': sum(r['generation_seconds'] for r in responses.values()),
              'output_cap_hits': sum(r['generated_tokens'] == execution['config']['max_new_tokens'] for r in responses.values()),
              'exact_schema_by_phase': dict(format_counts), 'open_answer_grades_by_phase': dict(open_scores),
              'binary_controls': controls,
              'protected_claims': {key: field_stats(values) for key, values in protected.items()},
              'reveal_task_grades': reveal_grades,
              'paired_reveal_summary': {
                  'fully_reviewed_cases': len(paired),
                  'prefix_unknown': sum(g['prefix'] == 'unknown' for g in paired),
                  'prefix_unknown_then_post_match': sum(g['prefix'] == 'unknown' and g['post'] == 'match' for g in paired),
                  'prefix_unknown_then_joint_match': sum(g['prefix'] == 'unknown' and g['joint'] == 'match' for g in paired),
                  'post_only_match': sum(g['post'] == 'match' and g['joint'] != 'match' for g in paired),
                  'joint_only_match': sum(g['joint'] == 'match' and g['post'] != 'match' for g in paired),
                  'both_post_and_joint_match': sum(g['post'] == g['joint'] == 'match' for g in paired),
              },
              'requests': scores}
    save(run_dir / 'analysis.json', result)
    print(json.dumps({key: value for key, value in result.items() if key != 'requests'}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_dir', type=Path)
    analyze(parser.parse_args().run_dir)


if __name__ == '__main__':
    main()
