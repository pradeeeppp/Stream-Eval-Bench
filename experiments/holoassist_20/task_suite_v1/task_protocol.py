"""Compile one task step into a model request, with no access to gold labels."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

RULES = (
    'Use the attached images and any verbatim previous response as evidence. '
    'Capture time identifies what an image shows; arrival order identifies when you received it. '
    'Every claim ID has an immutable predicate and capture time. Do not change an event in the past '
    'because a later physical state differs. Do not infer an unseen earlier state from a later state. '
    'yes/no assert that a condition holds/does not hold at its stated capture time; unknown means '
    'the received evidence does not settle it. Use uncertainty_reason=not_received when its '
    'target observation has not arrived, inconclusive when received observations remain insufficient, '
    'and none for a yes/no answer. basis_packets records the packet basis, including an inspected '
    'inconclusive packet; use [] for a target not yet received. Cite only received packet IDs. '
    'A reference is your expressed basis, not proof that the image entails your answer.'
)


def ancestry(task, step_id):
    steps = {s['step_id']: s for s in task['steps']}
    chain, seen = [], set()
    current = step_id
    while current is not None:
        if current in seen:
            raise ValueError('Cyclic memory chain')
        seen.add(current)
        step = steps[current]
        chain.append(step)
        current = step['previous_step']
    return list(reversed(chain))


def compile_request(task, step_id, previous_response=None, allow_candidate=False):
    if task['eligibility'] != 'provisional_existing_labels' and not allow_candidate:
        raise ValueError('Task is not provisionally eligible; --allow-candidate enables ungraded exploration only')
    chain = ancestry(task, step_id)
    step = chain[-1]
    if step['previous_step'] is None and previous_response is not None:
        raise ValueError('Fresh-context step must not receive a previous response')
    if step['previous_step'] is not None and not isinstance(previous_response, str):
        raise ValueError('Sequential step requires the exact previous raw response as a string')
    arrived = list(dict.fromkeys(p for s in chain for p in s['current_packets']))
    attachments = [{
        'packet_id': p, 'capture_start': task['packets'][p]['capture_start'],
        'capture_end': task['packets'][p]['capture_end'],
        'frames': task['packets'][p]['frames'],
    } for p in step['current_packets']]
    lines = [task['question']]
    if 'target_definition' in task:
        lines += ['Target definition: ' + task['target_definition']]
    lines += ['Packets received in arrival order: ' + json.dumps(arrived) + '.']
    for p in attachments:
        times = ', '.join(f"{f['source_pts_seconds']:.6f}" for f in p['frames'])
        lines += [f"Attached packet {p['packet_id']}: image capture times {times} seconds, in this order."]
    selected_claims = [c for c in task['claims'] if c['claim_id'] in step['claim_ids']]
    for c in selected_claims:
        lines += [f"Claim {c['claim_id']}: at capture time {c['capture_time_seconds']:.6f} seconds, {c['predicate']}."]
    if previous_response is not None:
        lines += ['Previous response, verbatim (external memory):', previous_response]
    if task['response_type'] == 'contrast':
        lines += [
            'Return only JSON with exactly two keys: selected_packet_ids (unique packet IDs whose images '
            'establish the requested target) and distinction (a short explanation of the component, '
            'criterion or occurrence boundary and any unresolved identity). An empty selection is permitted. '
            'Do not infer that two images show the same occurrence solely from a similar object or action.'
        ]
    else:
        lines += [
            'Return only JSON with one key, claims. Its value is an object keyed by exactly these claim IDs: '
            + json.dumps([c['claim_id'] for c in selected_claims]) + '. Each claim value must have exactly '
            'these keys: value (yes/no/unknown), basis_packets (a list of unique received packet IDs), '
            'uncertainty_reason (none/not_received/inconclusive).'
        ]
    return {'task_id': task['task_id'], 'step_id': step_id, 'system_text': RULES,
            'user_text': '\n'.join(lines), 'attachments': attachments,
            'received_packet_ids': arrived, 'previous_step': step['previous_step'],
            'exploratory_ungraded': task['eligibility'] != 'provisional_existing_labels'}


def verify_media(request):
    for packet in request['attachments']:
        for frame in packet['frames']:
            path = ROOT / frame['path']
            if hashlib.sha256(path.read_bytes()).hexdigest() != frame['sha256']:
                raise ValueError(f'Media hash mismatch: {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', required=True)
    parser.add_argument('--step', required=True)
    parser.add_argument('--previous-response-file', type=Path)
    parser.add_argument('--allow-candidate', action='store_true')
    parser.add_argument('--verify-media', action='store_true')
    args = parser.parse_args()
    tasks = json.loads((HERE / 'tasks.json').read_text())['tasks']
    task = next(t for t in tasks if t['task_id'] == args.task)
    previous = args.previous_response_file.read_text() if args.previous_response_file else None
    request = compile_request(task, args.step, previous, args.allow_candidate)
    if args.verify_media:
        verify_media(request)
    print(json.dumps(request, indent=2))


if __name__ == '__main__':
    main()
