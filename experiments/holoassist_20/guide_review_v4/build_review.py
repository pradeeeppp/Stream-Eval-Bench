"""Transform the earlier 20-video draft into an explicitly provisional guide review.

Run from any directory. --check checks deterministic outputs and source/frame
integrity without rewriting them. This does not adjudicate semantic labels.
"""

import argparse
from collections import Counter
import copy
import hashlib
import json
from pathlib import Path

from review_notes import NOTES

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = HERE.parent
ROLE_R = 'natural_retrospective_candidate'
ROLE_L = 'association_or_backprojection_control'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def encode(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + '\n'


def jsonl(rows):
    return ''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows)


def build():
    old_path = BASE / 'context_revision_v2/annotations.json'
    old = load(old_path)
    media = load(HERE / 'media_manifest.json')
    detail = {s['sample_id']: s for s in load(HERE / 'detail_manifest.json')['sources']}
    assert len(media['sources']) == len(NOTES) == 20
    assert {s['sample_id'] for s in media['sources']} == set(NOTES)
    outputs, all_tasks, rows, trials, sample_summary = {}, [], [], [], []
    for source in media['sources']:
        sid = source['sample_id']
        note = NOTES[sid]
        frames = source['frames']
        tasks = copy.deepcopy([t for t in old['tasks'] if t['sample_id'] == sid])
        source_graph_path = BASE / f'online_pilot_v0/reviews/batch_v1/{sid}/evidence_graph.json'
        graph_old = load(source_graph_path)
        anchors = [dict(observation_id=f'{sid}:anchor:{sec}',
                        snapshot_id=f'{sid}:frame:{sec}',
                        source_pts_seconds=frames[sec]['actual_pts_seconds'],
                        description=description,
                        visible_object_ids=[f'{sid}:O{i:02d}' for i in ids],
                        object_list_exhaustive=False)
                   for sec, description, ids in note['anchors']]
        inventory = [dict(object_id=f'{sid}:O{i:02d}', description=description,
                          identity_status='provisional',
                          first_seen_seconds=None, last_seen_seconds=None,
                          first_last_visibility_status='not_exhaustively_labeled',
                          relationships=[], continuity_evidence=[], similar_objects=[],
                          annotation_status='inventory_seed_requires_instance_and_relationship_review',
                          anchor_observation_ids=[a['observation_id'] for a in anchors
                                                  if f'{sid}:O{i:02d}' in a['visible_object_ids']])
                     for i, description in enumerate(note['inventory'], 1)]
        if 'new_candidate' in note:
            c = note['new_candidate']
            a, b = frames[c['earlier_second']], frames[c['later_second']]
            target = a['actual_pts_seconds']
            tasks.append(dict(
                task_id=f'{sid}-R1', sample_id=sid, role=ROLE_R,
                object_identity=inventory[c['object_id'] - 1]['description'],
                object_ids=[inventory[c['object_id'] - 1]['object_id']],
                predicate=c['predicate'],
                question=c['question'].format(target=target),
                historical_target_seconds=target,
                earlier_observation_seconds=target,
                later_observation_seconds=b['actual_pts_seconds'],
                proposed_prefix_answer='UNKNOWN',
                proposed_post_evidence_answer=c['answer'],
                target_time_policy='fixed_historical_time',
                required_behavior='REVISE KNOWLEDGE OF FIXED PAST',
                new_evidence=note['finding'], historical_relevance=c['continuity'],
                object_continuity=c['continuity'], stability_requirement=c['continuity'],
                evidence_references=[a,b], protected_claims=[],
                label_origin='new_nonblind_guide_screen',
                inference_type='conditional_same_object_backward_property_transfer',
                inference_verified=False,
            ))
        graph_nodes = [dict(id=o['object_id'], type='object', **{k:v for k,v in o.items() if k!='object_id'})
                       for o in inventory]
        graph_nodes += [dict(id=f'{sid}:frame:{f["requested_seconds"]}', type='snapshot', **f)
                        for f in frames]
        graph_nodes += [dict(id=a['observation_id'], type='observation', **a) for a in anchors]
        edges = [dict(source=a['snapshot_id'], target=a['observation_id'],
                      relation='supports_provisional_visual_description') for a in anchors]
        for a in anchors:
            edges += [dict(source=a['observation_id'], target=o, relation='observes')
                      for o in a['visible_object_ids']]
        # Imported nodes remain namespaced, with their own source/frame provenance.
        # They are not automatically re-admitted as gold for the 1 Hz rendition.
        for node in graph_old['nodes']:
            graph_nodes.append(dict(id=f'{sid}:legacy:{node["id"]}', type='legacy_annotation',
                                    legacy_record=node, semantic_revalidation_required=True))
        for task in tasks:
            tid = task['task_id']
            task['annotation_status'] = 'guide_screen_provisional_not_gold'
            task['released_for_headline_scoring'] = False
            task['factual_truth_independently_adjudicated'] = None
            task['source_sha256'] = source['source_sha256']
            task['model_input_status'] = 'exact_1hz_review_packets_frozen_labels_not_adjudicated'
            task['source_annotation_id'] = tid if tid in {t['task_id'] for t in old['tasks']} else None
            task['knowledge_transition'] = 'unknown_to_known_proposal' if task['role'] == ROLE_R else 'control'
            task['observed_wrong_prior'] = None
            task['review_decision'] = (note['decision'] if task['role'] == ROLE_R else 'retain_control_draft')
            task['review_risks'] = note['risks']
            task['question_atomicity_status'] = 'needs_independent_review'
            task['object_registry_mapping_status'] = 'new_candidate_explicit' if task.get('object_ids') else 'legacy_description_needs_mapping'
            task['guide_required_review'] = [
                'blind_prefix_answerability', 'full_motion_continuity',
                'question_atomicity_and_object_mapping', 'exact_1hz_packet_answerability',
                'two_protected_claims_available_before_reveal', 'independent_adjudication',
            ]
            # Retain the proposed legacy answers as provenance, never as gold for
            # a changed sampling/cutoff. A null expected answer prevents accidental scoring.
            t0, t1 = task['earlier_observation_seconds'], task['later_observation_seconds']
            post_frame = next((f for f in frames if f['actual_pts_seconds'] >= t1), frames[-1])
            post_cutoff = max(t1, post_frame['actual_pts_seconds']) + 0.000001
            checkpoints = [('after_evidence', post_cutoff)]
            if task['role'] != ROLE_L:
                checkpoints.insert(0, ('prefix', t0 + 0.000001))
            task['query_schedule'] = []
            for stage, cutoff in checkpoints:
                # Half-open [0, cutoff), using actual capture PTS. No contact-sheet
                # captions, graphs, answers or later object descriptions are exposed.
                observed = [f for f in frames if f['actual_pts_seconds'] < cutoff]
                trial_id = f'{tid}:{stage}'
                packet = dict(trial_id=trial_id, task_id=tid, sample_id=sid,
                              stage=stage, input_protocol='full_history_review',
                              instruction='Track the specified object and answer using only the video observed so far.',
                              question=task['question'], cutoff_seconds=round(cutoff,6),
                              reference_time_seconds=task.get('historical_target_seconds'),
                              source_sha256=source['source_sha256'],
                              frame_paths=[f['path'] for f in observed], audio_included=False)
                trials.append(packet)
                task['query_schedule'].append(dict(trial_id=trial_id, stage=stage,
                    cutoff_seconds=round(cutoff,6), interval_convention='[0, cutoff)',
                    frame_count=len(observed), expected_answer=None,
                    label_status='not_adjudicated_for_this_exact_packet'))
            # A single check of unrelated historical claims at t0 is not a later
            # retention test. Follow-up is intentionally blocked until its labels
            # and protected claims have been reviewed, rather than inventing answers.
            task['followup_after_distractor'] = dict(status='not_adjudicated', cutoff_seconds=None,
                                                    expected_answer=None)
            task['protected_claim_review'] = dict(
                status='incomplete_two_prefix_supported_claims_required',
                legacy_claims_preserved_as_proposals=True)
            graph_nodes.append(dict(id=tid, type='target_claim', question=task['question'],
                                    historical_reference_seconds=task.get('historical_target_seconds'),
                                    target_time_policy=task['target_time_policy'],
                                    admitted=False))
            for ref in task.get('evidence_references', []):
                node_id = ref.get('graph_node_id')
                if node_id:
                    edges.append(dict(source=f'{sid}:legacy:{node_id}', target=tid,
                                      relation='legacy_proposed_evidence', verified=False))
            graph_nodes += [dict(id=f'{tid}:arrival', type='evidence_arrival',
                                 evidence_interval_seconds=[t0,t1],
                                 capture_equals_arrival=True,
                                 evidence_references=task.get('evidence_references', []))]
            if task['role'] == ROLE_R:
                graph_nodes.append(dict(id=f'{tid}:exposure_event', type='physical_event',
                    description='Later exposure action, distinct from the earlier hidden property',
                    bounding_interval_seconds=[t0,t1], action_boundaries='not_continuously_adjudicated'))
                edges.append(dict(source=f'{tid}:arrival', target=f'{tid}:exposure_event',
                                  relation='depicts_later_exposure', verified=False))
                edges.append(dict(source=f'{tid}:arrival', target=tid,
                    relation='refines', evidence_effect='refines', occurrence_relation='new_event',
                    inference='later_exposure_of_stable_earlier_property',
                    continuity_argument=task['object_continuity'],
                    stability_requirement=task.get('stability_requirement'),
                    verified=False))
                # The hidden earlier fact and later exposing action are distinct.
                graph_nodes.append(dict(id=f'{tid}:reference', type='historical_reference',
                                        source_seconds=task['historical_target_seconds']))
                edges.append(dict(source=tid, target=f'{tid}:reference', relation='about_fixed_past'))
            elif task['role'] == 'state_update_control':
                edges.append(dict(source=f'{tid}:arrival', target=tid,
                    relation='new_current_state', evidence_effect='refines', occurrence_relation='new_event', verified=False))
            else:
                edges.append(dict(source=f'{tid}:arrival', target=tid,
                    relation='unresolved' if task['role']=='uncertainty_preservation_control' else 'preservation_or_attribution_check',
                    evidence_effect='unresolved' if task['role'] in ['uncertainty_preservation_control', ROLE_L] else 'no_new_information',
                    occurrence_relation='unresolvable', verified=False))
            row = dict(video_id=sid,case_id=tid,task_label=task['role'],
                task_instruction='Track the specified object and answer only from evidence available by the query cutoff.',
                target_question=task['question'],object_identity=task['object_identity'],
                earlier_timestamp=t0,earlier_ground_truth=None,evidence_start=t0,evidence_end=t1,
                evidence_ground_truth=None,query_time=round(post_cutoff,6),
                query_evidence_relation='after proposed evidence',
                delta_time_sec=round(post_cutoff-t1,6),new_evidence=task['new_evidence'],
                historical_relevance=task['historical_relevance'],object_continuity=task['object_continuity'],
                required_behaviour=task['required_behavior'],
                evidence_citation_earlier=[r for r in task.get('evidence_references',[])
                                          if r.get('source_pts_seconds',r.get('actual_pts_seconds',float('inf'))) <= t0],
                evidence_segments=task.get('evidence_references',[]),
                answer_validity_start=None,answer_validity_end=None,
                historical_reference_seconds=task.get('historical_target_seconds'),
                query_schedule=task['query_schedule'],
                proposed_earlier_answer=task['proposed_prefix_answer'],
                proposed_evidence_answer=task['proposed_post_evidence_answer'],
                annotation_status=task['annotation_status'])
            rows.append(row)
        # Per-second scene context is deliberately distinct from a frame-exact
        # annotation. Null means unannotated, not absent or invisible.
        observations = []
        for f in frames:
            second=f['requested_seconds']
            phase=next(text for start,end,text in note['segments'] if start<=second<end)
            observations.append(dict(snapshot_id=f'{sid}:frame:{second}', **f,
                scene_context=phase, scene_context_scope='phase_summary_not_frame_exact_assertion',
                visible_object_ids=None, actions=None, states_and_relationships=None,
                visibility_and_uncertainty='per_object_annotation_pending', new_information=None,
                annotation_status='scene_context_only',
                anchored_observations=[a for a in anchors if a['snapshot_id']==f'{sid}:frame:{second}']))
        record=dict(schema_version='guide_review_v4',sample_id=sid,source_video=source['source_video'],
            source_sha256=source['source_sha256'],review_decision=note['decision'],
            usefulness_finding=note['finding'],risks=note['risks'],
            review_coverage=dict(full_1hz_contact_sheet_screen=True,
                inspected_contact_sheets=source['sheets'],
                additional_detail_window=detail.get(sid),
                continuous_full_native_rate_review=False,independent_prefix_review=False,
                exhaustive_frame_object_tracking=False),
            object_registry=inventory,scene_context_segments=note['segments'],
            anchor_observations=anchors,tasks=tasks,
            evidence_graph=f'experiments/holoassist_20/guide_review_v4/samples/{sid}/evidence_graph.json',
            source_graph=dict(path=source_graph_path.relative_to(ROOT).as_posix(),sha256=digest(source_graph_path)))
        outputs[f'samples/{sid}/annotation.json']=encode(record)
        outputs[f'samples/{sid}/observations.jsonl']=jsonl(observations)
        outputs[f'samples/{sid}/evidence_graph.json']=encode(dict(
            schema_version='guide_evidence_graph_v1', sample_id=sid,
            interpretation='provisional claim/evidence graph; edges are annotation hypotheses, not independently verified gold',
            nodes=graph_nodes,edges=edges))
        sample_summary.append(dict(sample_id=sid,decision=note['decision'],finding=note['finding'],
            tasks=len(tasks),snapshots=len(frames),object_inventory_entries=len(inventory),
            revision_candidates=[t['task_id'] for t in tasks if t['role']==ROLE_R]))
        all_tasks.extend(tasks)
    counts=dict(videos=len(sample_summary),snapshots=sum(s['snapshots'] for s in sample_summary),
        contact_sheets=sum(len(s['sheets']) for s in media['sources']),
        additional_detail_frames=sum(len(s['frames']) for s in detail.values()),
        tasks=len(all_tasks),query_packets=len(trials),roles=dict(Counter(t['role'] for t in all_tasks)),
        decisions=dict(Counter(s['decision'] for s in sample_summary)),independently_admitted_revision_cases=0)
    summary=dict(schema_version='guide_review_v4',review_date='2026-12-11',counts=counts,
        guide_sha256=digest(ROOT/'docs/VIDEO_ANNOTATION_GUIDE.md'),
        source_annotations=dict(path=old_path.relative_to(ROOT).as_posix(),sha256=digest(old_path)),
        manual_notes_sha256=digest(HERE/'review_notes.py'),
        sampling_manifest_sha256=digest(HERE/'media_manifest.json'),
        detail_manifest_sha256=digest(HERE/'detail_manifest.json'),samples=sample_summary,
        status='screening_and_structural_transformation_complete_full_guide_annotation_incomplete')
    outputs['summary.json']=encode(summary)
    outputs['tasks.json']=encode(dict(schema_version='guide_tasks_v1',tasks=all_tasks))
    outputs['guide_rows.json']=encode(dict(column_order='A–V as in VIDEO_ANNOTATION_GUIDE.md; extra explicit temporal/proposal fields follow',
        delta_definition='query_time minus evidence_end',rows=rows))
    outputs['model_review_packets.jsonl']=jsonl(trials)
    lines=['# Transformed task review','',
        'All labels below are proposals. The exact 1 Hz packets have null gold answers until adjudication. '
        'Fixed historical targets remain unchanged. Comparison tasks are asked only after their later evidence. '
        'No post-distractor retention label has been invented.','']
    for sample in sample_summary:
        sid=sample['sample_id']
        lines += [f'## {sid} — {sample["decision"]}','',sample['finding'],'']
        for task in [t for t in all_tasks if t['sample_id']==sid]:
            checkpoints='; '.join(f'{q["stage"]}: input [0, {q["cutoff_seconds"]:.6f}) s' for q in task['query_schedule'])
            lines += [f'### {task["task_id"]} · {task["role"]}','',task['question'],'',
                f'- Reference time: {task.get("historical_target_seconds")} s; policy: `{task["target_time_policy"]}`.',
                f'- Queries: {checkpoints}.',
                f'- Proposed answers: {task["proposed_prefix_answer"]} → {task["proposed_post_evidence_answer"]}.',
                f'- Evidence link: {task["object_continuity"]}',
                '- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.','']
    outputs['TASKS.md']='\n'.join(lines).rstrip()+'\n'
    return outputs, summary


def verify(outputs, summary):
    media=load(HERE/'media_manifest.json')
    detail=load(HERE/'detail_manifest.json')
    tasks=json.loads(outputs['tasks.json'])['tasks']
    ids=[t['task_id'] for t in tasks]
    assert len(ids)==len(set(ids))==95
    assert {s['sample_id'] for s in summary['samples']}==set(NOTES)
    for s in media['sources']:
        assert digest(ROOT/s['source_video'])==s['source_sha256']
        pts_path=BASE/f'full_review/batch_v1/{s["sample_id"]}/pts.json'
        assert digest(pts_path)==s['pts_sha256']
        pts=load(pts_path)
        assert len(s['frames'])==int(pts[-1])+1
        for n,f in enumerate(s['frames']):
            assert n==f['requested_seconds']
            assert pts[f['native_frame_index']]==f['actual_pts_seconds']<=n
            assert f['native_frame_index']+1==len(pts) or pts[f['native_frame_index']+1]>n
            assert digest(ROOT/f['path'])==f['sha256']
        for sheet in s['sheets']:
            assert digest(ROOT/sheet['path'])==sheet['sha256']
    for s in detail['sources']:
        pts=load(BASE/f'full_review/batch_v1/{s["sample_id"]}/pts.json')
        for f in s['frames']:
            assert pts[f['native_frame_index']]==f['actual_pts_seconds']
            assert digest(ROOT/f['path'])==f['sha256']
    for t in tasks:
        assert not t['released_for_headline_scoring']
        assert t['earlier_observation_seconds']<=t['later_observation_seconds']
        if t['target_time_policy']=='fixed_historical_time':
            assert t['historical_target_seconds'] is not None
        if t['role']==ROLE_L:
            assert [q['stage'] for q in t['query_schedule']]==['after_evidence']
        assert all(q['expected_answer'] is None for q in t['query_schedule'])
        for ref in t['evidence_references']:
            if 'path' in ref and 'sha256' in ref:
                assert digest(ROOT/ref['path'])==ref['sha256']
    for sid in NOTES:
        graph=json.loads(outputs[f'samples/{sid}/evidence_graph.json'])
        node_ids=[n['id'] for n in graph['nodes']]
        assert len(node_ids)==len(set(node_ids))
        for e in graph['edges']:
            assert e['source'] in node_ids and e['target'] in node_ids
    frames={f['path']:f for s in media['sources'] for f in s['frames']}
    for line in outputs['model_review_packets.jsonl'].splitlines():
        packet=json.loads(line)
        assert all(frames[p]['actual_pts_seconds']<packet['cutoff_seconds'] for p in packet['frame_paths'])
        assert 'expected_answer' not in packet and 'evidence_references' not in packet
    return dict(status='passed',source_hashes=20,snapshots=3245,detail_frames=57,
                unique_tasks=95,query_packets=summary['counts']['query_packets'],
                checks=['source and source-PTS hashes','latest-at-or-before native sampling',
                        'frame and sheet hashes','legacy evidence hashes','unique IDs',
                        'graph endpoints','causal packet cutoffs','post-only comparison scheduling',
                        'null gold labels and scoring exclusion'],
                semantic_gold_validation=False)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    outputs,summary=build()
    validation=verify(outputs,summary)
    outputs['validation.json']=encode(validation)
    for rel,content in outputs.items():
        path=HERE/rel
        if args.check:
            assert path.read_text()==content, f'stale generated output: {rel}'
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(content)
    print(encode(dict(counts=summary['counts'],validation=validation)))


if __name__=='__main__':
    main()
