"""Join private full-source observation graphs to fixed episode claim graphs."""
import hashlib
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def integrate(outputs,episodes,summary):
    status=json.loads((HERE/'full_recording_tracking/status.json').read_text())
    assert status['complete'] and status['screened_snapshots']==1616 and status['pending_snapshots']==0
    assert status['annotation_source_sha256']==hashlib.sha256((HERE/'full_video_notes.py').read_bytes()).hexdigest(),'Rebuild full tracks first'
    assert status['builder_sha256']==hashlib.sha256((HERE/'build_full_tracking.py').read_bytes()).hexdigest(),'Rebuild full tracks after builder change'
    for path,digest in status['generated_sha256'].items():
        assert hashlib.sha256((HERE/path).read_bytes()).hexdigest()==digest,('Stale full tracking file',path)
    full={}
    for s in status['sources']:
        sid=s['sample_id'];p=HERE/'full_recording_tracking'/sid
        graph=json.loads((p/'evidence_graph.json').read_text())
        full[sid]=graph
        outputs[f'videos/{sid}/observations.jsonl']=(p/'observations.jsonl').read_text()
        outputs[f'videos/{sid}/object_registry.json']=(p/'object_registry.json').read_text()
        outputs[f'videos/{sid}/events.json']=(p/'events.json').read_text()
    for ep in episodes:
        sid=ep['sample_id'];cid=ep['case_id'];key=f'cases/{cid}/evidence_graph.json'
        old=json.loads(outputs[key]);g=full[sid]
        nodes={n['id']:n for n in g['nodes']}
        for n in old['nodes']:
            if n['type'] not in {'object','observation','physical_event'}:nodes[n['id']]=n
        edges=list(g['edges'])+[e for e in old['edges'] if e['relation']!='observes']
        for cl in ep['claims']:
            edges.extend(dict(source=cl['claim_id'],target=o,relation='predicate_about') for o in cl['object_ids'])
        for cp in ep['checkpoints']:
            for claim,support in cp['support'].items():
                for obs in support['snapshot_ids']:
                    edges.append(dict(source=obs,target=claim,relation='supports_checkpoint_judgment',checkpoint=cp['stage'],answer=cp['answers'][claim]))
        reveal=next(n for n in nodes.values() if n['id']==f'{cid}:reveal')
        evidence=min(g['nodes'],key=lambda n:abs(n.get('data',{}).get('actual_pts_seconds',float('inf'))-reveal['source_seconds']))
        edges.append(dict(source=evidence['id'],target=reveal['id'],relation='supports'))
        for e in g['edges']:
            if e['source']==evidence['id'] and e['relation']=='observes_action_phase':
                edges.append(dict(source=reveal['id'],target=e['target'],relation='exposed_during'))
        unique={json.dumps(e,sort_keys=True):e for e in edges}
        assert all(e['source'] in nodes and e['target'] in nodes for e in unique.values())
        outputs[key]=json.dumps(dict(nodes=list(nodes.values()),edges=list(unique.values()),gold_graph_model_visible=False,
            scope='entire recording with episode-specific fixed historical claims',
            review_status='single_reviewer_screened',causal_policy='Private retrospective annotation; graph is never supplied to model. Checkpoint support retains its own timestamp and answer.'),indent=2)+'\n'
    for sid,g in full.items():
        cases=[json.loads(outputs[f'cases/{ep["case_id"]}/evidence_graph.json']) for ep in episodes if ep['sample_id']==sid]
        nodes={n['id']:n for c in cases for n in c['nodes']};edges={json.dumps(e,sort_keys=True):e for c in cases for e in c['edges']}
        outputs[f'videos/{sid}/evidence_graph.json']=json.dumps(dict(nodes=list(nodes.values()),edges=list(edges.values()),gold_graph_model_visible=False),indent=2)+'\n'
    summary['counts']['episode_annotated_snapshots']=summary['counts']['annotated_snapshots']
    summary['counts']['episode_tracked_object_ids']=summary['counts']['tracked_object_ids']
    summary['counts']['annotated_snapshots']=1616
    summary['counts']['tracked_object_ids']=sum(s['object_ids'] for s in status['sources'])
    summary['counts']['full_recording_action_phases']=sum(s['events'] for s in status['sources'])
    summary['scope']='12 entire recordings tracked at 1 Hz; 13 fixed evaluation episodes'
    from annotation_layers import add_layers
    add_layers(outputs,episodes,summary)
    from layer_probes import build_probes
    build_probes(outputs,episodes)
    for name in ['full_video_notes.py','build_full_tracking.py','integrate_full_tracking.py','annotation_layers.py','visual_review.py','recovery_analysis.py','layer_probes.py','annotation_layer_baseline.json']:
        summary['provenance'][name]=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    summary['provenance']['full_tracking_status']=hashlib.sha256((HERE/'full_recording_tracking/status.json').read_bytes()).hexdigest()
    outputs['summary.json']=json.dumps(summary,ensure_ascii=False,indent=2)+'\n'
    outputs['annotations.json']=json.dumps(dict(summary=summary,episodes=episodes),ensure_ascii=False,indent=2)+'\n'

def validate_full(outputs,verify_files=True):
    root=HERE.parents[2]
    manifest=json.loads((HERE.parent/'guide_review_v4/media_manifest.json').read_text())
    sources={s['sample_id']:s for s in manifest['sources']}
    eps=json.loads(outputs['annotations.json'])['episodes']
    if verify_files:
        status=json.loads((HERE/'full_recording_tracking/status.json').read_text())
        for sheet in status['reviewed_source_contact_sheets']:
            assert hashlib.sha256((root/sheet['path']).read_bytes()).hexdigest()==sheet['sha256']
    for sid in {e['sample_id'] for e in eps}:
        rows=[json.loads(x) for x in outputs[f'videos/{sid}/observations.jsonl'].splitlines()]
        assert [r['frame'] for r in rows]==sources[sid]['frames'],(sid,'full source frame coverage')
        reg=json.loads(outputs[f'videos/{sid}/object_registry.json'])['objects'];ids={o['object_id'] for o in reg}
        for r in rows:
            observed=set(r['observed_object_ids']);hidden=set(r['not_observed_object_ids'])
            assert observed and not observed&hidden and observed|hidden==ids
            assert all(s['object_id'] in observed for s in r['directly_observed_states'])
            if verify_files:assert hashlib.sha256((root/r['frame']['path']).read_bytes()).hexdigest()==r['frame']['sha256']
        for key in [f'videos/{sid}/evidence_graph.json']+[f'cases/{e["case_id"]}/evidence_graph.json' for e in eps if e['sample_id']==sid]:
            g=json.loads(outputs[key]);nodes={n['id']:n for n in g['nodes']}
            assert len(nodes)==len(g['nodes']) and g['gold_graph_model_visible'] is False
            assert len([n for n in nodes.values() if n['type']=='observation'])==len(rows)
            assert all(e['source'] in nodes and e['target'] in nodes for e in g['edges'])
            connected={e[k] for e in g['edges'] for k in ('source','target')}
            assert all(n['id'] in connected for n in nodes.values() if n['type'] in {'event','claim'})
            for edge in g['edges']:
                if edge['relation']=='supports_checkpoint_judgment':
                    ep=next(e for e in eps if any(c['claim_id']==edge['target'] for c in e['claims']))
                    cp=next(c for c in ep['checkpoints'] if c['stage']==edge['checkpoint'])
                    n=nodes[edge['source']];pts=n['data']['actual_pts_seconds']
                    assert pts<cp['query_time'],('future checkpoint support',edge)
