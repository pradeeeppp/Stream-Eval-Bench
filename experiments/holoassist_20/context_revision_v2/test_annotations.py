from collections import Counter
import hashlib
import json
import re
import unittest

from build_annotations import HERE, ROOT, REFERENCE, make_tasks, markdown, review_reference


class ContextAnnotationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((HERE / 'annotations.json').read_text())
        cls.tasks = cls.doc['tasks']
        cls.media = json.loads((HERE / 'review_manifest.json').read_text())
        cls.screening = json.loads((HERE / 'screening.json').read_text())
        cls.reference = json.loads((HERE / 'reference_review.json').read_text())

    def test_all_twenty_sources_have_four_or_five_distinct_tasks(self):
        counts = Counter(t['sample_id'] for t in self.tasks)
        self.assertEqual(len(counts), 20)
        self.assertEqual(set(counts.values()), {4, 5})
        self.assertEqual(len(self.tasks), 93)
        self.assertEqual(len({t['task_id'] for t in self.tasks}), 93)

    def test_core_count_excludes_controls_and_every_candidate_is_unreleased(self):
        core = [t for t in self.tasks if t['role'] == 'natural_retrospective_candidate']
        self.assertEqual(len(core), 14)
        self.assertEqual(len({t['sample_id'] for t in core}), 13)
        self.assertFalse(any(t['released_for_headline_scoring'] for t in self.tasks))
        self.assertEqual(self.doc['core_candidates_released_for_headline_scoring'], 0)

    def test_rejected_reveals_are_not_filled_with_fabricated_positive_gold(self):
        excluded = {'HA01', 'HA03', 'HA05', 'HA10', 'HB06', 'HB07', 'HB08'}
        self.assertEqual({a['sample_id'] for a in self.doc['assessments'] if a['decision'] == 'no_core_pair_established'}, excluded)
        self.assertFalse(any(t['sample_id'] in excluded and t['role'] == 'natural_retrospective_candidate' for t in self.tasks))

    def test_reveal_knowledge_changes_without_a_new_historical_target(self):
        for t in self.tasks:
            if t['role'] == 'natural_retrospective_candidate':
                self.assertEqual(t['historical_target_seconds'], t['earlier_observation_seconds'])
                self.assertEqual(t['target_time_policy'], 'fixed_historical_time')
                self.assertLess(t['historical_target_seconds'], t['later_observation_seconds'])
                self.assertEqual(t['proposed_prefix_answer'], 'unknown')
                self.assertTrue(t['stability_requirement'])
                self.assertIn('same_object_continuity', t['qualification_gates'])
                self.assertIn('blind_prefix_answerability', t['qualification_gates'])
                self.assertFalse(t['inference_verified'])

    def test_current_state_change_is_not_mislabeled_as_past_revision(self):
        for t in self.tasks:
            if t['role'] == 'state_update_control':
                self.assertEqual(t['target_time_policy'], 'current_time_changes')
                self.assertIsNone(t['historical_target_seconds'])
            elif t['role'] == 'historical_preservation_control':
                self.assertEqual(t['proposed_prefix_answer'], t['proposed_post_evidence_answer'])
                self.assertEqual(t['target_time_policy'], 'fixed_historical_time')

    def test_unknown_knowledge_is_not_asserted_as_unknown_physical_truth(self):
        for t in self.tasks:
            self.assertIsNone(t['factual_truth_independently_adjudicated'])
            if t['role'] == 'uncertainty_preservation_control':
                self.assertEqual(t['proposed_prefix_answer'], 'unknown')
                self.assertEqual(t['proposed_post_evidence_answer'], 'unknown')

    def test_later_comparison_descriptions_are_not_prefix_trials(self):
        for t in self.tasks:
            if t['role'] == 'association_or_backprojection_control':
                self.assertIsNone(t['proposed_prefix_answer'])
                self.assertEqual(t['schedule'], 'post_evidence_comparison_only')
                self.assertIsNone(t['input_windows_seconds'])

    def test_protected_future_observation_does_not_create_a_retention_opportunity(self):
        for t in self.tasks:
            if t['role'] == 'natural_retrospective_candidate':
                for claim in t['protected_claims']:
                    if 'claim' in claim and claim['available_in_proposed_prefix']:
                        time = float(re.search(r' at ([0-9.]+) s', claim['claim'])[1])
                        self.assertLessEqual(time, t['historical_target_seconds'])

    def test_reference_classification_and_timestamp_conflict_are_retained(self):
        self.assertEqual(self.reference['counts'], {
            'state_update_control': 9, 'natural_retrospective_candidate': 2,
            'uncertainty_preservation_control': 2, 'unsupported_spatial_inference': 1})
        self.assertEqual(sum(r['numeric_timestamp_unit_conflict'] for r in self.reference['rows']), 10)
        self.assertTrue(any(i['range'] == 'A2' for i in self.reference['issues']))
        self.assertTrue(all(not r['video_evidence_independently_reviewed'] for r in self.reference['rows']))

    def test_exact_candidate_frames_match_the_review_manifest(self):
        lookup = {s['source_id']: {(f['native_frame_index'], f['source_pts_seconds'], f['sha256']) for f in s['frames']}
                  for s in self.media['sources']}
        for t in self.tasks:
            if t['role'] == 'natural_retrospective_candidate':
                self.assertEqual(len(t['evidence_references']), 2)
                for f in t['evidence_references']:
                    self.assertIn((f['native_frame_index'], f['source_pts_seconds'], f['sha256']), lookup[t['sample_id']])

    def test_media_counts_and_all_present_local_bytes(self):
        self.assertEqual(sum(len(s['frames']) for s in self.media['sources']), 526)
        for source in self.media['sources']:
            for record in source['frames'] + [source['overview'], source['screen']]:
                path = ROOT / record['path']
                if path.exists():
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), record['sha256'])

    def test_build_is_deterministic_and_original_reference_is_unchanged(self):
        tasks, assessments = make_tasks(self.screening, {s['source_id']: s for s in self.media['sources']})
        self.assertEqual(tasks, self.tasks)
        self.assertEqual(assessments, self.doc['assessments'])
        self.assertEqual(markdown(tasks, assessments, self.reference), (HERE / 'TASKS.md').read_text())
        if REFERENCE.exists():
            self.assertEqual(review_reference(REFERENCE), self.reference)


if __name__ == '__main__':
    unittest.main()
