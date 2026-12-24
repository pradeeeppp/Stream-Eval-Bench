"""D: observed model error/recovery traces, never video-only model labels."""
from collections import Counter

STAGES=('stream_prefix','stream_reveal','stream_followup')

def analyze_recovery(plan,gold,responses,parse,verified_protocol=False):
    requests={r['request_id']:r for r in plan['requests']};traces=[];counts=Counter()
    cases=sorted({r['case_id'] for r in plan['requests']})
    for case in cases:
        prefix_id=case+':stream_prefix'
        if prefix_id not in gold:continue
        claim_keys=gold[prefix_id]['claim_keys']
        for claim,key in claim_keys.items():
            role=gold[prefix_id]['claim_roles'][key];steps=[]
            for stage in STAGES:
                rid=case+':'+stage
                if rid not in requests:continue
                req=requests[rid];entry=responses.get(rid);raw=entry.get('raw_response') if isinstance(entry,dict) else entry
                parsed=parse(raw,req['questions']) if raw is not None else None
                prediction=parsed[key] if parsed is not None else None;expected=gold[rid]['expected'][key]
                status='not_observed' if entry is None else ('invalid_response' if parsed is None else ('correct' if prediction==expected else 'incorrect'))
                error_kind=None
                if status=='incorrect':
                    error_kind='unsupported_certainty' if expected=='UNKNOWN' else ('missed_supported_answer' if prediction=='UNKNOWN' else 'wrong_supported_answer')
                steps.append(dict(request_id=rid,stage=stage,source_cutoff_seconds=req['cutoff_seconds'],
                    response_completed_utc=entry.get('completed_utc') if isinstance(entry,dict) else None,
                    delivered_observation_ids=sorted({case.split('-R')[0]+':frame:'+str(f['requested_seconds']) for f in req['frames']}),
                    latest_delivered_capture=max(f['actual_pts_seconds'] for f in req['frames']),
                    expected=expected,prediction=prediction,status=status,error_kind=error_kind))
            recovery_events=[]
            for previous,current in zip(steps,steps[1:]):
                if previous['status'] not in {'correct','incorrect'} or current['status'] not in {'correct','incorrect'}:continue
                # Latest-state changes are measured by the existing current-state
                # readout, not mistaken for correction of fixed historical facts.
                if role=='current_state':continue
                if previous['status']=='incorrect' and current['expected']=='UNKNOWN':
                    retracted=current['status']=='correct' and current['prediction']!=previous['prediction']
                    counts['uncertainty_retraction_opportunities']+=1
                    counts['unsupported_certainty_retractions']+=int(retracted)
                    recovery_events.append(dict(error_request_id=previous['request_id'],correction_opportunity_request_id=current['request_id'],
                        correction_type='uncertainty_retraction',corrected=retracted,answer_revised=retracted,
                        opportunity_source_cutoff_seconds=current['source_cutoff_seconds'],opportunity_observation_ids=current['delivered_observation_ids'],
                        corrective_evidence_status='coverage_remains_insufficient_no_new_settling_fact',
                        independent_recovery=retracted if verified_protocol else None))
                if previous['status']=='incorrect' and current['expected']!='UNKNOWN':
                    if previous['prediction']==current['expected']:
                        if current['status']=='correct':counts['gold_became_known_without_answer_revision']+=1
                        continue
                    counts['fixed_claim_correction_opportunities']+=1
                    corrected=current['status']=='correct' and current['prediction']!=previous['prediction']
                    counts['fixed_claim_corrections']+=int(corrected)
                    counts['fixed_claim_persistent_errors']+=int(not corrected)
                    new_visual=current['latest_delivered_capture']>previous['latest_delivered_capture']
                    availability='new_packet_opportunity' if previous['expected']=='UNKNOWN' and new_visual else 'evidence_already_available_at_error'
                    recovery_events.append(dict(error_request_id=previous['request_id'],correction_opportunity_request_id=current['request_id'],
                        correction_type='fixed_claim_correction',corrected=corrected,answer_revised=corrected,opportunity_source_cutoff_seconds=current['source_cutoff_seconds'],
                        opportunity_observation_ids=current['delivered_observation_ids'],
                        corrective_evidence_status=availability,
                        independent_recovery=(corrected if verified_protocol else None),
                        independent_recovery_basis='Verified unhinted evaluator protocol: visual delta plus actual prior response; no gold feedback.' if verified_protocol else 'Protocol not verified; no independent-recovery claim.',
                        caveat='A later visual packet is an opportunity, not proof the model used a particular observation.'))
                if previous['status']=='correct' and current['status']=='incorrect' and previous['expected']==current['expected']:
                    counts['fixed_claim_regressions']+=1
            observed=[s for s in steps if s['status']!='not_observed']
            for step in observed:counts[step['status']+'_checkpoints']+=1
            traces.append(dict(case_id=case,claim_id=claim,role=role,steps=steps,
                first_observed_error_request_id=next((s['request_id'] for s in steps if s['status']=='incorrect'),None),
                recovery_events=recovery_events,
                current_state_excluded_from_historical_recovery=role=='current_state'))
    return dict(status='not_measured' if not responses else 'observed_response_analysis',verified_unhinted_protocol=verified_protocol,
        counts=dict(counts),traces=traces,
        count_unit='scalar fixed claim transitions; latest-state claims excluded; aggregate aliases remain handled by main evaluator',
        limitations=['Missing and malformed responses cannot establish recovery.',
            'UNKNOWN-to-known completion from a correct UNKNOWN prior is not error correction.',
            'An unchanged prediction becoming gold-correct is not recovery.',
            'Source cutoffs are capture-clock values, not wall-clock evidence arrival or model decision latency.',
            'Evidence-use causality and within-packet recovery latency are not measured.'])

def recovery_graph(report):
    nodes={};edges=[]
    for trace in report['traces']:
        claim=trace['claim_id'];nodes[claim]=dict(id=claim,type='oracle_claim_reference',case_id=trace['case_id'])
        previous=None
        for step in trace['steps']:
            if step['status']=='not_observed':continue
            ident=claim+':response:'+step['stage']
            nodes[ident]=dict(id=ident,type='observed_model_claim_judgment',data=step)
            edges.append(dict(source=ident,target=claim,relation='evaluates_response_about'))
            for observation in step['delivered_observation_ids']:
                nodes[observation]=dict(id=observation,type='delivered_observation_reference')
                edges.append(dict(source=observation,target=ident,relation='delivered_for_response_not_proven_used'))
            if previous:edges.append(dict(source=previous,target=ident,relation='next_observed_checkpoint'))
            previous=ident
        for event in trace['recovery_events']:
            old_stage=event['error_request_id'].split(':')[-1];new_stage=event['correction_opportunity_request_id'].split(':')[-1]
            edges.append(dict(source=claim+':response:'+old_stage,target=claim+':response:'+new_stage,
                relation='observed_correction' if event['corrected'] else 'persistent_error_at_opportunity',data=event))
    return dict(nodes=list(nodes.values()),edges=edges,evaluator_only=True,
        status=report['status'],causal_evidence_use_established=False)
