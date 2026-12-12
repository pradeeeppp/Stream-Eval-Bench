"""Evaluator-only A–E layers grounded in existing screened annotations.

No functional outcome, counterfactual evidence, or model recovery is invented.
Missing direct states remain unknown; unassessed evidence is not irrelevant.
"""
from collections import Counter
import json
from case_notes import CASES
from track_notes import SUFFICIENT

# Narrow observable goals, not assumptions about the actor's intent or device
# function. Each witness is the already screened sufficient reveal snapshot.
EXPOSURE_GOALS={
 'HA02-R1':('drawer1_open','drawer1','Expose first-drawer contents.'),
 'HA03-R1':('panel_turn','tabletop','Expose opposite marked tabletop face.'),
 'HA04-R1':('main_open','door','Expose main cabinet interior.'),
 'HA06-R1':('battery_extract','battery','Expose extracted white battery.'),
 'HA07-R1':('battery_extract','battery','Expose blue-ended battery.'),
 'HB01-R1':('door_open','door','Expose belt route inside machine bay.'),
 'HB02-R1':('main_open','door','Expose main cabinet interior.'),
 'HB03-R1':('battery_extract','battery','Show battery separate from camera.'),
 'HB04-R1':('battery_extract','battery','Show blue-ended battery separate from camera.'),
 'HB05-R1':('panel_remove','panel','Expose blue motherboard inside chassis.'),
 'HB06-R1':('panel_open','panel','Expose blue motherboard inside chassis.'),
 'HB09-R1':('paper_open','paper_drawer','Expose existing paper inside upper drawer.'),
 'HB09-R2':('toner_open','toner_cover','Expose four installed cartridge positions.'),
}

# Explicitly defined observable endpoint goals, supported only by recorded
# direct visual states in the named event. No keyword-based success inference.
STATE_GOALS={
 'HA02':{'drawer1_open':('drawer1','interior_exposed','YES'),'drawer1_close':('drawer1','interior_exposed','NO'),
   'drawer2_open':('drawer2','interior_exposed','YES'),'close_second_drawer':('drawer2','interior_exposed','NO')},
 'HA04':{'main_open':('door','open','YES'),'main_close_first':('door','open','NO'),
   'main_open_second':('door','open','YES'),'main_close_second':('door','open','NO'),'chest_lid_open':('chest_lid','open','YES')},
 'HB01':{'door_open':('door','open','YES'),'close_first':('door','open','NO'),
   'reopen_second':('door','open','YES'),'close_second':('door','open','NO')},
 'HB02':{'main_open':('door','open','YES'),'main_close':('door','open','NO'),
   'open_second':('door','open','YES'),'close_second':('door','open','NO')},
 'HB05':{'panel_replace':('chassis','interior_exposed','NO')},
 'HB06':{'panel_return':('chassis','interior_exposed','NO')},
 'HB09':{'toner_open':('toner_cover','open','YES'),'toner_close':('toner_cover','open','NO')},
}

def encode(v):return json.dumps(v,ensure_ascii=False,indent=2)+'\n'
from visual_review import review_phase, add_pairs


def assess_evidence(support):
    if support['kind'] in {'reviewed_coverage_no_settling_observation','latest_sample_does_not_settle_state'}:
        return 'insufficient', support['reason']
    if support['kind'] == 'later_observation_plus_continuity':
        return 'sufficient', support['continuity']
    assert support['kind'] in {'direct_fixed_time_observation', 'direct_latest_sample'}
    return 'sufficient', 'Direct view at the specified reference time.'


def add_layers(outputs,episodes,summary):
    all_assessments=[];all_transitions=[];all_outcomes=[];all_relations=[]
    by_sid={}
    for ep in episodes:by_sid.setdefault(ep['sample_id'],[]).append(ep)
    for sid,eps in by_sid.items():
        rows=[json.loads(x) for x in outputs[f'videos/{sid}/observations.jsonl'].splitlines()]
        events=json.loads(outputs[f'videos/{sid}/events.json']);by_n={r['frame']['requested_seconds']:r for r in rows}
        observations={r['observation_id']:r for r in rows}
        transitions=[];outcomes=[]
        for event in events:
            eid=f'{sid}:event:{event["key"]}';before=by_n.get(event['start']-1);after=by_n.get(event['end']+1)
            objects=[f'{sid}:{k}' for k in event['objects']]
            def boundary(row):
                states=[s for s in row['directly_observed_states'] if s['object_id'] in objects] if row else []
                return dict(observation_id=row['observation_id'] if row else None,states=states,
                    status='direct_state_annotations_available' if states else 'unobservable_from_existing_state_annotations',
                    policy='Immediate adjacent sampled capture only; no state is carried across occlusion.')
            transition=dict(id=eid+':transition',event_id=eid,object_ids=objects,before=boundary(before),after=boundary(after),
                event_sample_bounds=[event['start'],event['end']],review_status='derived_from_screened_direct_state_annotations',
                limitation='Sampled before/after states do not prove the action caused a change; missing annotations do not prove video invisibility.')
            add_pairs(sid,event,transition,observations)
            b={(s['object_id'],s['predicate']):s['value'] for s in transition['before']['states']+transition['before'].get('reviewed_states',[])}
            a={(s['object_id'],s['predicate']):s['value'] for s in transition['after']['states']+transition['after'].get('reviewed_states',[])}
            transition['observed_changes']=[dict(object_id=k[0],predicate=k[1],before=b[k],after=a[k]) for k in sorted(b.keys()&a.keys()) if b[k]!=a[k]]
            transitions.append(transition)
            matches=[ep for ep in eps if EXPOSURE_GOALS[ep['case_id']][0]==event['key']]
            # Functional success and failed/partial completion cannot be inferred
            # from hand motion or an event's descriptive name.
            outcome=dict(id=eid+':outcome',event_id=eid,outcome=None,
                observable_goal=None,evidence_snapshot_ids=[],later_reversal_event_ids=[],
                assessment_scope='Existing annotations do not verify a terminal goal; additional outcome-specific visual review required.',
                review_status='outcome_not_adjudicated',reversed=False)
            if matches:
                ep=matches[0];cid=ep['case_id'];witness=f'{sid}:frame:{SUFFICIENT[cid]}'
                assert event['start']<=SUFFICIENT[cid]<=event['end']
                outcome.update(outcome='succeeded',observable_goal=EXPOSURE_GOALS[cid][2],evidence_snapshot_ids=[witness],
                    assessment_scope='Only the stated visual-exposure goal is verified, not installation, electrical or mechanical function.',
                    review_status='derived_from_existing_screened_reveal',case_id=cid)
            goal=STATE_GOALS.get(sid,{}).get(event['key'])
            if goal:
                obj,predicate,desired=goal
                witnesses=[r for r in rows if event['start']<=r['frame']['requested_seconds']<=event['end']
                    and any(s['object_id']==f'{sid}:{obj}' and s['predicate']==predicate and s['value']==desired for s in r['directly_observed_states'])]
                if witnesses:
                    outcome.update(outcome='succeeded',observable_goal=dict(object_id=f'{sid}:{obj}',predicate=predicate,value=desired),
                        evidence_snapshot_ids=[witnesses[-1]['observation_id']],review_status='derived_from_screened_direct_state_witness',
                        assessment_scope='Only this observable state goal is established; functional success is not inferred.')
            review_phase(sid,event,transition,outcome)
            outcomes.append(outcome)
        # Reversal is a separate later-event relation. The earlier action may
        # still have succeeded. Require the same object/predicate and a directly
        # witnessed opposite goal, not merely a later action name.
        event_order={sid+':event:'+e['key']:e['start'] for e in events}
        for outcome in outcomes:
            goal=outcome['observable_goal']
            if outcome['outcome']!='succeeded' or not isinstance(goal,dict):continue
            later=[o for o in outcomes if o['outcome']=='succeeded' and isinstance(o['observable_goal'],dict)
                and event_order[o['event_id']]>event_order[outcome['event_id']]
                and o['observable_goal']['object_id']==goal['object_id'] and o['observable_goal']['predicate']==goal['predicate']
                and o['observable_goal']['value']!=goal['value']]
            if later:
                next_outcome=min(later,key=lambda o:event_order[o['event_id']])
                outcome['later_reversal_event_ids']=[next_outcome['event_id']];outcome['reversed']=True
        assessments=[];relations=[];dependencies=[]
        for ep in eps:
            cid=ep['case_id']
            for cp in ep['checkpoints']:
                for claim in ep['claims']:
                    clid=claim['claim_id'];support=cp['support'][clid];answer=cp['answers'][clid]
                    aid=f'{clid}:{cp["stage"]}:sufficiency'
                    status,reason=assess_evidence(support)
                    assessed=dict(id=aid,claim_id=clid,checkpoint=cp['stage'],query_time=cp['query_time'],
                        sufficiency=status,justification=reason,answer_proposal=answer,
                        evidence_snapshot_ids=support['snapshot_ids'],basis=support,
                        ambiguous_alternatives=[],conflicting_evidence_sets=[],
                        classification_policy='Known answers use existing screened support; UNKNOWN is conservatively insufficient unless separately adjudicated ambiguous/contradictory.',
                        review_status='derived_screened_not_independent')
                    assessments.append(assessed)
                    settled=answer!='UNKNOWN'
                    for obs in support['snapshot_ids']:
                        relations.append(dict(source=obs,target=clid,relation=('supports' if answer=='YES' else 'contradicts') if settled else 'reviewed_coverage',
                            assessment_id=aid,checkpoint=cp['stage'],polarity='literal_question_proposition_not_prior_model_response',
                            rationale=reason))
                    deps=[dict(type='observation_set',ids=support['snapshot_ids'],operator='joint_reviewed_set')]
                    if support['kind']=='later_observation_plus_continuity':
                        anchor=cp['support'][cid+':C3']['snapshot_ids'][0]
                        bridge=[by_n[n]['observation_id'] for n in range(int(anchor.split(':')[-1]),SUFFICIENT[cid])]
                        deps.append(dict(type='observation_set',ids=bridge,operator='review_for_continuity'))
                        deps += [dict(type='continuity_review',id=f'{cid}:continuity_dependency',argument=ep['continuity_review']['property_transfer_argument']),
                            dict(type='historical_reference',id=ep['target_event_id'])]
                    dependencies.append(dict(id=aid+':dependency',assessment_id=aid,claim_id=clid,operator='all_of',requirements=deps))
                context=cp['support'][cid+':C2']['snapshot_ids'][0]
                relations.append(dict(source=context,target=cid+':C1',relation='irrelevant',
                    checkpoint=cp['stage'],assessment_id=cid+':C1:'+cp['stage']+':sufficiency',
                    assessment_scope='Only the context fact '+ep['claims'][1]['question'],
                    context_claim_id=cid+':C2',
                    rationale='The context fact alone cannot resolve the hidden property. '+ep['checkpoints'][0]['support'][cid+':C1']['reason']))
            ep['annotation_layers']=dict(sufficiency_assessments=[a for a in assessments if a['claim_id'].startswith(cid+':')],
                dependency_assessments=[d for d in dependencies if d['claim_id'].startswith(cid+':')],
                physical_transitions_path=f'videos/{sid}/state_transitions.json',action_outcomes_path=f'videos/{sid}/action_outcomes.json',
                model_error_recovery=dict(status='requires_actual_responses',protocol='claim-level causal streaming traces; no model errors inferred from video labels'))
            outputs[f'cases/{cid}/annotation.json']=encode(ep)
        outputs[f'videos/{sid}/state_transitions.json']=encode(dict(transitions=transitions))
        outputs[f'videos/{sid}/action_outcomes.json']=encode(dict(outcomes=outcomes))
        outputs[f'videos/{sid}/evidence_assessments.json']=encode(dict(assessments=assessments,dependencies=dependencies,relations=relations,
            default_unlinked_relation='unassessed',contradiction_scope='same literal proposition at same historical reference; a changed current state is not contradictory evidence'))
        for key in [f'videos/{sid}/evidence_graph.json']+[f'cases/{ep["case_id"]}/evidence_graph.json' for ep in eps]:
            graph=json.loads(outputs[key]);nodes={n['id']:n for n in graph['nodes']};edges=graph['edges']
            # Per-case graphs contain only their own epistemic claims.
            active_ids=set(nodes)
            for row in rows:
                nodes[row['observation_id']]['directly_observed_states']=row['directly_observed_states']
            for kind,items in [('physical_state_transition',transitions),('action_outcome',outcomes),('evidence_sufficiency',assessments)]:
                for item in items:
                    if 'claim_id' in item and item['claim_id'] not in active_ids:continue
                    nodes[item['id']]=dict(id=item['id'],type=kind,data=item)
                    edges.append(dict(source=item['id'],target=item.get('event_id',item.get('claim_id')),relation='assesses'))
                    for obs in item.get('evidence_snapshot_ids',[]):edges.append(dict(source=obs,target=item['id'],relation='grounds_assessment'))
                    for event_id in item.get('later_reversal_event_ids',[]):edges.append(dict(source=event_id,target=item['event_id'],relation='later_reverses_state_goal'))
                    for boundary_name in ['before','after']:
                        if item.get(boundary_name,{}).get('observation_id'):
                            edges.append(dict(source=item[boundary_name]['observation_id'],target=item['id'],relation='observed_'+boundary_name))
            for d in dependencies:
                if d['claim_id'] not in active_ids:continue
                nodes[d['id']]=dict(id=d['id'],type='evidence_dependency',data=d)
                edges.append(dict(source=d['id'],target=d['assessment_id'],relation='required_for'))
                for req in d['requirements']:
                    if req['type']=='observation_set':
                        edges.extend(dict(source=obs,target=d['id'],relation='required_for') for obs in req['ids'])
                    if req['type']=='historical_reference':edges.append(dict(source=req['id'],target=d['id'],relation='required_for'))
                    if req['type']=='continuity_review':
                        nodes[req['id']]=dict(id=req['id'],type='continuity_requirement',data=req)
                        edges.append(dict(source=req['id'],target=d['id'],relation='required_for'))
            for ep0 in eps:
                for claim0 in ep0['claims']:
                    if claim0['claim_id'] not in active_ids:continue
                    monitor=claim0['claim_id']+':recovery_monitor'
                    nodes[monitor]=dict(id=monitor,type='model_recovery_monitor',status='requires_actual_responses',not_a_model_failure_label=True)
                    edges.append(dict(source=monitor,target=claim0['claim_id'],relation='monitors_model_response_revision'))
            edges += [r for r in relations if r['target'] in active_ids]
            graph.update(nodes=list(nodes.values()),edges=edges,annotation_layer_version='A-E-v1')
            outputs[key]=encode(graph)
        all_assessments+=assessments;all_transitions+=transitions;all_outcomes+=outcomes;all_relations+=relations
    report=dict(schema_version='A-E-v1',videos=len(by_sid),claim_checkpoint_assessments=len(all_assessments),
        sufficiency_counts=dict(Counter(a['sufficiency'] for a in all_assessments)),physical_action_assessments=len(all_transitions),
        boundary_pair_coverage=sum(all(t[k]['states'] or t[k].get('reviewed_states') for k in ('before','after')) for t in all_transitions),
        observed_attribute_changes=sum(len(t['observed_changes']) for t in all_transitions),
        outcome_counts=dict(Counter(o['outcome'] or 'unreviewed' for o in all_outcomes)),relevance_counts=dict(Counter(r['relation'] for r in all_relations)),
        model_recovery_status='instrumented_not_measured_no_new_inference',independent_admission=False,
        sampled_boundary_reviews=len(all_transitions)*2,
        boundary_views=dict(Counter(t[k]['view'] for t in all_transitions for k in ['before','after'])),
        remaining_gaps=['Sampled milestones do not establish functional success or full action completion.',
            'Sparse direct state labels do not fully cover every action boundary.',
            'No independently adjudicated ambiguous/contradictory evidence examples; empty categories are not fabricated.',
            'Evidence relations outside explicitly assessed sets remain unassessed.',
            'Actual model errors and recovery require verified run logs.'])
    summary['annotation_layers']=report
    outputs['annotation_layer_audit.json']=encode(report)
    lines=['# Annotation-layer audit for 12 recordings','',
        'Single-reviewer annotations combine screened claim evidence and sampled phase review. All 1,616 source samples and 13 fixed evaluation episodes remain unchanged.','',
        '| Layer | Already present | Added | Remaining gap |','|---|---|---|---|',
        '| A: sufficiency | YES/NO/UNKNOWN checkpoint answers and support lists | 195 explicit checkpoint/claim assessments: 142 sufficient, 53 conservatively insufficient | Ambiguous and contradictory categories require independently reviewed alternatives/conflicting evidence; none fabricated |',
        f'| B: physical states | Sparse directly observed state labels | Before/after records for all 179 phases, linked to boundary observations | {report["boundary_pair_coverage"]} phases have structured pairs including 19 original pairs. Other notes describe context or visibility only |',
        '| C: relevance/dependency | Observation-to-claim support and preservation edges | Explicit proposition-polarity relations, scoped exclusions and all-of continuity/reference dependencies | Unlinked observations remain unassessed; no blanket irrelevant label |',
        '| D: errors/recovery | Aggregate correctness/preservation counts | Claim-level error traces, verified unhinted-correction checks and evaluator trace graphs | Actual model responses required; no new inference performed |',
        '| E: outcomes | Action-phase descriptions | Sampled goals, unresolved outcomes and non-action phases | No functional success inferred |','',
        '## Per-recording coverage','',
        '| Recording | Phases | Complete boundary pairs | Supported goals | Unresolved | No goal |','|---|---:|---:|---:|---:|---:|']
    for sid in sorted(by_sid):
        ts=json.loads(outputs[f'videos/{sid}/state_transitions.json'])['transitions']
        os=json.loads(outputs[f'videos/{sid}/action_outcomes.json'])['outcomes']
        pairs=sum(all(t[k]['states'] or t[k].get('reviewed_states') for k in ('before','after')) for t in ts)
        known,unknown,na=[sum(o['outcome']==label for o in os) for label in ('succeeded','unobservable','not_applicable')]
        lines.append(f'| {sid} | {len(ts)} | {pairs} | {known} | {unknown} | {na} |')
    lines += ['', '## Definitions and interpretation','',
        'Sufficiency applies to one literal claim at one checkpoint. UNKNOWN alone cannot distinguish ambiguity from insufficient coverage. A NO answer contradicts the literal proposition; this is different from contradictory evidence about that proposition. A later physical state is not evidence that the protected past was different.', '',
        'Coverage edges mark reviewed frames without asserting individual relevance. Each exclusion is scoped to the separate context fact. Historical dependencies include the sampled interval from the earlier anchor to the reveal.','',
        'Boundary states use only immediately adjacent sampled captures. Missing recorded state values are annotation gaps, not proof that the video itself is unobservable. Only changed values of the same object/predicate are recorded as observed attribute changes; causation is not inferred from adjacency.', '',
        'Unobservable applies only to the supplied captures. A visible milestone may occur mid-phase or at the adjacent endpoint. Null reversal means unchecked. Reopening a previously closed door can reverse its state goal while leaving the earlier closure successful. Compound phases are not decomposed into invented atomic outcomes.', '',
        'Recovery requires an observed wrong answer, a later correction opportunity and an actual answer revision. Correct UNKNOWN-to-known completion, changing current states, unchanged predictions becoming gold-correct, missing responses and malformed responses are not counted as historical error correction. Independence is asserted only after the scorer verifies the unhinted prompt/prior-response chain. A correction after evidence does not establish that the model used the correct evidence.', '',
        '## Evaluation use','',
        'The original 91 requests and expected answers are unchanged. Baseline scoring now emits error_recovery.json and model_trace_graph.json and stratifies answers by evidence sufficiency. Optional atomic A/B/C/E probes and their private labels are in annotation_layer_inputs.json and annotation_layer_expected.json. Layer D uses actual baseline response trajectories. The optional probes have a JSON scorer but no model execution adapter; their source-resolution inputs are explicitly separate from the 448x252 baseline. E contains successes and unresolved goals and is not a balanced success/failure benchmark.', '',
        'Use layer_probes.py --predictions PATH --output PATH to score an external prediction file with inputs_sha256 and a predictions map from task ID to string. Do not show annotation_layer_expected.json or oracle graphs to the model. Independent benchmark admission remains pending.']
    outputs['ANNOTATION_LAYER_AUDIT.md']='\n'.join(lines)+'\n'
    return report

def validate_layers(outputs,episodes):
    for ep in episodes:
        sid=ep['sample_id'];rows=[json.loads(x) for x in outputs[f'videos/{sid}/observations.jsonl'].splitlines()]
        by_id={r['observation_id']:r for r in rows};events={sid+':event:'+e['key']:e for e in json.loads(outputs[f'videos/{sid}/events.json'])}
        assessments=ep['annotation_layers']['sufficiency_assessments']
        assert len(assessments)==15
        for a in assessments:
            assert a['sufficiency'] in {'sufficient','insufficient','ambiguous','contradictory'}
            assert all(by_id[o]['frame']['actual_pts_seconds']<a['query_time'] for o in a['evidence_snapshot_ids'])
            if a['sufficiency']=='sufficient':assert a['answer_proposal'] in {'YES','NO'} and a['evidence_snapshot_ids']
            if a['sufficiency']=='ambiguous':assert a['answer_proposal']=='UNKNOWN' and len(a['ambiguous_alternatives'])>=2
            if a['sufficiency']=='contradictory':
                assert a['answer_proposal']=='UNKNOWN' and len(a['conflicting_evidence_sets'])>=2
                assert {s['answer'] for s in a['conflicting_evidence_sets']}=={'YES','NO'}
                for subset in a['conflicting_evidence_sets']:
                    assert subset['claim_id']==a['claim_id'] and subset['observation_ids']
                    assert set(subset['observation_ids'])<=set(a['evidence_snapshot_ids'])
        transitions=json.loads(outputs[f'videos/{sid}/state_transitions.json'])['transitions']
        assert len(transitions)==len(events)
        for t in transitions:
            e=events[t['event_id']]
            for name in ['before','after']:
                b=t[name]
                for state in b.get('reviewed_states',[]):
                    assert b['observation_id'] and state['object_id'] in t['object_ids']
                    assert state['object_id'] in by_id[b['observation_id']]['observed_object_ids']
                    assert state['value'] in {'YES','NO'}
                if b['observation_id'] is None:assert not b['states'];continue
                r=by_id[b['observation_id']];n=r['frame']['requested_seconds']
                assert n<e['start'] if name=='before' else n>e['end']
                assert all(s in r['directly_observed_states'] and s['object_id'] in r['observed_object_ids'] and s['object_id'] in t['object_ids'] for s in b['states'])
        outcomes=json.loads(outputs[f'videos/{sid}/action_outcomes.json'])['outcomes']
        for o in outcomes:
            assert o['outcome'] in {'not_applicable','succeeded','failed','partially_completed','unobservable'}
            assert o['evidence_snapshot_ids'] and all(i in by_id for i in o['evidence_snapshot_ids'])
            assert bool(o['observable_goal']) == (o['outcome']!='not_applicable')
            e=events[o['event_id']]
            assert all(e['start']-1<=by_id[i]['frame']['requested_seconds']<=e['end']+1 for i in o['evidence_snapshot_ids'])
            if o['outcome']=='succeeded':
                assert o['observable_goal'] and o['evidence_snapshot_ids']
                e=events[o['event_id']]
                assert all(e['start']<=by_id[i]['frame']['requested_seconds']<=e['end']+1 for i in o['evidence_snapshot_ids'])
                goal=o['observable_goal']
                if isinstance(goal,dict):
                    assert any(any(state['object_id']==goal['object_id'] and state['predicate']==goal['predicate'] and state['value']==goal['value'] for state in by_id[i]['directly_observed_states']) for i in o['evidence_snapshot_ids'])
            for later in o['later_reversal_event_ids']:assert events[later]['start']>events[o['event_id']]['end']
        g=json.loads(outputs[f'cases/{ep["case_id"]}/evidence_graph.json']);ids={n['id'] for n in g['nodes']}
        assert all(e['source'] in ids and e['target'] in ids for e in g['edges'])
        for r in g['edges']:
            if r['relation'] in {'irrelevant','supports','contradicts','relevant_but_insufficient'} and 'assessment_id' in r:assert r['assessment_id'] in ids
