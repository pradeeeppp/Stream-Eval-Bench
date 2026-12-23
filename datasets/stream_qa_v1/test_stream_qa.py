"""Checks for Stream-QA v1: build freshness, causality, and scorer behaviour.

Run from repo root:
  python3 -m unittest discover -s datasets/stream_qa_v1 -p 'test_*.py'
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402


DATA = json.loads((ROOT / "dataset.json").read_text())
ITEMS = {full: i for _, _, i, full in build.iter_items(DATA)}
ASK = {full: i.get("ask_s") for full, i in ITEMS.items()}
VIEW = build.model_view(DATA)


def run_score(preds, judgments=None):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "p.json"
        p.write_text(json.dumps(preds))
        out = Path(d) / "o.json"
        cmd = [sys.executable, str(ROOT / "score.py"), "--predictions", str(p), "--out", str(out)]
        if judgments is not None:
            j = Path(d) / "j.json"
            j.write_text(json.dumps(judgments))
            cmd += ["--judgments", str(j)]
        subprocess.run(cmd, check=True, capture_output=True)
        return json.loads(out.read_text())


def oracle():
    preds, judg = {}, {}
    for iid, it in ITEMS.items():
        if it["mode"] == "reactive":
            preds[iid] = {"answers": {s: c["answer"] for s, c in it["checkpoints"].items()}}
            for s in it["checkpoints"]:
                judg[f"{iid}|{s}"] = True
        else:
            preds[iid] = {"responses": [{"time_s": t["window_s"][0], "answer": t["answer"]}
                                        for t in it["triggers"]]}
            for i, _ in enumerate(it["triggers"]):
                judg[f"{iid}|{i}"] = True
    return preds, judg


class BuildTests(unittest.TestCase):
    def test_dataset_is_fresh(self):
        self.assertEqual((ROOT / "dataset.json").read_text(), build.build(),
                         "dataset.json is stale; rerun build.py")

    def test_video_and_episode_counts(self):
        s = DATA["summary"]
        self.assertEqual((s["videos"], s["episodes"], s["items"]), (29, 30, 270))

    def test_model_view_carries_no_answers(self):
        self.assertEqual(len(VIEW), len(ITEMS))
        for row in VIEW:
            for key in build.GOLD_KEYS + ("answer", "window_s"):
                self.assertNotIn(f'"{key}"', json.dumps(row), row["item_id"])

    def test_proactive_windows_are_causal(self):
        for iid, it in ITEMS.items():
            for t in it.get("triggers", []):
                self.assertGreaterEqual(t["window_s"][0], it["ask_s"], iid)
                self.assertLess(t["window_s"][0], t["window_s"][1], iid)

    def test_holoassist_support_is_visible_at_question_time(self):
        source = json.loads((build.REPO / "experiments/holoassist_20/annotated_12_v5/annotations.json").read_text())
        episodes = {e["case_id"]: e for e in source["episodes"]}
        checked = 0
        for _, e, i, full in build.iter_items(DATA):
            ep = episodes.get(e["episode_id"])
            if ep is None:
                continue
            for c in ep["checkpoints"]:
                if c["stage"] in i.get("checkpoints", {}):
                    self.assertLess(c["latest_capture_time"], i["checkpoints"][c["stage"]]["t"], full)
                    checked += 1
            for t in i.get("triggers", []):
                if i["task"] == "reveal_alert":
                    self.assertLessEqual(t["window_s"][0], ep["evidence_start_seconds"], full)
        self.assertEqual(checked, 195)

    def test_silent_items_have_reason(self):
        for iid, it in ITEMS.items():
            if it["mode"] == "proactive" and not it["triggers"]:
                self.assertTrue(it.get("silence_reason"), iid)

    def test_each_video_has_one_split_group(self):
        ids = [(v["source"], v["video_id"]) for v in DATA["videos"]]
        self.assertEqual(len(ids), len(set(ids)))


class ScoreTests(unittest.TestCase):
    def test_oracle_scores_perfectly(self):
        preds, judg = oracle()
        r = run_score(preds, judg)
        self.assertEqual(r["unjudged_free_text"], 0)
        self.assertEqual(r["proactive"]["timely_hit_rate"], 1.0)
        self.assertEqual(r["proactive"]["premature_rate"], 0.0)
        self.assertEqual(r["proactive"]["false_alarm_rate"], 0.0)
        for name, a in {**r["proactive"]["by_task"], **r["reactive"]["by_task"]}.items():
            self.assertEqual(a["accuracy_on_judged"], 1.0, name)

    def test_answering_immediately_is_premature_or_false_alarm(self):
        preds = {}
        for iid, it in ITEMS.items():
            if it["mode"] == "proactive":
                preds[iid] = {"responses": [{"time_s": it["ask_s"], "answer": "YES"}]}
        r = run_score(preds)
        self.assertEqual(r["proactive"]["false_alarm_rate"], 1.0)
        self.assertGreater(r["proactive"]["premature_rate"], 0.5)

    def test_always_silent_misses_every_trigger(self):
        r = run_score({})
        self.assertEqual(r["proactive"]["timely_hit_rate"], 0.0)
        self.assertEqual(r["proactive"]["false_alarm_rate"], 0.0)

    def test_unjudged_free_text_is_not_counted_correct(self):
        preds, _ = oracle()
        r = run_score(preds)
        self.assertGreater(r["unjudged_free_text"], 0)
        hd = r["reactive"]["by_task"]["reveal_perception"]
        self.assertEqual(hd["correct"], 0)


if __name__ == "__main__":
    unittest.main()
