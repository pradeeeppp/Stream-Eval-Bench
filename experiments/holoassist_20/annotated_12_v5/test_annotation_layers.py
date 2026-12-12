import copy
import json
import unittest
from collections import Counter
from build import build,HERE
from annotation_layers import validate_layers
from evaluate import summarize,parse
from layer_probes import score_probes

class AnnotationLayerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out=build();cls.episodes=json.loads(cls.out['annotations.json'])['episodes']
        cls.plan=json.loads(cls.out['inputs.json']);cls.gold=json.loads(cls.out['expected.json'])['requests']

    def test_coverage_and_explicit_gaps(self):
        audit=json.loads(self.out['annotation_layer_audit.json'])
        self.assertEqual(audit['claim_checkpoint_assessments'],195)
        self.assertEqual(audit['physical_action_assessments'],179)
        self.assertEqual(sum(audit['outcome_counts'].values()),179)
        self.assertNotIn('unreviewed',audit['outcome_counts'])
        self.assertEqual(sum(audit['boundary_views'].values()),358)
        self.assertEqual(audit['relevance_counts']['irrelevant'],39)
        validate_layers(self.out,self.episodes)

    def test_unlinked_is_not_irrelevant(self):
        a=json.loads(self.out['videos/HA02/evidence_assessments.json'])
        self.assertEqual(a['default_unlinked_relation'],'unassessed')
        self.assertTrue(all(r.get('assessment_scope') for r in a['relations'] if r['relation']=='irrelevant'))

    def test_unsupported_conflicting_evidence_label_rejected(self):
        episodes=copy.deepcopy(self.episodes)
        a=episodes[0]['annotation_layers']['sufficiency_assessments'][0]
        a['sufficiency']='contradictory'
        with self.assertRaises(AssertionError):validate_layers(self.out,episodes)

    def test_unknown_is_not_ambiguous_without_alternatives(self):
        episodes=copy.deepcopy(self.episodes)
        a=episodes[0]['annotation_layers']['sufficiency_assessments'][0]
        a['sufficiency']='ambiguous'
        with self.assertRaises(AssertionError):validate_layers(self.out,episodes)

    def test_baseline_inputs_and_answers_unchanged(self):
        import hashlib
        reference=json.loads((HERE/'EVALUATION_READINESS.json').read_text())['model_inputs_and_labels']
        for name in ['inputs.json','expected.json']:
            self.assertEqual(hashlib.sha256(self.out[name].encode()).hexdigest(),reference[name]['sha256'])

    def test_optional_layer_probes_have_no_embedded_gold(self):
        inputs=json.loads(self.out['annotation_layer_inputs.json']);expected=json.loads(self.out['annotation_layer_expected.json'])
        self.assertEqual({t['layer'] for t in inputs['tasks']},{'A','B','C','E'})
        self.assertEqual(len(inputs['tasks']),len({t['task_id'] for t in inputs['tasks']}))
        for task in inputs['tasks']:
            self.assertNotIn('answer',task);self.assertNotIn('expected',task)
            self.assertNotIn('graph',task)
        self.assertEqual(score_probes(inputs,expected,{})['status'],'scored_partial')
        with self.assertRaises(ValueError):score_probes(inputs,expected,{'unknown-id':'YES'})

    def responses(self,case='HA02-R1'):
        return {r['request_id']:json.dumps(self.gold[r['request_id']]['expected']) for r in self.plan['requests'] if r['case_id']==case}

    def test_correct_unknown_to_known_is_completion_not_recovery(self):
        r=summarize(self.plan,self.gold,self.responses())['error_recovery']
        self.assertEqual(r['counts'].get('fixed_claim_corrections',0),0)

    def test_wrong_answer_corrected_by_reveal(self):
        responses=self.responses();rid='HA02-R1:stream_prefix'
        raw=json.loads(responses[rid]);target=self.gold[rid]['claim_keys']['HA02-R1:C1']
        raw[target]='YES';responses[rid]=json.dumps(raw)
        r=summarize(self.plan,self.gold,responses)['error_recovery']
        self.assertEqual(r['counts']['fixed_claim_corrections'],1)
        event=next(t for t in r['traces'] if t['claim_id']=='HA02-R1:C1')['recovery_events'][0]
        self.assertIsNone(event['independent_recovery'])
        verified=summarize(self.plan,self.gold,responses,verified_protocol=True)['error_recovery']
        event=next(t for t in verified['traces'] if t['claim_id']=='HA02-R1:C1')['recovery_events'][0]
        self.assertTrue(event['independent_recovery'])

    def test_unchanged_prediction_becoming_gold_correct_is_not_recovery(self):
        responses=self.responses();rid='HA02-R1:stream_prefix'
        raw=json.loads(responses[rid]);key=self.gold[rid]['claim_keys']['HA02-R1:C1'];raw[key]='NO';responses[rid]=json.dumps(raw)
        r=summarize(self.plan,self.gold,responses)['error_recovery']
        self.assertEqual(r['counts'].get('fixed_claim_corrections',0),0)
        self.assertEqual(r['counts']['gold_became_known_without_answer_revision'],1)

    def test_missing_malformed_and_current_state_not_false_recovery(self):
        responses=self.responses();responses['HA02-R1:stream_prefix']='bad JSON'
        r=summarize(self.plan,self.gold,responses)['error_recovery']
        self.assertEqual(r['counts'].get('fixed_claim_corrections',0),0)
        self.assertEqual(r['counts']['invalid_response_checkpoints'],5)
        self.assertEqual(summarize(self.plan,self.gold,{})['error_recovery']['status'],'not_measured')

    def test_unsupported_certainty_retraction_is_separate(self):
        responses=self.responses();rid='HA02-R1:stream_prefix'
        raw=json.loads(responses[rid]);key=self.gold[rid]['claim_keys']['HA02-R1:C4'];raw[key]='YES';responses[rid]=json.dumps(raw)
        r=summarize(self.plan,self.gold,responses)['error_recovery']
        self.assertEqual(r['counts']['unsupported_certainty_retractions'],1)
        self.assertEqual(r['counts'].get('fixed_claim_corrections',0),0)

    def test_score_pipeline_writes_evaluator_trace_graph(self):
        import contextlib,hashlib,io,tempfile
        from argparse import Namespace
        from pathlib import Path
        from evaluate import score,prompt_for
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'responses').mkdir()
            signature={name+'_sha256':hashlib.sha256((HERE/(name+'.json')).read_bytes()).hexdigest() for name in ['inputs','expected','annotations']}
            (root/'execution.json').write_text(json.dumps(dict(signature=signature)))
            raw={}
            for req in self.plan['requests']:
                if req['case_id']!='HA02-R1':continue
                rid=req['request_id'];prior=raw.get(req['previous_request_id']);prompt=prompt_for(req,prior)
                response=json.dumps(self.gold[rid]['expected']);raw[rid]=response
                record=dict(request_id=rid,prompt=prompt,prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(),
                    raw_response=response,raw_response_sha256=hashlib.sha256(response.encode()).hexdigest(),
                    previous_response_sha256=hashlib.sha256(prior.encode()).hexdigest() if prior is not None else None)
                (root/'responses'/(rid.replace(':','__')+'.json')).write_text(json.dumps(record))
            with contextlib.redirect_stdout(io.StringIO()):score(self.plan,Namespace(run_dir=root))
            graph=json.loads((root/'model_trace_graph.json').read_text())
            ids={n['id'] for n in graph['nodes']}
            self.assertTrue(all(e['source'] in ids and e['target'] in ids for e in graph['edges']))
            report=json.loads((root/'scores.json').read_text())
            self.assertTrue(report['error_recovery']['verified_unhinted_protocol'])
            self.assertIn('answer_behavior_by_evidence_sufficiency',report)
            self.assertEqual(report['error_recovery']['counts'].get('fixed_claim_corrections',0),0)

    def test_reversal_does_not_erase_success(self):
        outcomes=json.loads(self.out['videos/HB01/action_outcomes.json'])['outcomes']
        o=next(o for o in outcomes if o['event_id']=='HB01:event:close_first')
        self.assertEqual(o['outcome'],'succeeded');self.assertTrue(o['reversed'])
        self.assertIn('HB01:event:reopen_second',o['later_reversal_event_ids'])

if __name__=='__main__':unittest.main()
