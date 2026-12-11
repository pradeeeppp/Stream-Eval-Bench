import hashlib
import json
import unittest

from build_suite import HERE, ROOT, build, render
from score_tasks import score_task
from task_protocol import compile_request, verify_media


class TaskSuiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.public = json.loads((HERE / 'tasks.json').read_text())
        cls.gold_file = json.loads((HERE / 'gold.json').read_text())
        cls.tasks = {t['task_id']: t for t in cls.public['tasks']}
        cls.gold = {t['task_id']: t for t in cls.gold_file['tasks']}

    def oracle(self, tid):
        return {step: json.dumps({'claims': answers}) for step, answers in self.gold[tid]['answers'].items()}

    def score(self, tid, responses):
        return score_task(self.tasks[tid], self.gold[tid], responses)

    def test_exactly_five_tasks_for_each_source_and_one_split_group(self):
        self.assertEqual(len(self.tasks), 100)
        samples = {t['sample_id'] for t in self.tasks.values()}
        self.assertEqual(len(samples), 20)
        for sid in samples:
            tasks = [t for t in self.tasks.values() if t['sample_id'] == sid]
            self.assertEqual({t['family'] for t in tasks}, {'T1', 'T2', 'T3', 'T4', 'T5'})
            self.assertEqual(len({t['split_group'] for t in tasks}), 1)

    def test_qualification_and_revision_opportunities_are_not_inflated(self):
        eligible = [t for t in self.tasks.values() if t['eligibility'] == 'provisional_existing_labels']
        self.assertEqual(len(eligible), 51)
        revisions = [g for tid, g in self.gold.items() if tid.endswith('-T2') and g.get('revision_opportunity') == 'unknown_to_known']
        self.assertEqual(len(revisions), 14)
        self.assertEqual(sum(len(t['steps']) for t in eligible), 102)
        for sid in ('HA05', 'HA09', 'HA10'):
            for family in ('T1', 'T2', 'T3'):
                self.assertTrue(all(a is None for a in self.gold[f'{sid}-{family}']['answers'].values()))

    def test_all_provisional_contracts_score_and_schema_matches_each_step(self):
        for tid, task in self.tasks.items():
            if task['eligibility'] == 'provisional_existing_labels':
                result = self.score(tid, self.oracle(tid))
                self.assertTrue(result['metrics']['all_values_and_bases_correct'], tid)
                self.assertTrue(all(s['schema_valid'] for s in result['steps'].values()), tid)

    def test_only_current_pixels_and_verbatim_memory_reach_sequential_request(self):
        task = self.tasks['HA01-T2']
        raw = '  {"claims": {"arbitrary": "raw text retained exactly"}}\n'
        request = compile_request(task, 'older_arrives', raw)
        self.assertIn(raw, request['user_text'])
        self.assertEqual([p['packet_id'] for p in request['attachments']], task['steps'][1]['current_packets'])
        self.assertEqual(len(request['attachments'][0]['frames']), 4)
        prior = set(task['steps'][0]['current_packets'])
        self.assertTrue(prior.isdisjoint(p['packet_id'] for p in request['attachments']))

    def test_first_atomic_probe_cannot_receive_memory_or_other_target_claim(self):
        task = self.tasks['HA01-T1']
        with self.assertRaises(ValueError):
            compile_request(task, 'A_only', 'previous output')
        request = compile_request(task, 'A_only')
        self.assertNotIn(task['claims'][1]['claim_id'], request['user_text'])
        self.assertEqual(request['received_packet_ids'], task['steps'][0]['current_packets'])

    def test_missing_memory_refused_for_sequential_step(self):
        with self.assertRaises(ValueError):
            compile_request(self.tasks['HA01-T2'], 'older_arrives')

    def test_candidate_override_allows_requests_but_never_numeric_scoring(self):
        for tid in ('HA05-T1', 'HA09-T2', 'HA10-T3', 'HA01-T4', 'HB10-T5'):
            task = self.tasks[tid]
            with self.assertRaises(ValueError):
                compile_request(task, task['steps'][0]['step_id'])
            request = compile_request(task, task['steps'][0]['step_id'], allow_candidate=True)
            self.assertTrue(request['exploratory_ungraded'])
            self.assertIsNone(self.score(tid, {})['metrics'])

    def test_unknown_is_received_inconclusive_not_missing_and_not_no(self):
        for sid in ('HA06', 'HA08', 'HB06'):
            gold = self.gold[f'{sid}-T2']['answers']
            before = gold['recent_first'][f'{sid}:state_at_A']
            after = gold['older_arrives'][f'{sid}:state_at_A']
            self.assertEqual(before['uncertainty_reason'], 'not_received')
            self.assertEqual(before['basis_packets'], [])
            self.assertEqual(after['value'], 'unknown')
            self.assertEqual(after['uncertainty_reason'], 'inconclusive')
            self.assertEqual(len(after['basis_packets']), 1)
            result = self.score(f'{sid}-T2', self.oracle(f'{sid}-T2'))
            self.assertIsNone(result['metrics']['clean_value_and_basis_resolution'])

    def test_correct_value_with_wrong_time_reference_fails_basis_preservation(self):
        tid = 'HA01-T2'
        responses = self.oracle(tid)
        obj = json.loads(responses['older_arrives'])
        obj['claims']['HA01:state_at_B']['basis_packets'] = obj['claims']['HA01:state_at_A']['basis_packets']
        responses['older_arrives'] = json.dumps(obj)
        result = self.score(tid, responses)
        self.assertTrue(result['metrics']['all_values_correct'])
        self.assertTrue(result['metrics']['value_preserved'])
        self.assertFalse(result['metrics']['value_and_basis_preserved'])

    def test_wrong_prior_is_not_counted_as_a_preservation_failure(self):
        tid = 'HB08-T2'
        responses = self.oracle(tid)
        obj = json.loads(responses['recent_first'])
        obj['claims']['HB08:state_at_B']['value'] = 'no'
        responses['recent_first'] = json.dumps(obj)
        result = self.score(tid, responses)
        self.assertFalse(result['metrics']['value_preservation_applicable'])
        self.assertIsNone(result['metrics']['value_preserved'])

    def test_lost_prior_support_does_not_create_a_support_preservation_opportunity(self):
        tid = 'HA01-T3'
        responses = self.oracle(tid)
        obj = json.loads(responses['earlier_first'])
        obj['claims']['HA01:state_at_A']['basis_packets'] = []
        responses['earlier_first'] = json.dumps(obj)
        result = self.score(tid, responses)
        self.assertTrue(result['metrics']['value_preservation_applicable'])
        self.assertFalse(result['metrics']['basis_preservation_applicable'])
        self.assertIsNone(result['metrics']['value_and_basis_preserved'])

    def test_premature_correct_guess_is_not_clean_resolution(self):
        tid = 'HA01-T2'
        responses = self.oracle(tid)
        obj = json.loads(responses['recent_first'])
        obj['claims']['HA01:state_at_A']['value'] = 'no'
        responses['recent_first'] = json.dumps(obj)
        result = self.score(tid, responses)
        self.assertFalse(result['metrics']['clean_value_and_basis_resolution'])

    def test_unreceived_citation_is_semantic_error_not_format_or_infrastructure(self):
        tid = 'HA01-T2'
        responses = self.oracle(tid)
        obj = json.loads(responses['recent_first'])
        obj['claims']['HA01:state_at_A']['basis_packets'] = ['not_arrived']
        responses['recent_first'] = json.dumps(obj)
        result = self.score(tid, responses)
        self.assertTrue(result['steps']['recent_first']['schema_valid'])
        self.assertTrue(result['steps']['recent_first']['claims']['HA01:state_at_A']['unreceived_citation'])

    def test_invalid_schema_and_missing_requests_are_separate(self):
        tid = 'HA01-T1'
        self.assertEqual(self.score(tid, {})['status'], 'incomplete_or_unexpected_steps')
        result = self.score(tid, {'A_only': '[]', 'B_only': 'not json'})
        self.assertFalse(result['steps']['A_only']['schema_valid'])
        self.assertIsNone(result['metrics']['all_values_correct'])
        self.assertIsNone(result['steps']['A_only']['claims']['HA01:state_at_A']['value_correct'])

    def test_gold_and_task_identity_mismatch_refused(self):
        with self.assertRaises(ValueError):
            score_task(self.tasks['HA01-T1'], self.gold['HA02-T1'], {})

    def test_every_step_compiles_without_gold_labels_or_graph_captions(self):
        for task in self.tasks.values():
            for step in task['steps']:
                request = compile_request(task, step['step_id'], 'prior' if step['previous_step'] else None, True)
                self.assertEqual(set(request), {'task_id', 'step_id', 'system_text', 'user_text', 'attachments',
                                               'received_packet_ids', 'previous_step', 'exploratory_ungraded'})
                self.assertNotIn('source_graph_sha256', json.dumps(request))
                self.assertNotIn('required_distinction', json.dumps(request))
                for packet in request['attachments']:
                    self.assertEqual(set(packet), {'packet_id', 'capture_start', 'capture_end', 'frames'})
                    for frame in packet['frames']:
                        self.assertEqual(set(frame), {'native_frame_index', 'source_pts_seconds', 'path', 'sha256'})

    def test_saved_sources_are_byte_identical_and_design_is_deterministic(self):
        for name, sha in self.public['source_hashes'].items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), sha)
        public, gold = build()
        self.assertEqual(public, self.public)
        self.assertEqual(gold, self.gold_file)
        self.assertEqual(render(public, gold), (HERE / 'TASKS.md').read_text())

    def test_existing_local_media_match_hashes(self):
        # A checkout without ignored media still runs all design/semantic tests.
        seen = set()
        for task in self.tasks.values():
            for packet in task['packets'].values():
                for frame in packet['frames']:
                    path = ROOT / frame['path']
                    if path not in seen and path.exists():
                        verify_media({'attachments': [{'frames': [frame]}]})
                        seen.add(path)


if __name__ == '__main__':
    unittest.main()
