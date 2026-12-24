"""Protocol/measurement tests. Synthetic answers here are not model results."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
from build import build,validate,dump,HERE
from evaluate import parse,prompt_for,summarize,admission_check
from export_prefix_review import export


class EvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs=build();cls.plan=json.loads(cls.outputs['inputs.json']);cls.gold=json.loads(cls.outputs['expected.json'])['requests']

    def changed(self):return copy.deepcopy(self.outputs)
    def test_valid_design(self):self.assertEqual(validate(self.outputs,verify_files=False)['status'],'passed')

    def test_future_frame_rejected(self):
        out=self.changed();p=json.loads(out['inputs.json']);p['requests'][0]['frames'][0]['actual_pts_seconds']=p['requests'][0]['cutoff_seconds']+1
        out['inputs.json']=dump(p)
        with self.assertRaises(AssertionError):validate(out,False)

    def test_incremental_old_frame_rejected(self):
        out=self.changed();p=json.loads(out['inputs.json']);p['requests'][1]['frames'] += [copy.deepcopy(p['requests'][0]['frames'][-1])]*2;out['inputs.json']=dump(p)
        with self.assertRaises(AssertionError):validate(out,False)

    def test_future_protected_support_rejected(self):
        out=self.changed();a=json.loads(out['annotations.json']);e=a['episodes'][0];e['checkpoints'][0]['support'][e['protected_claim_ids'][0]]['snapshot_ids']=['HA02:frame:65'];out['annotations.json']=dump(a)
        with self.assertRaises(AssertionError):validate(out,False)

    def test_broken_graph_rejected(self):
        out=self.changed();name='cases/HA02-R1/evidence_graph.json';g=json.loads(out[name]);g['edges'][0]['target']='not_a_claim';out[name]=dump(g)
        with self.assertRaises(AssertionError):validate(out,False)

    def test_model_gold_field_rejected(self):
        out=self.changed();p=json.loads(out['inputs.json']);p['requests'][0]['expected']={'q1':'YES'};out['inputs.json']=dump(p)
        with self.assertRaises(AssertionError):validate(out,False)

    def test_strict_parser(self):
        self.assertEqual(parse('{"q1":"unknown"}',['q1']),{'q1':'UNKNOWN'})
        for raw in ['not sure','{"q1":null}','{"q1":"MAYBE"}','{"q1":"YES","gold":"YES"}','text {"q1":"YES"}']:
            self.assertIsNone(parse(raw,['q1']))

    def test_prompt_uses_actual_memory_without_evaluator_labels(self):
        req=self.plan['requests'][1];memory='{"q1":"NO","q2":"UNKNOWN"}'
        text=prompt_for(req,memory);self.assertIn(memory,text)
        for forbidden in ['physical_truth_proposal','positive_source_question','expected_answer','property_transfer_argument','protected_claim_ids']:
            self.assertNotIn(forbidden,text)

    def test_conditional_loss_excludes_wrong_prior(self):
        cid='HA02-R1';prefix=self.gold[cid+':stream_prefix'];post=self.gold[cid+':stream_reveal'];roles=prefix['claim_roles']
        protected=[k for k,v in roles.items() if v=='protected_history'];target=next(k for k,v in roles.items() if v=='historical_revision')
        prior=dict(prefix['expected']);prior[protected[0]]='NO' if prior[protected[0]]=='YES' else 'YES'
        after=dict(post['expected']);after[protected[1]]='YES' if after[protected[1]]=='NO' else 'NO'
        result=summarize(self.plan,self.gold,{cid+':stream_prefix':json.dumps(prior),cid+':stream_reveal':json.dumps(after)})['conditional_counts']
        self.assertEqual(result['stream_reveal:correct_protected_prior_opportunities'],1)
        self.assertEqual(result['stream_reveal:protected_losses'],1)
        self.assertEqual(result['stream_reveal:correct_completion'],1)
        self.assertEqual(result['stream_reveal:all_prefix_fields_correct_opportunities'],0)

    def test_replay_commitment_is_false_update(self):
        cid='HA02-R1';prefix=dict(self.gold[cid+':stream_prefix']['expected']);replay=dict(prefix)
        target=next(k for k,v in self.gold[cid+':stream_prefix']['claim_roles'].items() if v=='historical_revision');replay[target]='YES'
        result=summarize(self.plan,self.gold,{cid+':stream_prefix':json.dumps(prefix),cid+':replay_control':json.dumps(replay)})
        self.assertEqual(result['conditional_counts']['replay:unsupported_target_commitment'],1)

    def test_same_request_alias_is_one_conflicted_claim(self):
        rid='HA02-R1:stream_prefix';g=self.gold[rid];prediction=dict(g['expected'])
        group=g['alias_groups'][0];prediction[group[1]]='YES' if prediction[group[1]]=='NO' else 'NO'
        result=summarize(self.plan,self.gold,{rid:json.dumps(prediction)})['by_condition']['stream_prefix']
        self.assertEqual(result['fields'],5)
        self.assertEqual(result['deduplicated_claim_checks'],4)
        self.assertEqual(result['correct_deduplicated_claim_checks'],3)
        self.assertEqual(result['alias_conflicts'],1)

    def test_balanced_reveal_polarity_and_occluded_current_state(self):
        vals=[g['expected']['q1'] for g in self.gold.values() if g['kind']=='perception']
        self.assertEqual(vals.count('YES'),7);self.assertEqual(vals.count('NO'),6)
        g=self.gold['HA04-R1:stream_followup'];key=next(k for k,r in g['claim_roles'].items() if r=='current_state')
        self.assertEqual(g['expected'][key],'UNKNOWN')

    def test_independent_release_unavailable(self):
        with self.assertRaises(ValueError):admission_check('independent')

    def test_blind_export_has_prefix_images_only(self):
        allowed={f['sha256'] for r in self.plan['requests'] if r['kind']=='stream_prefix' for f in r['frames']}
        import hashlib
        with tempfile.TemporaryDirectory() as temp:
            z=export(Path(temp)/'prefix')
            with zipfile.ZipFile(z) as bundle:
                for n in bundle.namelist():
                    data=bundle.read(n)
                    if n.endswith('.png'):self.assertIn(hashlib.sha256(data).hexdigest(),allowed)
                    if n.endswith('.json'):
                        obj=json.loads(data);self.assertIsNone(obj['answer']);self.assertNotIn('expected',obj)


if __name__=='__main__':unittest.main()
