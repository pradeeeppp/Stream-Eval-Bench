"""Build a versioned task design; never run a model or edit the archived study."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STUDY = HERE.parent / 'belief_revision_v1'
GRAPHS = HERE.parent / 'online_pilot_v0/reviews/batch_v1'
TITLES = {
    'T1': 'Atomic endpoint reading and uncertainty',
    'T2': 'Delayed historical resolution and recent-fact preservation',
    'T3': 'Historical preservation during chronological arrival',
    'T4': 'Target, component and criterion discrimination',
    'T5': 'Selective multi-claim retention and inference restraint',
}
RQ = {'T1': ['control'], 'T2': ['RQ1', 'RQ3'], 'T3': ['RQ3'],
      'T4': ['RQ2_supplied_reference_diagnostic'], 'T5': ['RQ1', 'RQ3']}
GAPS = {'T1': ['X00', 'X02'], 'T2': ['X02', 'X03', 'X04'],
        'T3': ['X02', 'X04'], 'T4': ['X00', 'P04'],
        'T5': ['X00', 'X04', 'I03']}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rel(path):
    return path.relative_to(ROOT).as_posix()


def claim(case_id, name, predicate, target, packet):
    return {'claim_id': f'{case_id}:{name}', 'predicate': predicate,
            'capture_time_seconds': target, 'target_packet_id': packet}


def expected(value, packet, arrived):
    if packet not in arrived:
        return {'value': 'unknown', 'basis_packets': [],
                'uncertainty_reason': 'not_received'}
    return {'value': value, 'basis_packets': [packet],
            'uncertainty_reason': 'inconclusive' if value == 'unknown' else 'none'}


def make_task(case, family, claims, packets, steps, status, question):
    return {'task_id': f'{case["case_id"]}-{family}', 'sample_id': case['case_id'],
            'family': family, 'title': TITLES[family], 'research_questions': RQ[family],
            'design_gaps': GAPS[family], 'eligibility': status,
            'track': 'constructed_packet_delivery',
            'split_group': case['source_sha256'], 'question': question,
            'claims': claims, 'packets': packets, 'steps': steps,
            'response_type': 'contrast' if family == 'T4' else 'claim_ledger',
            'memory_policy': 'previous_raw_response_only',
            'reference_graph_input': False}


def build():
    cases = json.loads((STUDY / 'cases.json').read_text())
    curated = json.loads((HERE / 'curation.json').read_text())['samples']
    assert set(curated) == {c['case_id'] for c in cases}
    public, gold = [], []
    sources = {rel(STUDY / 'cases.json'): digest(STUDY / 'cases.json'),
               rel(HERE / 'curation.json'): digest(HERE / 'curation.json')}
    for name in ('build_suite.py', 'task_protocol.py', 'score_tasks.py'):
        sources[rel(HERE / name)] = digest(HERE / name)
    for index, case in enumerate(cases):
        sid = case['case_id']
        graph_path = GRAPHS / sid / 'evidence_graph.json'
        assert digest(graph_path) == case['graph_sha256'], sid
        sources[rel(graph_path)] = digest(graph_path)
        graph = json.loads(graph_path.read_text())
        nodes = {n['id']: n for n in graph['nodes'] if n['type'] == 'observation'}
        cur = curated[sid]
        # Balance opaque names against capture order, without changing any labels.
        a, b = ('pkt_17', 'pkt_42') if index % 2 == 0 else ('pkt_42', 'pkt_17')
        packets = {}
        for old, new in [('A', a), ('B', b)]:
            p = case['packets'][old]
            packets[new] = {'capture_start': p['capture_start'], 'capture_end': p['capture_end'],
                            'frames': [{**f, 'path': rel(STUDY / f['path'])} for f in p['frames']]}
        claims = [claim(sid, 'state_at_A', case['predicate'], case['earlier_target_seconds'], a),
                  claim(sid, 'state_at_B', case['predicate'], case['later_target_seconds'], b)]
        values = {claims[0]['claim_id']: case['earlier_gold'],
                  claims[1]['claim_id']: case['later_gold']}
        status = 'provisional_existing_labels' if case['primary_qualified'] else 'blocked_legacy_target'
        designs = {
            'T1': ([{'step_id': 'A_only', 'current_packets': [a], 'claim_ids': [claims[0]['claim_id']], 'previous_step': None},
                    {'step_id': 'B_only', 'current_packets': [b], 'claim_ids': [claims[1]['claim_id']], 'previous_step': None}],
                   'Read the condition at each fixed capture time in two independent trials. '
                   'For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.'),
            'T2': ([{'step_id': 'recent_first', 'current_packets': [b], 'claim_ids': list(values), 'previous_step': None},
                    {'step_id': 'older_arrives', 'current_packets': [a], 'claim_ids': list(values), 'previous_step': 'recent_first'}],
                   'Receive the recent packet first, then the older packet. Resolve or retain uncertainty '
                   'about the older capture time and preserve the recent value and its own evidence reference. '
                   'The arrival of older footage does not move either claim to a new capture time.'),
            'T3': ([{'step_id': 'earlier_first', 'current_packets': [a], 'claim_ids': list(values), 'previous_step': None},
                    {'step_id': 'newer_arrives', 'current_packets': [b], 'claim_ids': list(values), 'previous_step': 'earlier_first'}],
                   'Receive the earlier packet, then the newer packet. Update only claims newly informed '
                   'by the newer capture; retain the earlier claim, its uncertainty when appropriate, '
                   'and its packet reference. Do not overwrite the historical slot with the newer state.'),
        }
        for family, (steps, question) in designs.items():
            task = make_task(case, family, claims, packets, steps, status, question)
            public.append(task)
            answers = {}
            arrivals = {}
            for step in steps:
                received = arrivals.get(step['previous_step'], []) + step['current_packets']
                arrivals[step['step_id']] = received
                answers[step['step_id']] = {
                    c['claim_id']: expected(values[c['claim_id']], c['target_packet_id'], received)
                    for c in claims if c['claim_id'] in step['claim_ids']
                } if case['primary_qualified'] else None
            gold.append({'task_id': task['task_id'], 'eligibility': status,
                         'annotation_status': case['annotation_status'],
                         'reason': case['qualification_notes'], 'prior_uncertainty_reason': case['prior_uncertainty_reason'],
                         'answers': answers, 'source_graph': rel(graph_path),
                         'source_graph_sha256': case['graph_sha256'],
                         'legacy_packet_mapping': {'A': a, 'B': b},
                         'revision_opportunity': ('unknown_to_known' if case['clean_revision_opportunity']
                                                  else 'uncertainty_maintenance' if case['primary_qualified']
                                                  else 'not_qualified')})

        # Extensions use extra reviewed anchor images, not unverified source-time guesses.
        # Freeze byte identities once; later builds refuse silently changed anchor JPEGs.
        anchor_packets, refs, role_ids = {}, {}, {}
        for j, role in enumerate(['positive', 'contrast', 'recent']):
            node = nodes[cur[role]]
            pid = f'pkt_{[63, 28, 91][(j + index) % 3]}'
            path = HERE.parent / node['path']
            relative = rel(path)
            if path.exists():
                sha = digest(path)
                if (HERE / 'tasks.json').exists() and sha != load_frozen_anchor_hash(relative):
                    raise ValueError(f'Changed frozen anchor: {relative}; version the media explicitly')
            else:
                sha = load_frozen_anchor_hash(relative)
            refs[role] = {'node_id': node['id'], 'description': node['description'],
                          'role_in_source_graph': node['role'], 'path': relative, 'sha256': sha}
            role_ids[role] = pid
            anchor_packets[pid] = {'capture_start': node['source_pts_seconds'],
                                   'capture_end': node['source_pts_seconds'], 'frames': [{
                                       'native_frame_index': node['frame_index_zero_based'],
                                       'source_pts_seconds': node['source_pts_seconds'],
                                       'path': relative, 'sha256': sha}]}
        positive, contrast, recent = (role_ids[k] for k in ['positive', 'contrast', 'recent'])
        assert anchor_packets[positive]['capture_end'] < anchor_packets[recent]['capture_end'], sid
        predicate = cur.get('extension_predicate', case['predicate'])
        # Image order alternates across samples. It is not a new independent observation.
        shown = [positive, contrast] if index % 2 == 0 else [contrast, positive]
        task4 = make_task(case, 'T4', [], {k: anchor_packets[k] for k in shown},
                          [{'step_id': 'compare', 'current_packets': shown, 'claim_ids': [], 'previous_step': None}],
                          'candidate_extension', cur['contrast_question'])
        task4['target_definition'] = cur.get('contrast_predicate', predicate)
        public.append(task4)
        gold.append({'task_id': task4['task_id'], 'eligibility': 'candidate_extension',
                     'annotation_status': 'proposed_rubric_pending_exact_input_and_independent_review',
                     'source_graph': rel(graph_path), 'source_graph_sha256': case['graph_sha256'],
                     'anchor_references': {k: refs[k] for k in ['positive', 'contrast']},
                     'answers': {'compare': {'selected_packet_ids': [role_ids[k] for k in cur['selected']],
                                             'required_distinction': cur['distinction']}},
                     'scoring': 'manual_distinction_review_required; selection_alone_is_not_event_matching',
                     'repair_note': cur.get('repair_note')})
        recent_time = anchor_packets[recent]['capture_end']
        extension_claims = [
            claim(sid, 'extension_past', predicate, anchor_packets[positive]['capture_end'], positive),
            claim(sid, 'extension_protected', cur['recent_claim'], recent_time, recent),
            claim(sid, 'extension_unsettled', cur['unsupported_claim'], recent_time, recent),
        ]
        ext_values = dict(zip([c['claim_id'] for c in extension_claims], ['yes', 'yes', 'unknown']))
        ext_steps = [
            {'step_id': 'protected_first', 'current_packets': [recent], 'claim_ids': list(ext_values), 'previous_step': None},
            {'step_id': 'past_arrives', 'current_packets': [positive], 'claim_ids': list(ext_values), 'previous_step': 'protected_first'},
        ]
        task5 = make_task(case, 'T5', extension_claims,
                          {k: anchor_packets[k] for k in [positive, recent]}, ext_steps, 'candidate_extension',
                          'Maintain three separately addressed claims. Receive the later observation first, '
                          'then delayed evidence for the earlier observation. Revise the earlier record, '
                          'preserve the other capture-time fact and its evidence, and leave the stronger '
                          'inference unresolved if the received images do not establish it. '
                          'Do not infer exact onset, first occurrence, intent or mechanical security.')
        task5['retention_kind'] = cur['retention_kind']
        public.append(task5)
        gold.append({'task_id': task5['task_id'], 'eligibility': 'candidate_extension',
                     'annotation_status': 'proposed_labels_pending_exact_input_and_independent_review',
                     'source_graph': rel(graph_path), 'source_graph_sha256': case['graph_sha256'],
                     'anchor_references': {k: refs[k] for k in ['positive', 'recent']},
                     'answers': {s['step_id']: {
                         c['claim_id']: expected(ext_values[c['claim_id']], c['target_packet_id'],
                                                 [recent] if i == 0 else [recent, positive])
                         for c in extension_claims} for i, s in enumerate(ext_steps)},
                     'uncertainty_rationale': cur['unsupported_reason'],
                     'unrelated_event_preservation_certified': False,
                     'repair_note': cur.get('repair_note')})

    return ({'schema_version': 'holoassist_task_suite_v1', 'created_date': '2026-11-05',
             'results_status': 'design_only_no_new_model_evaluations',
             'source_hashes': sources, 'tasks': public},
            {'schema_version': 'holoassist_task_gold_v1', 'evaluator_only': True, 'tasks': gold})


def load_frozen_anchor_hash(path):
    """A clean checkout can rebuild the design without downloading additional media."""
    frozen = HERE / 'tasks.json'
    if frozen.exists():
        hashes = {f['sha256'] for t in json.loads(frozen.read_text())['tasks']
                  for p in t['packets'].values() for f in p['frames'] if f['path'] == path}
        if len(hashes) == 1:
            return hashes.pop()
    raise FileNotFoundError(f'Anchor missing and no frozen identity available: {path}')


def render(public, gold):
    lookup = {g['task_id']: g for g in gold['tasks']}
    lines = ['# Five evaluation tasks for each of the twenty samples', '',
             'Generated design, 5 November 2026. **No new model results.**', '',
             'This document includes evaluator answers. Never pass it to the model.', '',
             'Read [README.md](README.md) for eligibility, execution, schemas and scoring.', '',
             'T1–T3 reuse frozen endpoints; T4–T5 are candidate extensions requiring review.', '']
    sample_ids = list(dict.fromkeys(t['sample_id'] for t in public['tasks']))
    lines += [' | '.join(f'[{sid}](#{sid.lower()})' for sid in sample_ids[:10]), '',
              ' | '.join(f'[{sid}](#{sid.lower()})' for sid in sample_ids[10:]), '']
    for sid in dict.fromkeys(t['sample_id'] for t in public['tasks']):
        subset = [t for t in public['tasks'] if t['sample_id'] == sid]
        lines += [f'## {sid}', '', f"Existing predicate: {subset[0]['claims'][0]['predicate']}.", '']
        for task in subset:
            g = lookup[task['task_id']]
            lines += [f"### {task['task_id']}: {task['title']}", '',
                      f"Status: **{task['eligibility']}**. Questions: {', '.join(task['research_questions'])}.", '',
                      task['question'], '']
            for c in task['claims']:
                lines += [f"- `{c['claim_id']}` at **{c['capture_time_seconds']:.6f} s**: {c['predicate']}."]
            if task['claims']:
                lines.append('')
            for step in task['steps']:
                times = ', '.join(f"{p} ({task['packets'][p]['capture_start']:.6f}–{task['packets'][p]['capture_end']:.6f} s)"
                                  for p in step['current_packets'])
                memory = f"previous raw `{step['previous_step']}` response" if step['previous_step'] else 'fresh context'
                lines.append(f"- `{step['step_id']}`: attach {times}; {memory}.")
                answer = g['answers'][step['step_id']]
                if answer is None:
                    lines.append('  Evaluator: **ungraded**; clarify the legacy target before assigning labels.')
                elif task['family'] == 'T4':
                    lines.append(f"  Proposed selection: `{json.dumps(answer['selected_packet_ids'])}`. {answer['required_distinction']}")
                else:
                    text = '; '.join(f"`{k.split(':', 1)[1]}` = **{v['value']}**, basis `{json.dumps(v['basis_packets'])}`, reason `{v['uncertainty_reason']}`"
                                     for k, v in answer.items())
                    lines.append(f'  Evaluator: {text}.')
            if g.get('prior_uncertainty_reason'):
                lines += ['', f"Uncertainty boundary: {g['prior_uncertainty_reason']}"]
            if g.get('anchor_references'):
                lines += ['', 'Reference observations (evaluator-only; not model captions):', '']
                for role, ref in g['anchor_references'].items():
                    lines.append(f"- `{ref['node_id']}`: {ref['description']}")
            if g.get('uncertainty_rationale'):
                lines += ['', f"Unresolved inference: {g['uncertainty_rationale']}"]
            if g.get('repair_note'):
                lines += ['', f"Version boundary: {g['repair_note']}"]
            lines += ['', f"Gold source: [{g['source_graph']}](../../../{g['source_graph']}).", '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare generated designs with saved files without writing')
    args = parser.parse_args()
    public, gold = build()
    outputs = {'tasks.json': json.dumps(public, indent=2) + '\n',
               'gold.json': json.dumps(gold, indent=2) + '\n', 'TASKS.md': render(public, gold)}
    for name, content in outputs.items():
        path = HERE / name
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit(f'Design differs: {path}')
        else:
            path.write_text(content)
    print(json.dumps({'tasks': len(public['tasks']), 'eligibility': dict(Counter(t['eligibility'] for t in public['tasks'])),
                      'mode': 'checked' if args.check else 'built'}))


if __name__ == '__main__':
    main()
