"""Guard against silently advertising incomplete full-recording coverage."""
import json
import unittest
from build_full_tracking import HERE

class FullTrackingTests(unittest.TestCase):
    def test_complete_flag_requires_all_sources(self):
        s=json.loads((HERE/'full_recording_tracking/status.json').read_text())
        self.assertEqual(len(s['sources']),12)
        self.assertEqual(s['screened_snapshots']+s['pending_snapshots'],1616)
        self.assertEqual(s['complete'],s['pending_snapshots']==0)

    def test_full_frame_identity_and_visible_state_support(self):
        status=json.loads((HERE/'full_recording_tracking/status.json').read_text())
        for s in status['sources']:
            if s['status']!='screened_full_recording_tracks':continue
            p=HERE/'full_recording_tracking'/s['sample_id']
            rows=[json.loads(x) for x in (p/'observations.jsonl').read_text().splitlines()]
            self.assertEqual([r['frame']['requested_seconds'] for r in rows],list(range(s['snapshots'])))
            for r in rows:
                self.assertTrue(r['observed_object_ids'])
                self.assertFalse(set(r['observed_object_ids']) & set(r['not_observed_object_ids']))
                self.assertTrue(all(x['object_id'] in r['observed_object_ids'] for x in r['directly_observed_states']))
            graph=json.loads((p/'evidence_graph.json').read_text())
            connected={x[k] for x in graph['edges'] for k in ('source','target')}
            self.assertTrue(all(n['id'] in connected for n in graph['nodes'] if n['type']=='event'))

class IntegratedGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from build import build
        cls.outputs=build()

    def test_all_recordings_are_in_every_case_graph(self):
        from integrate_full_tracking import validate_full
        validate_full(self.outputs,False)
        a=json.loads(self.outputs['annotations.json'])
        self.assertEqual(a['summary']['counts']['annotated_snapshots'],1616)
        for ep in a['episodes']:
            g=json.loads(self.outputs[f'cases/{ep["case_id"]}/evidence_graph.json'])
            edges=g['edges']
            for c in ep['claims']:
                self.assertTrue(any(e['source']==c['claim_id'] and e['relation']=='predicate_about' for e in edges))

    def test_future_support_is_rejected(self):
        from integrate_full_tracking import validate_full
        changed=dict(self.outputs)
        key='cases/HA02-R1/evidence_graph.json';g=json.loads(changed[key])
        edge=next(e for e in g['edges'] if e['relation']=='supports_checkpoint_judgment' and e['checkpoint']=='prefix')
        edge['source']='HA02:frame:76'
        changed[key]=json.dumps(g)
        with self.assertRaises(AssertionError):validate_full(changed,False)

    def test_missing_full_source_frame_is_rejected(self):
        from integrate_full_tracking import validate_full
        changed=dict(self.outputs);key='videos/HB09/observations.jsonl'
        changed[key]='\n'.join(changed[key].splitlines()[:-1])+'\n'
        with self.assertRaises(AssertionError):validate_full(changed,False)

if __name__=='__main__':unittest.main()
