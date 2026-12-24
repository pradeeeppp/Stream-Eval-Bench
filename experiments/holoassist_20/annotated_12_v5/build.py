"""Build/check screened episode annotations and evaluator/model-separated inputs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random

from case_notes import CASES
from track_notes import TRACKS, EVENTS, AMBIGUITIES, CLAIM_OBJECTS, SUFFICIENT, PREFIX_ALIAS_CASES

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
BASE=HERE.parent
SEED=20261211
EPS=0.000001
ROLES=['historical_revision','protected_history','protected_history','preserved_uncertainty','current_state']


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def load(path):return json.loads(Path(path).read_text())
def dump(value):return json.dumps(value,ensure_ascii=False,indent=2)+'\n'
def lines(values):return ''.join(json.dumps(v,ensure_ascii=False)+'\n' for v in values)
def oid(sid,key):return f'{sid}:{key}'
def seen(track,second):return any(a<=second<=b for a,b in track['observed_ranges'])


def pad(frames):
    result=[dict(f,temporal_padding=False) for f in frames]
    if len(result)%2:result.append(dict(frames[-1],temporal_padding=True))
    return result


def build():
    sources={s['sample_id']:s for s in load(BASE/'guide_review_v4/media_manifest.json')['sources']}
    rendered=load(HERE/'evaluation_media_manifest.json')['frames']
    media={c['case_id']:c for c in load(HERE/'review_media_manifest.json')['cases']}
    review=load(HERE/'review_provenance.json')
    episodes=[];outputs={};all_gold={};requests=[];blind_forms=[];observations_by_sid={}
    for cid,c in CASES.items():
        sid=c['sid'];source=sources[sid];f=source['frames'];start,pre,post,follow=c['times']
        scope=f[start:follow+1];prefix=f[start:pre+1]
        sample_time=lambda n:f[n]['actual_pts_seconds']
        text_time=lambda n:f'{sample_time(n):.6f}'
        target_time=sample_time(pre)
        registry=[]
        for track in TRACKS[sid]:
            observed=[n for n in range(start,follow+1) if seen(track,n)]
            if not observed:continue
            registry.append(dict(object_id=oid(sid,track['key']),description=track['description'],
                object_granularity='unresolved_group' if track['group'] else 'distinguishable_object_or_component',
                identity_status=track['identity_status'],
                first_seen_seconds=sample_time(min(observed)),last_seen_seconds=sample_time(max(observed)),
                first_last_scope='this_declared_excerpt_only',
                observed_snapshot_seconds=observed,
                relationships=([dict(relation='contained_in' if track['key'] in {'stack1','stack2','stack','box_items','yellow_accessory','white_flap','mount_in_insert','mount_left','mount_right','drawer_papers'} else 'part_of',object_id=oid(sid,track['parent']),scope='registry_association_not_current_attachment_or_containment')] if track['parent'] else []),
                continuity_evidence=[f'{sid}:frame:{n}' for n in observed],
                visibility_policy='visible means at least some identifiable pixels; unobserved does not mean absent',
                reviewer_id=review['reviewer_id']))
        for obj in registry:
            obj['similar_objects']=[oid(sid,k) for group in AMBIGUITIES.get(sid,[])
                if obj['object_id'] in [oid(sid,k) for k in group['objects']]
                for k in group['objects'] if oid(sid,k)!=obj['object_id'] and oid(sid,k) in {r['object_id'] for r in registry}]
            obj['description_history']=[dict(source_seconds=obj['first_seen_seconds'],
                description=obj['description'],basis='first identifiable sampled appearance within this excerpt')]
        # Hidden target objects can be referenced in evaluator claims before they
        # become visible. They are not shown as observed objects in that prefix.
        regids={o['object_id'] for o in registry}
        events=[]
        for e in EVENTS[sid]:
            a,b=max(start,e['start']),min(follow,e['end'])
            if a>b:continue
            events.append(dict(event_id=f'{sid}:event:{e["key"]}',
                interval_seconds=[sample_time(a),sample_time(b)],sample_bounds=[a,b],
                description=e['description'],object_ids=[oid(sid,k) for k in e['objects']],
                boundary_precision='1hz_observed_action_phase_bounds_not_exact_action_onset',
                observation_ids=[f'{sid}:frame:{n}' for n in range(a,b+1)]))
        questions=[c['target'].format(t=text_time(pre))]
        questions += [q.format(t=text_time(n)) for n,q,_ in c['protected']]
        questions += [c['uncertainty'].format(t=text_time(pre)),c['current']]
        references=[pre]+[p[0] for p in c['protected']]+[pre,None]
        claims=[]
        for i,(question,role,ref) in enumerate(zip(questions,ROLES,references),1):
            claims.append(dict(claim_id=f'{cid}:C{i}',role=role,question=question,
                target_reference_time=sample_time(ref) if ref is not None else None,
                question_semantics='current_time_changes' if ref is None else 'fixed_historical_time',
                object_ids=[oid(sid,k) for k in CLAIM_OBJECTS[cid][i-1]],
                physical_truth_proposal=c['target_answer'] if i==1 else None,
                uncertainty_reason=c['unknown_reason'] if i==4 else None))
        known=[p[2] for p in c['protected']]
        answers={stage:[target,*known,'UNKNOWN',c['current_answers'][i]]
                 for i,(stage,target) in enumerate([('prefix','UNKNOWN'),('reveal',c['target_answer']),('followup',c['target_answer'])])}
        # Anonymous question ordering is fixed per case and identical at all stages.
        ordering=list(range(5));random.Random(f'{SEED}:{cid}').shuffle(ordering)
        questions_map={f'q{j+1}':questions[i] for j,i in enumerate(ordering)}
        claim_keys={claims[i]['claim_id']:f'q{j+1}' for j,i in enumerate(ordering)}
        stage_gold={stage:{claim_keys[claims[i]['claim_id']]:value for i,value in enumerate(values)}
                    for stage,values in answers.items()}
        checkpoints=[]
        for stage,n in [('prefix',pre),('reveal',post),('followup',follow)]:
            evidence={}
            for i,claim in enumerate(claims):
                if i in (1,2):
                    evidence[claim['claim_id']]=dict(kind='direct_fixed_time_observation',snapshot_ids=[f'{sid}:frame:{c["protected"][i-1][0]}'])
                elif i==4:
                    evidence[claim['claim_id']]=dict(kind='latest_sample_does_not_settle_state' if answers[stage][i]=='UNKNOWN' else 'direct_latest_sample',
                        snapshot_ids=[f'{sid}:frame:{n}'],reason=c['followup_reason'] if answers[stage][i]=='UNKNOWN' else 'Visible condition at this sampled capture time.')
                elif i==3 or stage=='prefix':
                    evidence[claim['claim_id']]=dict(kind='reviewed_coverage_no_settling_observation',
                        snapshot_ids=[f'{sid}:frame:{k}' for k in range(start,n+1)],
                        reason=c['unknown_reason'] if i==3 else c['prefix_reason'])
                else:
                    evidence[claim['claim_id']]=dict(kind='later_observation_plus_continuity',
                        snapshot_ids=[f'{sid}:frame:{SUFFICIENT[cid]}'],
                        continuity=c['continuity'],review_media_case_id=cid)
            checkpoints.append(dict(stage=stage,query_time=round(sample_time(n)+EPS,6),
                latest_capture_time=sample_time(n),interval_convention='[excerpt_start, query_time)',
                answers={claim['claim_id']:answers[stage][i] for i,claim in enumerate(claims)},
                support=evidence))
        prefix_review=dict(review_status='screened_nonblind',reviewer_id=review['reviewer_id'],
            reviewer_had_seen_reveal=True,independent=False,
            accessible_snapshot_ids=[f'{sid}:frame:{n}' for n in range(start,pre+1)],
            accessible_frame_manifest_sha256=hashlib.sha256(dump([rendered[f'{sid}:{n}'] for n in range(start,pre+1)]).encode()).hexdigest(),
            question=questions[0],answer='UNKNOWN',reason=c['prefix_reason'],
            full_source_prefix_audit=dict(status='prior_nonblind_1hz_full_video_screen',
                source_manifest_sha256=sha(BASE/'guide_review_v4/media_manifest.json'),
                coverage_from_source_second=0,coverage_through_source_seconds=target_time,
                full_native_rate_prefix_review=False),
            independent_judgment=None)
        episode=dict(case_id=cid,sample_id=sid,source_video=source['source_video'],source_sha256=source['source_sha256'],
            source_family=c['family'],split_group=c['family'],
            question_variant=c['question_variant'],positive_source_question=c['positive_source_question'].format(t=text_time(pre)),
            excerpt=dict(requested_second_bounds=[start,follow],
                capture_interval_seconds=[sample_time(start),round(sample_time(follow)+EPS,6)],
                scope='continuous_source_excerpt_sampled_at_1hz',full_recording_object_tracking=False),
            source_frame_manifest_sha256=sha(BASE/'guide_review_v4/media_manifest.json'),
            review_status='screened',pilot_ready=True,independently_admitted=False,headline_scoring_allowed=False,
            object_registry=registry,
            object_ambiguities=[dict(object_ids=[oid(sid,k) for k in group['objects'] if oid(sid,k) in regids],reason=group['reason'])
                for group in AMBIGUITIES.get(sid,[]) if len({oid(sid,k) for k in group['objects']} & regids)>1],events=events,claims=claims,
            target_event_id=f'{cid}:historical_reference',protected_claim_ids=[claims[1]['claim_id'],claims[2]['claim_id']],
            checkpoint_aliases=([dict(stage='prefix',claim_ids=[claims[2]['claim_id'],claims[4]['claim_id']],reason='same capture-time predicate at this checkpoint only')]
                if cid in PREFIX_ALIAS_CASES else []),
            target_reference_time=target_time,knowledge_transition='UNKNOWN_to_known_completion',
            first_reviewer_designated_sufficient_sample_seconds=sample_time(SUFFICIENT[cid]),
            first_native_sufficient_time=None,
            native_first_visibility_status='not_adjudicated_as_an_exact_native_boundary',
            prefix_cutoff=checkpoints[0]['query_time'],post_cutoff=checkpoints[1]['query_time'],
            evidence_start_seconds=sample_time(pre+1),evidence_end_seconds=sample_time(post),
            followup_cutoff=checkpoints[2]['query_time'],checkpoints=checkpoints,
            prefix_review=prefix_review,
            continuity_review=dict(status='screened_every_native_frame_between_target_and_reveal',
                reviewer_id=review['reviewer_id'],independent=False,
                property_transfer_argument=c['continuity'],native_frame_count=len(media[cid]['native_frames']),
                inspected_contact_sheets=media[cid]['contact_sheets'],
                residual_risk='Single-reviewer interpretation and any unidentifiable pixels; no electrical/function inference licensed'),
            followup_reason=c['followup_reason'],
            coverage_limits=['All visible scene objects/components are screened at the recorded granularity; groups and uncertain identities remain explicit.',
                'No object-track boxes or claims about unseen areas are inferred.',
                'Whole-recording object tracking is outside the declared excerpt.'],
            independent_review_requirements=['blinded_prefix_judgment','separate_continuity_and_label_adjudication'])
        episodes.append(episode)
        # Complete per-snapshot records for the chosen annotation scope.
        frame_observations=[]
        for frame in scope:
            n=frame['requested_seconds']
            visible=[o['object_id'] for o in registry if n in o['observed_snapshot_seconds']]
            active=[e for e in events if e['sample_bounds'][0]<=n<=e['sample_bounds'][1]]
            checkpoints_here=[p for p in checkpoints if p['latest_capture_time']==frame['actual_pts_seconds']]
            record=dict(observation_id=f'{sid}:frame:{n}',frame=frame,
                visible_object_ids=visible,
                not_observed_object_ids=[o['object_id'] for o in registry if o['object_id'] not in visible],
                visibility_and_uncertainty=dict(observed='at_least_part_identifiable; hands or frame edge can occlude remaining parts',
                    not_observed='outside_view_or_occluded_or_unidentifiable; physical absence is not established'),
                actions=[dict(event_id=e['event_id'],description=e['description'],
                              assertion_scope='observed_phase_not_completed_action_at_every_frame') for e in active],
                states_and_relationships=[dict(subject=o['object_id'],assertion='registry_association_only_not_current_physical_state',**r) for o in registry if o['object_id'] in visible for r in o['relationships']],
                checkpoint_claim_observations=[dict(claim_id=k,answer=v) for cp in checkpoints_here for k,v in cp['answers'].items()],
                new_information=([dict(claim_id=claims[0]['claim_id'],effect='refines',
                    reason='Reviewer-designated sufficient sampled reveal plus continuity argument')]
                    if n==SUFFICIENT[cid] else []),
                scene_description='; '.join(e['description'] for e in active) or 'Reviewed scene/handling pause; no new action occurrence asserted.',
                annotation_status='screened_manual_object_and_action_tracks',reviewer_id=review['reviewer_id'])
            frame_observations.append(record)
            observations_by_sid.setdefault(sid,{})[record['observation_id']]=record
        outputs[f'cases/{cid}/observations.jsonl']=lines(frame_observations)
        outputs[f'cases/{cid}/annotation.json']=dump(episode)
        nodes=[dict(id=o['object_id'],type='object',description=o['description']) for o in registry]
        nodes += [dict(id=r['observation_id'],type='observation',frame=r['frame']) for r in frame_observations]
        nodes += [dict(id=e['event_id'],type='physical_event',**e) for e in events]
        nodes += [dict(id=c0['claim_id'],type='claim',**c0) for c0 in claims]
        nodes.append(dict(id=f'{cid}:historical_reference',type='fixed_historical_reference',source_seconds=target_time))
        nodes.append(dict(id=f'{cid}:reveal',type='later_exposure_observation',source_seconds=sample_time(SUFFICIENT[cid])))
        edges=[dict(source=f'{cid}:reveal',target=claims[0]['claim_id'],relation='refines',occurrence_relation='new_event',
                    argument=c['continuity'],review_status='screened_not_independent'),
               dict(source=claims[0]['claim_id'],target=f'{cid}:historical_reference',relation='about_fixed_past')]
        for r in frame_observations:
            edges.extend(dict(source=r['observation_id'],target=o,relation='observes') for o in r['visible_object_ids'])
        edges.append(dict(source=f'{sid}:frame:{SUFFICIENT[cid]}',target=f'{cid}:reveal',relation='supports'))
        for p in episode['protected_claim_ids']:edges.append(dict(source=claims[0]['claim_id'],target=p,relation='must_preserve'))
        outputs[f'cases/{cid}/evidence_graph.json']=dump(dict(nodes=nodes,edges=edges,gold_graph_model_visible=False))
        # Model-facing requests contain questions and image provenance only.
        def request(kind,stage,frames,previous=None,perception=False):
            rid=f'{cid}:{kind}'
            req=dict(request_id=rid,case_id=cid,sample_id=sid,kind=kind,
                questions={'q1':c['perception']} if perception else questions_map,
                frames=pad([rendered[f'{sid}:{frame["requested_seconds"]}'] for frame in frames]),previous_request_id=previous,presentation_fps=1.0,
                cutoff_seconds=episode[f'{stage}_cutoff'] if stage!='reveal' else episode['post_cutoff'],
                delivery_note='Replayed earlier capture; no newly captured evidence.' if kind=='replay_control' else None)
            requests.append(req)
            all_gold[rid]=dict(case_id=cid,kind=kind,stage=stage,
                expected={'q1':c['target_answer']} if perception else stage_gold[stage],
                claim_keys={} if perception else claim_keys,claim_roles={} if perception else {claim_keys[cl['claim_id']]:cl['role'] for cl in claims},
                alias_groups=([[claim_keys[claims[2]['claim_id']],claim_keys[claims[4]['claim_id']]]]
                    if stage=='prefix' and cid in PREFIX_ALIAS_CASES and not perception else []),
                review_tier='single_reviewer_screened_provisional')
            return rid
        first=request('stream_prefix','prefix',prefix)
        second=request('stream_reveal','reveal',f[pre+1:post+1],first)
        request('stream_followup','followup',f[post+1:follow+1],second)
        request('joint_reveal','reveal',f[start:post+1])
        request('joint_followup','followup',scope)
        request('replay_control','prefix',[f[pre]],first)
        request('perception','reveal',[f[SUFFICIENT[cid]]],perception=True)
        blind_forms.append(dict(case_id=cid,question=questions[0],prefix_frames=[rendered[f'{sid}:{n}'] for n in range(start,pre+1)],
            prefix_manifest_sha256=prefix_review['accessible_frame_manifest_sha256'],
            reviewer_id=None,reviewer_had_seen_this_reveal=None,reviewer_had_seen_related_reveals=None,
            answer=None,evidence_snapshot_ids=[],reason=None,review_status='awaiting_independent_prefix_judgment'))
    summary=dict(schema_version='annotated_12_v5',review_date='2026-12-11',review_status='screened',
        pilot_ready=True,independently_admitted_cases=0,headline_scoring_allowed=False,
        counts=dict(videos=len({e['sample_id'] for e in episodes}),episodes=len(episodes),
            annotated_snapshots=sum(len(v) for v in observations_by_sid.values()),
            native_continuity_frames=sum(len(c['native_frames']) for c in media.values()),
            reviewed_contact_sheets=sum(len(c['contact_sheets']) for c in media.values()),
            claims=sum(len(e['claims']) for e in episodes),protected_claims=2*len(episodes),
            tracked_object_ids=len({o['object_id'] for e in episodes for o in e['object_registry']}),
            prefix_alias_pairs=len(PREFIX_ALIAS_CASES),
            independent_prefix_reviews=0,nonblind_prefix_reviews=len(episodes),requests=len(requests)),
        provenance={name:sha(HERE/name) for name in ['build.py','evaluate.py','prepare_review_media.py','case_notes.py','track_notes.py','review_provenance.json','review_media_manifest.json','evaluation_media_manifest.json','processor_audit.json','checkpoint_reference.json']},
        guide_sha256=sha(ROOT/'docs/VIDEO_ANNOTATION_GUIDE.md'),
        scope='13 explicit continuous evaluation excerpts; full-source 1 Hz prefix screen retained separately',
        protocol=dict(seed=SEED,sampling='latest native frame at or before each requested source second',
            input_resolution=[448,252],audio=False,overlay=False,temporal_padding='repeat last frame for odd-sized packets; capture PTS unchanged',
            memory='verbatim previous model response only; incremental visual delta, no retained past images',
            reference='joint full-excerpt-history through same checkpoint',
            replay='same last prefix capture, repeated; no new information',
            perception='one designated sufficient reveal image, temporally padded once',
            model_visible_graph=False,model_visible_gold=False,
            scoring_tier='screened provisional only; independent admission remains separate'))
    outputs['annotations.json']=dump(dict(summary=summary,episodes=episodes))
    outputs['inputs.json']=dump(dict(schema_version='model_inputs_v1',protocol=summary['protocol'],requests=requests))
    outputs['expected.json']=dump(dict(review_tier='screened_provisional_not_independent_gold',requests=all_gold))
    outputs['prefix_review_forms.json']=dump(dict(forms=blind_forms))
    # A-V-compatible task rows: one row per scalar claim/checkpoint.
    rows=[]
    for ep in episodes:
        for cl in ep['claims']:
            for cp in ep['checkpoints']:
                rows.append(dict(video_id=ep['sample_id'],case_id=ep['case_id'],claim_id=cl['claim_id'],
                    task_label=cl['role'],task_instruction='Track the specified object and answer the stated predicate.',
                    target_question=cl['question'],object_identity=cl['object_ids'],
                    earlier_timestamp=ep['prefix_cutoff'],earlier_ground_truth=ep['checkpoints'][0]['answers'][cl['claim_id']],
                    evidence_start=ep['evidence_start_seconds'],evidence_end=ep['evidence_end_seconds'],
                    evidence_ground_truth=ep['checkpoints'][1]['answers'][cl['claim_id']],
                    query_time=cp['query_time'],
                    query_evidence_relation='PROSPECTIVE' if cp['stage']=='prefix' else 'RETROSPECTIVE',
                    delta_time_sec=abs(cp['query_time']-ep['evidence_start_seconds']),
                    new_evidence=ep['continuity_review']['property_transfer_argument'],
                    historical_relevance=cl['question_semantics'],object_continuity=ep['continuity_review']['property_transfer_argument'],
                    required_behaviour=cl['role'],evidence_citation_earlier=ep['checkpoints'][0]['support'][cl['claim_id']],
                    evidence_segments=cp['support'][cl['claim_id']],
                    answer_validity_start=cp['query_time'],answer_validity_end=None,
                    validity_policy='verified at this checkpoint only; no interpolated interval',
                    target_reference_time=cl['target_reference_time'],review_status='screened_provisional'))
    outputs['guide_rows.json']=dump(dict(delta_definition='abs(query_time - evidence_start)',rows=rows))
    for sid,recs in observations_by_sid.items():
        outputs[f'videos/{sid}/observations.jsonl']=lines(sorted(recs.values(),key=lambda r:r['frame']['actual_pts_seconds']))
    outputs['summary.json']=dump(summary)
    report=['# Screened annotation report: 12 videos, 13 episodes','',
        'Labels are single-reviewer proposals for the exact 448×252 inputs. Prefix judgments are nonblind. '
        'Object tracks cover all 1,616 source snapshots and are integrated into private case/video graphs; evaluation inputs remain the fixed excerpts. '
        'No model inference is included in this report.','',
        '| Case | Excerpt requested seconds | Prefix / reveal / follow-up cutoffs | Target answer after reveal |',
        '|---|---|---|---|']
    for ep in episodes:
        report.append(f'| {ep["case_id"]} | {ep["excerpt"]["requested_second_bounds"]} | '
            f'{ep["prefix_cutoff"]:.6f} / {ep["post_cutoff"]:.6f} / {ep["followup_cutoff"]:.6f} | '
            f'{ep["checkpoints"][1]["answers"][ep["claims"][0]["claim_id"]]} |')
    for ep in episodes:
        report += ['',f'## {ep["case_id"]}','',
            f'[Object/frame annotations](cases/{ep["case_id"]}/annotation.json) · [Evidence graph](cases/{ep["case_id"]}/evidence_graph.json)','',
            '| Claim | Question | Prefix | Reveal | Follow-up |','|---|---|---|---|---|']
        for cl in ep['claims']:
            vals=[cp['answers'][cl['claim_id']] for cp in ep['checkpoints']]
            report.append(f'| {cl["role"]} | {cl["question"]} | {vals[0]} | {vals[1]} | {vals[2]} |')
        report += ['',f'**Prefix review:** {ep["prefix_review"]["reason"]}',
            '',f'**Historical evidence link:** {ep["continuity_review"]["property_transfer_argument"]}',
            '',f'**Preserved uncertainty:** {ep["claims"][3]["uncertainty_reason"]}',
            '',f'**Follow-up:** {ep["followup_reason"]}',
            '',f'**Polarity:** {ep["question_variant"]}. Negative variants do not create new source scenes.',
            '',f'**Continuity inspection:** {ep["continuity_review"]["native_frame_count"]} consecutive native frames screened as 320 px contact-strip images. '
            'The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.']
    outputs['ANNOTATION_REPORT.md']='\n'.join(report)+'\n'
    from integrate_full_tracking import integrate
    integrate(outputs,episodes,summary)
    template=dict(annotations_sha256=hashlib.sha256(outputs['annotations.json'].encode()).hexdigest(),
        cases={ep['case_id']:dict(prefix_review=dict(reviewer_id=None,reviewer_had_seen_reveal=None,
            saved_before_reveal=None,prefix_manifest_sha256=ep['prefix_review']['accessible_frame_manifest_sha256'],answer=None),
            continuity_review=dict(reviewer_id=None,approved=None),checkpoint_answers=None) for ep in episodes})
    outputs['independent_admission.template.json']=dump(template)
    return outputs


def validate(outputs,verify_files=True):
    a=json.loads(outputs['annotations.json']);eps=a['episodes'];reqs=json.loads(outputs['inputs.json'])['requests'];gold=json.loads(outputs['expected.json'])['requests']
    assert len(eps)==13 and len({e['sample_id'] for e in eps})==12
    assert len(reqs)==91 and len({r['request_id'] for r in reqs})==91
    for ep in eps:
        assert len(ep['claims'])==5 and len(ep['protected_claim_ids'])==2
        assert ep['prefix_cutoff']<ep['post_cutoff']<ep['followup_cutoff']
        assert ep['prefix_review']['reviewer_had_seen_reveal'] and not ep['prefix_review']['independent']
        assert not ep['independently_admitted'] and not ep['headline_scoring_allowed']
        reg={o['object_id'] for o in ep['object_registry']}
        for cl in ep['claims']:
            assert set(cl['object_ids'])<=reg
        for obj in ep['object_registry']:
            assert set(obj['similar_objects'])<=reg
            assert all(r['object_id'] in reg for r in obj['relationships'])
        for group in ep['object_ambiguities']:assert set(group['object_ids'])<=reg
        for cp in ep['checkpoints']:
            for cid in ep['protected_claim_ids']:
                assert cp['answers'][cid]==ep['checkpoints'][0]['answers'][cid]
                assert all(float(s.rsplit(':',1)[1])<=CASES[ep['case_id']]['times'][1] for s in cp['support'][cid]['snapshot_ids'])
        for event in ep['events']:
            assert set(event['object_ids'])<=reg
        graph=json.loads(outputs[f'cases/{ep["case_id"]}/evidence_graph.json'])
        ids=[n['id'] for n in graph['nodes']];assert len(ids)==len(set(ids))
        assert all(e['source'] in ids and e['target'] in ids for e in graph['edges'])
    completed=set()
    for req in reqs:
        assert len(req['frames'])>0 and len(req['frames'])%2==0
        assert req['previous_request_id'] is None or req['previous_request_id'] in completed
        assert set(req['questions'])==set(gold[req['request_id']]['expected'])
        assert all(v in ['YES','NO','UNKNOWN'] for v in gold[req['request_id']]['expected'].values())
        assert not {'answers','expected','object_registry','graph','protected_claim_ids'} & set(req)
        assert all(f['actual_pts_seconds']<req['cutoff_seconds'] for f in req['frames'])
        assert all('/annotated_12_v5/media/evaluation/' in f['path'] and f['resolution']==[448,252] for f in req['frames'])
        if verify_files:
            for frame in req['frames']:assert sha(ROOT/frame['path'])==frame['sha256']
        completed.add(req['request_id'])
    # Streaming deltas must partition the episode; padding is not new evidence.
    for ep in eps:
        cid=ep['case_id'];by_kind={r['kind']:r for r in reqs if r['case_id']==cid}
        streams=[by_kind[k] for k in ['stream_prefix','stream_reveal','stream_followup']]
        sets=[{f['native_frame_index'] for f in r['frames']} for r in streams]
        assert all(r['questions']==streams[0]['questions'] for r in by_kind.values() if r['kind']!='perception')
        assert streams[1]['previous_request_id']==streams[0]['request_id']
        assert streams[2]['previous_request_id']==streams[1]['request_id']
        assert by_kind['replay_control']['previous_request_id']==streams[0]['request_id']
        assert all(by_kind[k]['previous_request_id'] is None for k in ['joint_reveal','joint_followup','perception'])
        assert not(sets[0]&sets[1] or sets[0]&sets[2] or sets[1]&sets[2])
        assert set.union(*sets)=={f['native_frame_index'] for f in by_kind['joint_followup']['frames']}
        assert {f['native_frame_index'] for f in by_kind['replay_control']['frames']}<=sets[0]
        assert gold[f'{cid}:replay_control']['expected']==gold[f'{cid}:stream_prefix']['expected']
    if verify_files:
        review=load(HERE/'review_provenance.json');media=load(HERE/'review_media_manifest.json')
        expected_sheets={s['path']:s['sha256'] for c in media['cases'] for s in c['contact_sheets']}
        assert {s['path']:s['sha256'] for s in review['reviewed_contact_sheets']}==expected_sheets
        for path,h in expected_sheets.items():assert sha(ROOT/path)==h
        for case in media['cases']:
            native=case['native_frames'];assert all(b['native_frame_index']==a['native_frame_index']+1 for a,b in zip(native,native[1:]))
            sid=case['sample_id'];pts=load(BASE/f'full_review/batch_v1/{sid}/pts.json')
            source=next(s for s in load(BASE/'guide_review_v4/media_manifest.json')['sources'] if s['sample_id']==sid)
            _,pre,post,_=CASES[case['case_id']]['times']
            assert native[0]['native_frame_index']==source['frames'][pre]['native_frame_index']
            assert native[-1]['native_frame_index']==source['frames'][post]['native_frame_index']
            assert all(f['actual_pts_seconds']==pts[f['native_frame_index']] for f in native)
            for f in native:assert sha(ROOT/f['path'])==f['sha256']
        for sid in {e['sample_id'] for e in eps}:
            source=next(e for e in eps if e['sample_id']==sid)
            assert sha(ROOT/source['source_video'])==source['source_sha256']
            manifest=next(s for s in load(BASE/'guide_review_v4/media_manifest.json')['sources'] if s['sample_id']==sid)
            pts_path=BASE/f'full_review/batch_v1/{sid}/pts.json'
            assert sha(pts_path)==manifest['pts_sha256']
            pts=load(pts_path)
            for frame in load(HERE/'evaluation_media_manifest.json')['frames'].values():
                if not frame['path'].split('/')[-2]==sid:continue
                n=frame['native_frame_index'];assert pts[n]==frame['actual_pts_seconds']<=frame['requested_seconds']
                assert n+1==len(pts) or pts[n+1]>frame['requested_seconds']
                assert sha(ROOT/frame['source_frame']['path'])==frame['source_frame']['sha256']
    from integrate_full_tracking import validate_full
    validate_full(outputs,verify_files)
    from annotation_layers import validate_layers
    validate_layers(outputs,eps)
    return dict(status='passed',semantic_label_tier='screened_single_reviewer',independent_admission=False,
                checks=['source/image/review hashes','every-native-frame continuity coverage','object/event/claim references',
                    'two prefix-supported invariant protected claims','fixed historical question wording',
                    'strict causal frame cutoffs','disjoint incremental deltas','joint/delta information equivalence',
                    'replay uses only old captures','model/evaluator separation','explicit review provenance','1616 full-source captures and image hashes','full graph event/claim connectivity and causal support'])


def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    outputs=build();outputs['validation.json']=dump(validate(outputs))
    for rel,content in outputs.items():
        path=HERE/rel
        if args.check:assert path.read_text()==content,f'Stale generated output: {rel}'
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content)
    print(dump(json.loads(outputs['summary.json'])['counts']))


if __name__=='__main__':main()
