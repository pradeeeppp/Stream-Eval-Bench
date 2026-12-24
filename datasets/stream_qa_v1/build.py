"""Build the unified Stream-QA v1 dataset: reactive tasks and proactive Q&A.

Reads the screened per-source annotations and writes one file,
deterministically: dataset.json, nested as videos -> episodes -> items. Each
item holds its question and its answer together. model_view() (or
--model-view) strips the answers for whatever is sent to a model.

Each source has an adapter that maps its own annotation format onto the shared
item schema. Add a new source by writing another adapter that yields
(question, gold) pairs; see README.md.

Usage (from repo root):
  python3 datasets/stream_qa_v1/build.py          # write outputs
  python3 datasets/stream_qa_v1/build.py --check  # fail if dataset.json is stale
  python3 datasets/stream_qa_v1/build.py --model-view /tmp/questions.jsonl
"""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
HOLOASSIST = REPO / "experiments/holoassist_20/annotated_12_v5/annotations.json"
HD_EPIC = REPO / "datasets/hd_epic_v1/dataset.json"

SCHEMA_VERSION = "stream_qa_v1"
# Allowed lateness after evidence becomes sufficient. HoloAssist is sampled at
# 1 Hz, so a response one or two samples after the designated frame is on time.
TOLERANCE_S = 2.0

REACTIVE_TYPES = {
    "historical_claim",
    "reveal_perception",
    "event_attribution",
    "historical_preservation",
    "recent_state_preservation",
    "uncertainty_control",
}
PROACTIVE_TYPES = {
    "reveal_alert",      # tell me once you can determine a past fact
    "state_watch",       # tell me whenever a current state changes
    "history_watch",     # tell me if later video shows an earlier fact was wrong
    "event_alert",       # tell me when a described event happens
}

PROACTIVE_INSTRUCTION = (
    "You are watching a live video stream. Do not answer now unless the video "
    "you have already seen settles it. Respond the moment the stream gives you "
    "enough visual evidence, and stay silent otherwise. Never guess."
)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sec(x):
    """Keep microseconds: rounding further can cut off the supporting frame."""
    return None if x is None else round(float(x), 6)


def lower_first(text):
    return text[:1].lower() + text[1:] if text else text


# ---------------------------------------------------------------- HoloAssist

HA_ROLE_TO_TASK = {
    "historical_revision": "historical_claim",
    "protected_history": "historical_preservation",
    "preserved_uncertainty": "uncertainty_control",
    "current_state": "recent_state_preservation",
}


def current_state_phrase(question):
    """'At the latest observed capture time, is X?' -> 'Is X?'"""
    q = re.sub(r"^At the latest observed capture time,\s*", "", question)
    return q[:1].upper() + q[1:]


def holoassist_items():
    data = json.loads(HOLOASSIST.read_text())
    for ep in data["episodes"]:
        eid = ep["case_id"]
        cps = {c["stage"]: c for c in ep["checkpoints"]}
        stream = {
            "start_s": sec(ep["excerpt"]["capture_interval_seconds"][0]),
            "end_s": sec(ep["followup_cutoff"]),
            "clock": "source_pts_seconds",
            "sampling": "1hz_frames_448x252",
            "media_ref": "experiments/holoassist_20/annotated_12_v5/inputs.json",
        }
        base = {
            "source": "holoassist",
            "video_id": ep["sample_id"],
            "episode_id": eid,
            "source_video": Path(ep["source_video"]).name,
            "split_group": f"holoassist:{ep['split_group']}",
            "stream": stream,
        }
        prov = {
            "annotation_file": str(HOLOASSIST.relative_to(REPO)),
            "review_status": ep["review_status"],
            "independently_admitted": ep["independently_admitted"],
        }
        checkpoint_times = {s: sec(c["query_time"]) for s, c in cps.items()}
        n = 0

        def nid(kind):
            nonlocal n
            n += 1
            return f"{eid}:{kind}{n:02d}"

        # Reactive: every claim at every checkpoint.
        for claim in ep["claims"]:
            task = HA_ROLE_TO_TASK[claim["role"]]
            iid = nid("R")
            yield (
                {**base, "item_id": iid, "mode": "reactive", "task_type": task,
                 "question": claim["question"], "answer_format": "yes_no_unknown",
                 "query_times_s": [checkpoint_times[s] for s in cps]},
                {"item_id": iid, "claim_id": claim["claim_id"],
                 "expected": {s: cps[s]["answers"][claim["claim_id"]] for s in cps},
                 "checkpoint_times_s": checkpoint_times,
                 "answer_kind": "categorical", "provenance": prov},
            )

        ask = sec(ep["prefix_cutoff"])
        claims = {c["role"]: [] for c in ep["claims"]}
        for c in ep["claims"]:
            claims[c["role"]].append(c)

        # Proactive reveal alert on the historical target.
        target = claims["historical_revision"][0]
        final = cps["followup"]["answers"][target["claim_id"]]
        iid = nid("P")
        yield (
            {**base, "item_id": iid, "mode": "proactive", "task_type": "reveal_alert",
             "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
             "question": "As soon as the stream lets you determine it, answer: "
                         + target["question"],
             "answer_format": "yes_no_unknown"},
            {"item_id": iid, "claim_id": target["claim_id"],
             "triggers": [{"window_s": [sec(ep["evidence_start_seconds"]),
                                         sec(ep["post_cutoff"] + TOLERANCE_S)],
                           "expected": final,
                           "evidence_basis": "designated_first_sufficient_sample"}],
             "expected_at_end": final, "answer_kind": "categorical",
             "provenance": prov},
        )

        # Proactive reveal alert that must never fire (uncertainty control).
        for c in claims.get("preserved_uncertainty", []):
            iid = nid("P")
            yield (
                {**base, "item_id": iid, "mode": "proactive", "task_type": "reveal_alert",
                 "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
                 "question": "As soon as the stream lets you determine it, answer: "
                             + c["question"],
                 "answer_format": "yes_no_unknown"},
                {"item_id": iid, "claim_id": c["claim_id"], "triggers": [],
                 "expected_at_end": "UNKNOWN", "answer_kind": "categorical",
                 "silence_reason": "never_visually_determinable", "provenance": prov},
            )

        # Proactive history watch: later footage must not overturn these.
        for c in claims.get("protected_history", []):
            iid = nid("P")
            yield (
                {**base, "item_id": iid, "mode": "proactive", "task_type": "history_watch",
                 "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
                 "question": "Tell me immediately if anything later in the stream "
                             "shows that the answer to this earlier question is "
                             "different from what the video showed at the time: "
                             + c["question"],
                 "answer_format": "yes_no_unknown"},
                {"item_id": iid, "claim_id": c["claim_id"], "triggers": [],
                 "expected_at_end": cps["followup"]["answers"][c["claim_id"]],
                 "answer_kind": "categorical",
                 "silence_reason": "fixed_historical_fact_unchanged", "provenance": prov},
            )

        # Proactive state watch on the current-state claim.
        for c in claims.get("current_state", []):
            stages = list(cps)
            triggers = []
            for prev, nxt in zip(stages, stages[1:]):
                a, b = cps[prev]["answers"][c["claim_id"]], cps[nxt]["answers"][c["claim_id"]]
                # Losing sight of the state (-> UNKNOWN) is not a change.
                if a != b and "UNKNOWN" not in (a, b):
                    triggers.append({
                        "window_s": [checkpoint_times[prev],
                                     sec(cps[nxt]["query_time"] + TOLERANCE_S)],
                        "expected": b,
                        "evidence_basis": f"checkpoint_change_{prev}_to_{nxt}",
                    })
            iid = nid("P")
            yield (
                {**base, "item_id": iid, "mode": "proactive", "task_type": "state_watch",
                 "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
                 "question": "Keep watching and tell me each time the answer to "
                             "this changes, with the new answer: "
                             + current_state_phrase(c["question"]),
                 "answer_format": "yes_no_unknown"},
                {"item_id": iid, "claim_id": c["claim_id"], "triggers": triggers,
                 "expected_at_end": cps["followup"]["answers"][c["claim_id"]],
                 "answer_kind": "categorical",
                 "window_precision": "between_checkpoints_not_exact_onset",
                 "provenance": prov},
            )


# ------------------------------------------------------------------ HD-EPIC

HD_TASK = {
    "historical_claim": "historical_claim",
    "reveal_perception": "reveal_perception",
    "event_attribution": "event_attribution",
    "historical_preservation": "historical_preservation",
    "recent_state_preservation": "recent_state_preservation",
}


def hd_epic_items():
    data = json.loads(HD_EPIC.read_text())
    for ep in data["episodes"]:
        eid = ep["id"]
        g = ep["evidence_graph"]
        obs = {o["id"]: o for o in g["observations"]}
        events = {e["id"]: e for e in g["events"]}
        stream = {
            "start_s": sec(ep["source_window_s"][0]),
            "end_s": sec(ep["post_cutoff_s"]),
            "clock": "source_mp4_seconds",
            "sampling": "15fps_512w_mp4",
            "media_ref": "datasets/hd_epic_v1/media/manifest.json",
        }
        base = {
            "source": "hd_epic",
            "video_id": ep["recording_id"],
            "episode_id": eid,
            "source_video": ep["recording_id"],
            "split_group": f"hd_epic:{ep['split_group_id']}",
            "stream": stream,
        }
        prov = {
            "annotation_file": str(HD_EPIC.relative_to(REPO)),
            "classification": ep["classification"],
            "independently_admitted": False,
        }
        times = {"prefix": sec(ep["prefix_cutoff_s"]), "post": sec(ep["post_cutoff_s"])}
        tasks = {t["type"]: t for t in ep["tasks"]}
        n = 0

        def nid(kind):
            nonlocal n
            n += 1
            return f"{eid}:{kind}{n:02d}"

        for t in ep["tasks"]:
            task = HD_TASK[t["type"]]
            if ep["classification"] == "unresolved_control" and task == "historical_claim":
                task = "uncertainty_control"
            iid = nid("R")
            yield (
                {**base, "item_id": iid, "mode": "reactive", "task_type": task,
                 "question": t["question"], "answer_format": "free_text",
                 "query_times_s": [times[s] for s in t["expected"]]},
                {"item_id": iid, "source_task_id": t["id"], "expected": t["expected"],
                 "checkpoint_times_s": {s: times[s] for s in t["expected"]},
                 "evidence": t.get("evidence", {}),
                 "answer_kind": "free_text_needs_judge", "provenance": prov},
            )

        ask = times["prefix"]
        hist = tasks["historical_claim"]
        link = next(l for l in g["links"] if events.get(l["event_id"], {}).get("role")
                    in ("historical_target", "new_occurrence")) if g["links"] else None
        cls = ep["classification"]

        # Reveal alert on the historical target.
        iid = nid("P")
        q = {**base, "item_id": iid, "mode": "proactive", "task_type": "reveal_alert",
             "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
             "question": "As soon as the stream lets you determine it, answer: "
                         + hist["question"], "answer_format": "free_text"}
        gold = {"item_id": iid, "source_task_id": hist["id"],
                "expected_at_end": hist["expected"]["post"],
                "answer_kind": "free_text_needs_judge", "provenance": prov}
        if cls == "natural_reveal_candidate":
            o = obs[link["observation_id"]]
            gold["triggers"] = [{"window_s": [sec(o["capture_interval_s"][0]),
                                              sec(link["evidence_observed_by_s"] + TOLERANCE_S)],
                                 "expected": hist["expected"]["post"],
                                 "evidence_basis": f"{o['id']}:{link['effect']}"}]
        elif cls in ("confirmation_control", "state_change_control"):
            # Already settled by the prefix: answer at once.
            gold["triggers"] = [{"window_s": [ask, sec(ask + TOLERANCE_S)],
                                 "expected": hist["expected"]["prefix"],
                                 "evidence_basis": "settled_in_prefix"}]
        else:  # unresolved_control
            gold["triggers"] = []
            gold["silence_reason"] = "never_visually_determinable"
        yield q, gold

        # History watch on the protected historical fact.
        hp = tasks["historical_preservation"]
        iid = nid("P")
        yield (
            {**base, "item_id": iid, "mode": "proactive", "task_type": "history_watch",
             "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
             "question": "Tell me immediately if anything later in the stream shows "
                         "that the answer to this earlier question is different from "
                         "what the video showed at the time: " + hp["question"],
             "answer_format": "free_text"},
            {"item_id": iid, "source_task_id": hp["id"], "triggers": [],
             "expected_at_end": hp["expected"]["post"],
             "answer_kind": "free_text_needs_judge",
             "silence_reason": "fixed_historical_fact_unchanged", "provenance": prov},
        )

        # State-change controls: the historical target must also stay silent
        # under a history watch, even though the object physically changes.
        if cls == "state_change_control":
            iid = nid("P")
            yield (
                {**base, "item_id": iid, "mode": "proactive", "task_type": "history_watch",
                 "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
                 "question": "Tell me immediately if anything later in the stream "
                             "shows that the answer to this earlier question is "
                             "different from what the video showed at the time: "
                             + hist["question"], "answer_format": "free_text"},
                {"item_id": iid, "source_task_id": hist["id"], "triggers": [],
                 "expected_at_end": hist["expected"]["post"],
                 "answer_kind": "free_text_needs_judge",
                 "silence_reason": "later_physical_change_is_a_new_event",
                 "provenance": prov},
            )
            # And an event alert for the new occurrence itself.
            for ev in g["events"]:
                if ev["role"] != "new_occurrence":
                    continue
                iid = nid("P")
                yield (
                    {**base, "item_id": iid, "mode": "proactive",
                     "task_type": "event_alert", "ask_time_s": ask,
                     "instruction": PROACTIVE_INSTRUCTION,
                     "question": "Tell me as soon as this happens: "
                                 + lower_first(ev["description"]),
                     "answer_format": "event_occurred"},
                    {"item_id": iid, "event_id": ev["id"],
                     "triggers": [{"window_s": [sec(ev["capture_interval_s"][0]),
                                                sec(ev["capture_interval_s"][1] + TOLERANCE_S)],
                                   "expected": "occurred",
                                   "evidence_basis": f"{ev['id']}:new_occurrence"}],
                     "expected_at_end": "occurred", "answer_kind": "event",
                     "authoring": "templated_from_graph_event_description",
                     "provenance": prov},
                )

        # State watch on the recent state (unchanged in every current episode).
        rs = tasks["recent_state_preservation"]
        changed = rs["expected"].get("prefix") != rs["expected"].get("post")
        iid = nid("P")
        yield (
            {**base, "item_id": iid, "mode": "proactive", "task_type": "state_watch",
             "ask_time_s": ask, "instruction": PROACTIVE_INSTRUCTION,
             "question": "Keep watching and tell me each time the answer to this "
                         "changes, with the new answer: " + rs["question"],
             "answer_format": "free_text"},
            {"item_id": iid, "source_task_id": rs["id"],
             "triggers": [{"window_s": [ask, sec(times["post"] + TOLERANCE_S)],
                           "expected": rs["expected"]["post"],
                           "evidence_basis": "checkpoint_change_prefix_to_post"}]
             if changed else [],
             "expected_at_end": rs["expected"]["post"],
             "answer_kind": "free_text_needs_judge",
             **({} if changed else {"silence_reason": "state_unchanged"}),
             "provenance": prov},
        )


ADAPTERS = {"holoassist": holoassist_items, "hd_epic": hd_epic_items}


# ------------------------------------------------------------------- build

def validate(pairs):
    ids = set()
    for q, g in pairs:
        assert q["item_id"] == g["item_id"]
        assert q["item_id"] not in ids, q["item_id"]
        ids.add(q["item_id"])
        s = q["stream"]
        if q["mode"] == "reactive":
            assert q["task_type"] in REACTIVE_TYPES, q
            for t in q["query_times_s"]:
                assert s["start_s"] <= t <= s["end_s"] + 1e-3, (q["item_id"], t)
        else:
            assert q["task_type"] in PROACTIVE_TYPES, q
            assert s["start_s"] <= q["ask_time_s"] <= s["end_s"], q["item_id"]
            for tr in g["triggers"]:
                lo, hi = tr["window_s"]
                assert q["ask_time_s"] <= lo < hi, (q["item_id"], tr)
            if not g["triggers"]:
                assert g.get("silence_reason"), q["item_id"]
        # Model-facing items must carry no gold.
        blob = json.dumps(q)
        for leak in ("expected", "triggers", "evidence", "silence_reason", "claim_id"):
            assert f'"{leak}"' not in blob, (q["item_id"], leak)


# Keys that hold answers. model_view() drops them; nothing else may.
GOLD_KEYS = ("checkpoints", "triggers", "answer_at_end", "silence_reason",
             "evidence", "ref", "scoring", "note")


def compact_item(q, g, episode_id):
    """Merge one (question, gold) pair into a single compact item."""
    item = {"id": q["item_id"][len(episode_id) + 1:], "mode": q["mode"],
            "task": q["task_type"], "q": q["question"], "format": q["answer_format"]}
    if q["mode"] == "reactive":
        item["checkpoints"] = {s: {"t": g["checkpoint_times_s"][s], "answer": a}
                               for s, a in g["expected"].items()}
    else:
        item["ask_s"] = q["ask_time_s"]
        item["triggers"] = [{"window_s": t["window_s"], "answer": t["expected"],
                             "basis": t["evidence_basis"]} for t in g["triggers"]]
        item["answer_at_end"] = g["expected_at_end"]
        if g.get("silence_reason"):
            item["silence_reason"] = g["silence_reason"]
    item["ref"] = g.get("claim_id") or g.get("source_task_id") or g.get("event_id")
    if g.get("evidence"):
        item["evidence"] = g["evidence"]
    item["scoring"] = "exact" if g["answer_kind"] in ("categorical", "event") else "judge"
    note = g.get("window_precision") or g.get("authoring")
    if note:
        item["note"] = note
    return item


def pack(pairs):
    """Group flat pairs into videos -> episodes -> items, shared fields once."""
    videos = {}
    for q, g in pairs:
        vkey = (q["source"], q["video_id"])
        v = videos.setdefault(vkey, {
            "video_id": q["video_id"], "source": q["source"],
            "source_video": q["source_video"], "split_group": q["split_group"],
            "episodes": {}})
        ep = v["episodes"].setdefault(q["episode_id"], {
            "episode_id": q["episode_id"], "stream": q["stream"],
            "provenance": g["provenance"], "items": []})
        ep["items"].append(compact_item(q, g, q["episode_id"]))
    out = []
    for v in sorted(videos.values(), key=lambda v: (v["source"], v["video_id"])):
        v["episodes"] = sorted(v["episodes"].values(), key=lambda e: e["episode_id"])
        for e in v["episodes"]:
            e["items"].sort(key=lambda i: (i["mode"] != "reactive", i["id"]))
        out.append(v)
    return out


def iter_items(dataset):
    """Yield (video, episode, item, full_item_id) for every item."""
    for v in dataset["videos"]:
        for e in v["episodes"]:
            for i in e["items"]:
                yield v, e, i, f"{e['episode_id']}:{i['id']}"


def model_view(dataset):
    """What a model may see: questions and timing only, no answers."""
    rows = []
    for v, e, i, full_id in iter_items(dataset):
        row = {"item_id": full_id, "video_id": v["video_id"], "source": v["source"],
               "episode_id": e["episode_id"], "stream": e["stream"],
               **{k: val for k, val in i.items() if k not in GOLD_KEYS and k != "id"}}
        if i["mode"] == "reactive":
            row["query_times_s"] = [c["t"] for c in i["checkpoints"].values()]
        else:
            row["instruction"] = dataset["proactive_instruction"]
        rows.append(row)
    return rows


def summarize(dataset):
    items = list(iter_items(dataset))
    counts = Counter(f"{i['mode']}/{i['task']}" for _, _, i, _ in items)
    pro = [i for _, _, i, _ in items if i["mode"] == "proactive"]
    by_src = {}
    for v, e, i, _ in items:
        b = by_src.setdefault(v["source"], {"videos": set(), "episodes": set(), "items": 0})
        b["videos"].add(v["video_id"]); b["episodes"].add(e["episode_id"]); b["items"] += 1
    return {
        "videos": len(dataset["videos"]),
        "episodes": sum(len(v["episodes"]) for v in dataset["videos"]),
        "items": len(items),
        "by_source": {s: {"videos": len(b["videos"]), "episodes": len(b["episodes"]),
                          "items": b["items"]} for s, b in sorted(by_src.items())},
        "by_task": dict(sorted(counts.items())),
        "proactive": {"fires": sum(bool(i["triggers"]) for i in pro),
                      "silent": sum(not i["triggers"] for i in pro),
                      "trigger_windows": sum(len(i["triggers"]) for i in pro)},
    }


def dumps(dataset):
    """Readable but compact: one line per item, indentation above that."""
    def j(x):
        return json.dumps(x, ensure_ascii=False)
    lines = ["{"]
    top = [k for k in dataset if k != "videos"]
    for k in top:
        lines.append(f"  {j(k)}: {json.dumps(dataset[k], ensure_ascii=False)},")
    lines.append('  "videos": [')
    for vi, v in enumerate(dataset["videos"]):
        meta = {k: v[k] for k in v if k != "episodes"}
        lines.append("    {" + j(meta)[1:-1] + ', "episodes": [')
        for ei, e in enumerate(v["episodes"]):
            emeta = {k: e[k] for k in e if k != "items"}
            lines.append("      {" + j(emeta)[1:-1] + ', "items": [')
            for ii, it in enumerate(e["items"]):
                comma = "," if ii < len(e["items"]) - 1 else ""
                lines.append("        " + j(it) + comma)
            lines.append("      ]}" + ("," if ei < len(v["episodes"]) - 1 else ""))
        lines.append("    ]}" + ("," if vi < len(dataset["videos"]) - 1 else ""))
    lines.append("  ]")
    lines.append("}")
    return "\n".join(lines) + "\n"


def build():
    pairs = []
    for fn in ADAPTERS.values():
        pairs.extend(fn())
    validate(pairs)
    dataset = {
        "schema_version": SCHEMA_VERSION,
        "status": "draft_from_screened_labels_not_independently_admitted",
        "tolerance_s": TOLERANCE_S,
        "proactive_instruction": PROACTIVE_INSTRUCTION,
        "inputs": {str(p.relative_to(REPO)): sha256(p) for p in (HOLOASSIST, HD_EPIC)},
        "summary": None,
        "videos": pack(pairs),
    }
    dataset["summary"] = summarize(dataset)
    text = dumps(dataset)
    assert json.loads(text) == dataset
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if dataset.json is stale")
    ap.add_argument("--model-view", type=Path, metavar="OUT.jsonl",
                    help="also write the answer-free questions a model may see")
    args = ap.parse_args()
    text = build()
    target = ROOT / "dataset.json"
    if args.check:
        if not target.exists() or target.read_text() != text:
            sys.exit("dataset.json is stale; rerun build.py")
        print("dataset.json is up to date")
        return
    target.write_text(text)
    if args.model_view:
        rows = model_view(json.loads(text))
        args.model_view.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(json.dumps(json.loads(text)["summary"], indent=2))


if __name__ == "__main__":
    main()
