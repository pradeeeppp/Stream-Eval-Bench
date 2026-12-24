"""Build full-recording tracks without changing pilot inputs.

Coverage is mechanical, not independent semantic approval. Pending sources are
explicit; this staging build must not advertise all-recording completion.
"""
import json
from pathlib import Path
from hashlib import sha256
from full_video_notes import full_tracks,full_events,full_ambiguities,EXTENSIONS,VISUAL_STATES,DESCRIPTION_HISTORY
from case_notes import CASES

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
CONTAINED={'stack1','stack2','stack','box_items','mount_in_insert','yellow_accessory','white_flap','mount_left','mount_right','drawer_papers','case_leaflets','case_inner_items'}

def write(path,value,jsonl=False):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in value) if jsonl else json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def build():
    sources=json.loads((HERE.parent/'guide_review_v4/media_manifest.json').read_text())['sources']
    wanted={c['sid'] for c in CASES.values()};status=[]
    for src in sources:
        sid=src['sample_id']
        if sid not in wanted:continue
        if sid not in EXTENSIONS:
            status.append(dict(sample_id=sid,status='pending_full_recording_track_review',snapshots=len(src['frames'])))
            continue
        frames=src['frames'];tracks=full_tracks(sid);keys={t['key'] for t in tracks};events=full_events(sid)
        assert len(keys)==len(tracks)
        for e in events:assert set(e['objects'])<=keys,(sid,e)
        registry=[];rows=[];nodes=[];edges=[]
        oid=lambda k:f'{sid}:{k}'
        visible=lambda t,n:any(a<=n<=b for a,b in t['observed_ranges'])
        for t in tracks:
            samples=[f['requested_seconds'] for f in frames if visible(t,f['requested_seconds'])]
            assert samples,(sid,t['key'])
            rel=[]
            if t['parent']:
                assert t['parent'] in keys
                rel=[dict(relation='contained_in' if t['key'] in CONTAINED else 'part_of',object_id=oid(t['parent']),temporal_policy='registry association; current containment/attachment is not inferred through handling')]
            identity=next((x['identity_status'] for x in EXTENSIONS[sid] if x['key']==t['key']),t['identity_status'])
            obj=dict(object_id=oid(t['key']),description=t['description'],identity_status=identity,
                granularity='unresolved_group' if t['group'] else 'object_or_component',observed_snapshot_seconds=samples,
                first_observed_pts=frames[min(samples)]['actual_pts_seconds'],last_observed_pts=frames[max(samples)]['actual_pts_seconds'],
                relationships=rel,description_history=[x for x in DESCRIPTION_HISTORY.get(sid,[]) if x['object']==t['key']])
            registry.append(obj);nodes.append(dict(id=obj['object_id'],type='object',data=obj))
        for e in events:
            nodes.append(dict(id=f'{sid}:event:{e["key"]}',type='event',data=e))
            for k in e['objects']:edges.append(dict(source=f'{sid}:event:{e["key"]}',target=oid(k),relation='involves'))
        for f in frames:
            n=f['requested_seconds'];observed={t['key'] for t in tracks if visible(t,n)}
            active=[e for e in events if e['start']<=n<=e['end']]
            states=[dict(object_id=oid(k),predicate=p,value=v) for k,a,b,p,v in VISUAL_STATES.get(sid,[]) if a<=n<=b and k in observed]
            row=dict(observation_id=f'{sid}:frame:{n}',frame=f,observed_object_ids=sorted(map(oid,observed)),
                not_observed_object_ids=sorted(oid(k) for k in keys-observed),
                actions=[dict(event_id=f'{sid}:event:{e["key"]}',description=e['description']) for e in active],
                directly_observed_states=states,new_information=[x for x in DESCRIPTION_HISTORY.get(sid,[]) if x['second']==n],
                uncertainty='Unobserved IDs may be occluded, outside view or unidentifiable; physical absence and hidden states are not inferred.',
                review_status='single_reviewer_screened_full_recording_intervals')
            rows.append(row);nodes.append(dict(id=row['observation_id'],type='observation',data=dict(requested_seconds=n,actual_pts_seconds=f['actual_pts_seconds'])))
            for k in observed:edges.append(dict(source=row['observation_id'],target=oid(k),relation='observes'))
            for e in active:edges.append(dict(source=row['observation_id'],target=f'{sid}:event:{e["key"]}',relation='observes_action_phase'))
        assert len(rows)==len(frames)
        assert all(r['observed_object_ids'] for r in rows),(sid,'empty snapshot: requires review')
        ids={n['id'] for n in nodes};assert all(e['source'] in ids and e['target'] in ids for e in edges)
        for r in rows:assert all(s['object_id'] in r['observed_object_ids'] for s in r['directly_observed_states'])
        out=HERE/'full_recording_tracking'/sid
        write(out/'observations.jsonl',rows,True);write(out/'object_registry.json',dict(objects=registry,ambiguities=full_ambiguities(sid)))
        write(out/'events.json',events);write(out/'evidence_graph.json',dict(nodes=nodes,edges=edges))
        status.append(dict(sample_id=sid,status='screened_full_recording_tracks',snapshots=len(rows),object_ids=len(registry),events=len(events)))
    report=dict(requested_scope='12 entire recordings, 1616 snapshots',complete=all(x['status']=='screened_full_recording_tracks' for x in status),
        sources=status,screened_snapshots=sum(x['snapshots'] for x in status if x['status']=='screened_full_recording_tracks'),
        pending_snapshots=sum(x['snapshots'] for x in status if x['status']!='screened_full_recording_tracks'),
        independent_review=False,evaluation_inputs_unchanged=True,
        annotation_source_sha256=sha256((HERE/'full_video_notes.py').read_bytes()).hexdigest())
    report['generated_sha256']={str(p.relative_to(HERE)):sha256(p.read_bytes()).hexdigest() for sid in sorted(wanted) if sid in EXTENSIONS for p in sorted((HERE/'full_recording_tracking'/sid).glob('*.json*'))}
    report['builder_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
    report['reviewed_source_contact_sheets']=[s for src in sources if src['sample_id'] in wanted for s in src['sheets']]
    write(HERE/'full_recording_tracking/status.json',report)
    print(json.dumps(report,indent=2))

if __name__=='__main__':build()
