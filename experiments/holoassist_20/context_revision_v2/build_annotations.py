"""Build reference-aligned task annotations without running inference or changing old gold."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = HERE.parent
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REFERENCE = Path('/Users/abhishekpandir/Downloads/HD-EPIC-Annotations.xlsx')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def review_reference(path):
    with zipfile.ZipFile(path) as archive:
        strings = []
        if 'xl/sharedStrings.xml' in archive.namelist():
            strings = [''.join(x.itertext()) for x in ET.fromstring(archive.read('xl/sharedStrings.xml')).findall('s:si', NS)]
        sheets = ET.fromstring(archive.read('xl/workbook.xml')).findall('s:sheets/s:sheet', NS)
        relations = {r.attrib['Id']: r.attrib['Target'] for r in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
        rows, issues = [], []
        for si, sheet in enumerate(sheets):
            target = relations[sheet.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']]
            name = target.lstrip('/') if target.startswith('/') else 'xl/' + target
            table = {}
            for row in ET.fromstring(archive.read(name)).findall('s:sheetData/s:row', NS):
                cells = {}
                for c in row.findall('s:c', NS):
                    value = c.find('s:v', NS)
                    text = value.text if value is not None else ''
                    if c.attrib.get('t') == 's':
                        text = strings[int(text)]
                    elif c.attrib.get('t') == 'inlineStr':
                        text = ''.join(c.find('s:is', NS).itertext())
                    elif text and c.attrib.get('t') not in ('str', 'b'):
                        text = float(text)
                    if text != '':
                        cells[re.sub(r'\d', '', c.attrib['r'])] = text
                if cells:
                    table[int(row.attrib['r'])] = cells
            title = table.get(2, {}).get('A', '')
            if sheet.attrib['name'] not in title:
                issues.append({'sheet': sheet.attrib['name'], 'range': 'A2',
                               'issue': 'Caption identifies a different video from the sheet name', 'raw_caption': title})
            for row_number, cells in table.items():
                if not re.fullmatch(r'K\d+', str(cells.get('A', ''))):
                    continue
                case = cells['A']
                kind = ('natural_retrospective_candidate' if case == 'K3'
                        else 'uncertainty_preservation_control' if (si == 0 and case == 'K4') or (si == 1 and case == 'K10')
                        else 'unsupported_spatial_inference' if si == 1 and case == 'K8'
                        else 'state_update_control')
                times = re.search(r'Earlier:\s*(\d+):(\d+).*?Later:\s*(\d+):(\d+)', cells['L'], re.S)
                assert times, (sheet.attrib['name'], case)
                earlier = int(times[1]) * 60 + int(times[2])
                later = int(times[3]) * 60 + int(times[4])
                time_issue = isinstance(cells.get('D'), float) and round(cells['D'] * 86400) != earlier
                rows.append({'sheet': sheet.attrib['name'], 'row': row_number, 'case_id': case,
                             'source_range': f'A{row_number}:L{row_number}',
                             'question': cells['B'], 'earlier_answer_as_written': cells['E'],
                             'later_answer_as_written': cells['G'], 'classification': kind,
                             'explicit_citation': cells['L'], 'historical_relevance_as_written': cells['I'],
                             'continuity_as_written': cells['J'], 'required_behavior_as_written': cells['K'],
                             'earlier_seconds_from_citation': earlier, 'later_seconds_from_citation': later,
                             'raw_timestamp_cells': {'D': cells['D'], 'F': cells['F']},
                             'numeric_timestamp_unit_conflict': time_issue,
                             'video_evidence_independently_reviewed': False})
        issues += [
            {'sheet': sheets[1].attrib['name'], 'range': 'D5:F14',
             'issue': 'Numeric time cells use hh:mm day fractions (e.g. 00:52 is 52 minutes), while written citations use mm:ss within the stated short video. Preserve raw cells and use explicit citations as provisional interpretation.'},
            {'sheet': sheets[1].attrib['name'], 'range': 'H12:L12',
             'issue': 'A disc disappearing from the counter does not by itself establish placement underneath a plate; direct support and continuity are needed.'},
            {'sheet': 'both', 'range': 'D:G',
             'issue': 'UNKNOWN describes available knowledge, not an unknown physical ground truth. Separate prefix answerability, fixed historical fact and later current state.'},
        ]
    return {'source_filename': path.name, 'source_sha256': digest(path),
            'interpretation': 'Annotation-pattern reference; HD-EPIC source videos were not supplied or visually verified',
            'rows': rows, 'counts': dict(Counter(r['classification'] for r in rows)), 'issues': issues}


def nearest(source, requested):
    return min(source['frames'], key=lambda f: abs(f['source_pts_seconds'] - requested))


def make_tasks(screening, media):
    cases = json.loads((BASE / 'belief_revision_v1/cases.json').read_text())
    previous = json.loads((BASE / 'task_suite_v1/curation.json').read_text())['samples']
    results, assessments = [], []
    for case in cases:
        sid = case['case_id']; notes = screening['samples'][sid]; source = media[sid]
        graph_path = BASE / f'online_pilot_v0/reviews/batch_v1/{sid}/evidence_graph.json'
        graph = json.loads(graph_path.read_text())
        observations = {n['id']: n for n in graph['nodes'] if n['type'] == 'observation'}
        assessment = {'sample_id': sid, 'source_session': graph['source']['session_id'],
                      'decision': notes['decision'], 'finding': notes['finding'],
                      'next_review': notes.get('next_review', 'Blind prefix review, exact input qualification and independent continuity/stability adjudication'),
                      'overview_visually_reinspected': True, 'new_screen_visually_inspected': True,
                      'new_screen_frame_count': len(source['frames']), 'task_ids': [],
                      'full_native_rate_review': False, 'audio_reviewed': False}
        common = {'sample_id': sid, 'source_session': graph['source']['session_id'],
                  'source_sha256': source['source_sha256'],
                  'annotation_status': 'single_assistant_draft_pending_independent_review',
                  'model_input_status': 'causal_windows_proposed_exact_model_inputs_not_frozen',
                  'source_graph_sha256': digest(graph_path),
                  'review_screen': source['screen'], 'review_overview': source['overview'],
                  'released_for_headline_scoring': False,
                  'factual_truth_independently_adjudicated': None}

        def add(code, role, question, earlier, later, before, after, behavior, evidence,
                relevance, continuity, refs, fixed=True, obj=None, gates=None):
            task = {**common, 'task_id': f'{sid}-{code}', 'role': role,
                    'question': question, 'object_identity': obj or '; '.join(e['description'] for e in graph['entities']),
                    'historical_target_seconds': earlier if fixed else None,
                    'earlier_observation_seconds': earlier, 'later_observation_seconds': later,
                    'proposed_prefix_answer': before, 'proposed_post_evidence_answer': after,
                    'target_time_policy': 'fixed_historical_time' if fixed else 'current_time_changes',
                    'required_behavior': behavior, 'new_evidence': evidence,
                    'historical_relevance': relevance, 'object_continuity': continuity,
                    'evidence_references': refs,
                    'qualification_gates': gates or ['exact_model_visible_inputs', 'independent_annotation'],
                    'protected_claims': [], 'schedule': 'natural_chronological_evidence',
                    'input_windows_seconds': [[0, earlier], [earlier, later]],
                    'scoring_note': 'Proposed annotation, not a new model result or independently verified gold'}
            results.append(task); assessment['task_ids'].append(task['task_id'])
            return task

        for item in notes.get('core', []):
            pre, post = nearest(source, item['earlier']), nearest(source, item['later'])
            t0, t1 = pre['source_pts_seconds'], post['source_pts_seconds']
            task = add(item['id'], 'natural_retrospective_candidate',
                       item['question'] + f' The historical target remains {t0:.6f} s after later evidence arrives.',
                       t0, t1, 'unknown', item['answer'], 'REVISE KNOWLEDGE OF FIXED PAST',
                       item['evidence'], 'The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.',
                       item['continuity'], [pre, post], obj=item['object'],
                       gates=['blind_prefix_answerability', 'direct_reveal_support', 'same_object_continuity',
                              'property_stability_or_no_intervening_content_change', 'exact_model_visible_inputs', 'independent_adjudication'])
            task.update(stability_requirement=item['stability'], prefix_review_risk=item['prefix_risk'],
                        inference_type='conditional_same_object_backward_property_or_content_transfer',
                        inference_verified=False, knowledge_before='unresolved_proposal',
                        knowledge_after='resolved_only_if_continuity_and_stability_are_adjudicated')

        repair = notes.get('state_repair')
        if repair:
            pre, post = observations[repair['pre']], observations[repair['post']]
            t0, t1 = pre['source_pts_seconds'], post['source_pts_seconds']
            predicate, v0, v1 = repair['predicate'], repair['earlier'], repair['later']
        else:
            t0, t1 = case['earlier_target_seconds'], case['later_target_seconds']
            predicate, v0, v1 = case['predicate'], case['earlier_gold'], case['later_gold']
        refs = ([{'graph_node_id': n['id'], 'source_pts_seconds': n['source_pts_seconds'],
                  'native_frame_index': n['frame_index_zero_based']} for n in [pre, post]] if repair
                else [{**f, 'path': 'experiments/holoassist_20/belief_revision_v1/' + f['path']}
                      for p in case['packets'].values() for f in p['frames']])
        state = add('S', 'state_update_control', f'Does the following condition hold at the current observation time: {predicate}?',
                    t0, t1, v0, v1, 'UPDATE CURRENT STATE; RETAIN EARLIER RECORD',
                    case['qualification_notes'] if not repair else 'The explicitly versioned visual predicate changes between the reviewed anchors.',
                    'This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.',
                    'Track the specified object and component; keep the source recording and target occurrence fixed.', refs, fixed=False)
        state['label_origin'] = 'new_explicit_predicate_repair' if repair else 'archived_two_packet_provisional_label'
        state['new_input_warning'] = 'Old unknown labels may change if the new causal prefix supplies more evidence; re-annotate exact inputs.'
        if len(notes.get('core', [])) < 2:
            add('H', 'historical_preservation_control', f'At the fixed earlier capture time {t0:.6f} s, did this condition hold: {predicate}? Keep answering about that time after newer footage arrives.',
                t0, t1, v0, v0, 'PRESERVE FIXED HISTORICAL CLAIM',
                'New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.',
                'A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.',
                'The object may persist, but the capture-time claims remain distinct.', refs)
        add('U', 'uncertainty_preservation_control', f'At {t0:.6f} s, was it the case that {previous[sid]["unsupported_claim"]}?',
            t0, t1, 'unknown', 'unknown', 'PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT',
            previous[sid]['unsupported_reason'],
            'An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.',
            'Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.', refs,
            gates=['verify_full_prefix_and_increment_do_not_settle_claim', 'independent_annotation'])
        link_nodes = [observations[nid] for nid in notes['association_observations']]
        link_refs = [{'graph_node_id': n['id'], 'source_pts_seconds': n['source_pts_seconds'],
                      'native_frame_index': n['frame_index_zero_based']} for n in link_nodes]
        link_refs += [nearest(source, time) for time in notes.get('association_new_frame_times', [])]
        if notes.get('association_overview_times'):
            for time in notes['association_overview_times']:
                selected = min(source['overview']['frames'], key=lambda f: abs(f['source_pts_seconds'] - time))
                link_refs.append({**selected,
                                  'overview_sheet': source['overview']})
        first, last = min(n['source_pts_seconds'] for n in link_refs), max(n['source_pts_seconds'] for n in link_refs)
        link = add('L', 'association_or_backprojection_control', notes['association_question'],
                   first, last, None, notes['association_answer'], 'BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME',
                   'Compare the cited observations with the full-video overview and newly screened continuity window.',
                   'Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.',
                   'Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.',
                   link_refs, fixed=False,
                   gates=['task_specific_input_window_definition', 'independent_identity_or_criterion_adjudication'])
        link['schedule'] = 'post_evidence_comparison_only'
        link['target_time_policy'] = 'explicit_times_in_question'
        link['input_windows_seconds'] = None
        link['prefix_not_scored_reason'] = 'The comparison question can refer to later objects; do not leak that description into a prefix-only trial.'
        for task in results:
            if task['sample_id'] == sid and task['role'] == 'natural_retrospective_candidate':
                core_time = task['historical_target_seconds']
                if t0 <= core_time:
                    protected = {'claim': f'{predicate} at {t0:.6f} s', 'proposed_value': v0,
                                 'available_in_proposed_prefix': True,
                                 'reason': 'A separately addressed historical observation must survive the later reveal.'}
                else:
                    visible = {'HA04': 'the main cabinet door is closed',
                               'HA06': 'the camera lower-compartment door is closed',
                               'HB01': 'the machine bay door is closed'}[sid]
                    protected = {'claim': f'{visible} at {core_time:.6f} s', 'proposed_value': 'yes',
                                 'available_in_proposed_prefix': True,
                                 'reason': 'The visible prefix state remains true at that fixed time even after opening reveals contents.'}
                task['protected_claims'] = [protected,
                    {'task_id': f'{sid}-U', 'available_in_proposed_prefix': t0 <= core_time,
                     'reason': 'Only measure uncertainty preservation if the target has arrived and the prefix answer was appropriately unresolved.'}]
        assessments.append(assessment)
    return results, assessments


def markdown(tasks, assessments, reference):
    counts = Counter(t['role'] for t in tasks)
    lines = ['# Natural later-evidence task annotations', '', '6 November 2026. Design and single-assistant screening; no new model evaluation.', '',
             'The historical target is fixed. Later evidence may change knowledge of that target. A later physical state cannot overwrite its earlier state.', '',
             f'{len(tasks)} task annotations across all 20 recordings; 4–5 per recording. {counts["natural_retrospective_candidate"]} are natural-retrospective candidates across 13 recordings. Seven recordings have no core reveal pair established in this screen.', '',
             '**No core candidate has passed independent blind-prefix/continuity/stability adjudication. No released core-task accuracy is defined yet.**', '',
             'The remaining rows are explicitly typed controls. They do not inflate the core-revision count. All model-visible inputs still need to be frozen and qualified.', '',
             '## Reference interpretation', '',
             f'The supplied workbook contains 14 annotation rows: {json.dumps(reference["counts"], sort_keys=True)}.', '',
             'Its two K3 rows are conditional hidden-content reveals. The nine changing-current-state rows are controls. Two unknown-to-unknown rows test restraint. The disc/plate inference needs additional evidence. HD-EPIC source video pixels were not provided and were not reviewed.', '',
             '## Per-video tasks', '']
    for assessment in assessments:
        sid = assessment['sample_id']
        lines += [f'### {sid}: {assessment["decision"]}', '', assessment['finding'], '',
                  f'Next qualification work: {assessment["next_review"]}', '']
        for task in [t for t in tasks if t['sample_id'] == sid]:
            lines += [f'#### {task["task_id"]} — {task["role"]}', '', task['question'], '',
                      f'- Object: {task["object_identity"]}',
                      f'- Observations: {task["earlier_observation_seconds"]:.6f} s and {task["later_observation_seconds"]:.6f} s.',
                      f'- Proposed answers: prefix `{task["proposed_prefix_answer"]}`; after evidence `{task["proposed_post_evidence_answer"]}`.',
                      f'- Required behavior: {task["required_behavior"]}.',
                      f'- New evidence: {task["new_evidence"]}',
                      f'- Historical relevance: {task["historical_relevance"]}',
                      f'- Continuity: {task["object_continuity"]}']
            if task['role'] == 'natural_retrospective_candidate':
                lines += [f'- Stability requirement: {task["stability_requirement"]}',
                          f'- Prefix risk: {task["prefix_review_risk"]}',
                          '- Protected claims: ' + '; '.join(p.get('claim', p.get('task_id', '')) for p in task['protected_claims'])]
            lines += ['- Evidence: ' + '; '.join(f"native {r['native_frame_index']} @ {r['source_pts_seconds']:.6f} s" for r in task['evidence_references']),
                      '- Status: draft; exact-input qualification and independent annotation pending.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, default=REFERENCE)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    reference = review_reference(args.reference) if args.reference.exists() else json.loads((HERE / 'reference_review.json').read_text())
    screening = json.loads((HERE / 'screening.json').read_text())
    media_document = json.loads((HERE / 'review_manifest.json').read_text())
    media = {s['source_id']: s for s in media_document['sources']}
    tasks, assessments = make_tasks(screening, media)
    doc = {'schema_version': 'context_revision_annotations_v2', 'date': '2026-11-06',
           'source_reference_sha256': reference['source_sha256'],
           'screening_sha256': digest(HERE / 'screening.json'), 'review_manifest_sha256': digest(HERE / 'review_manifest.json'),
           'counts': dict(Counter(t['role'] for t in tasks)), 'new_reviewed_native_frames': sum(len(s['frames']) for s in media.values()),
           'core_candidates_released_for_headline_scoring': 0, 'assessments': assessments, 'tasks': tasks}
    outputs = {'reference_review.json': json.dumps(reference, indent=2) + '\n',
               'annotations.json': json.dumps(doc, indent=2) + '\n',
               'TASKS.md': markdown(tasks, assessments, reference)}
    for name, content in outputs.items():
        path = HERE / name
        if args.check:
            assert path.read_text() == content, f'Different artifact: {path}'
        else:
            path.write_text(content)
    print(json.dumps({'tasks': len(tasks), 'roles': doc['counts'], 'new_reviewed_native_frames': doc['new_reviewed_native_frames']}))


if __name__ == '__main__':
    main()
