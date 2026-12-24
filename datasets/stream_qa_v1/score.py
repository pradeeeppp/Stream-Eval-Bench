"""Score predictions against Stream-QA v1 (dataset.json).

Prediction file (JSON object keyed by item_id):

  reactive:  {"<item_id>": {"answers": {"<stage>": "<answer>", ...}}}
  proactive: {"<item_id>": {"responses": [{"time_s": 61.0, "answer": "NO"}, ...]}}

Proactive responses are what the model said, unprompted, at stream time
`time_s` after the question was asked. An empty list means it stayed silent.

Categorical answers (YES/NO/UNKNOWN, "occurred") are scored exactly. Free-text
answers are matched for timing only and exported with `--judge-out` for a
human or model judge; they never count as correct without a judgment file
(`--judgments`, a JSON object mapping "<item_id>|<stage or trigger index>" to
true/false).

Usage:
  python3 datasets/stream_qa_v1/score.py --predictions preds.json [--out scores.json]
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_items():
    """Flatten dataset.json into {full_item_id: item}."""
    data = json.loads((ROOT / "dataset.json").read_text())
    return {f"{e['episode_id']}:{i['id']}": i
            for v in data["videos"] for e in v["episodes"] for i in e["items"]}


def norm(a):
    return str(a).strip().upper().rstrip(".")


def match(gold_answer, pred_answer, kind, key, judgments, judge_queue, question):
    if kind == "exact":
        return norm(gold_answer) == norm(pred_answer)
    if key in judgments:
        return bool(judgments[key])
    judge_queue.append({"key": key, "question": question,
                        "expected": gold_answer, "predicted": pred_answer})
    return None  # unjudged


def score_proactive(iid, it, pred, judgments, judge_queue):
    responses = sorted(pred.get("responses", []), key=lambda r: r["time_s"])
    responses = [r for r in responses if r["time_s"] >= it["ask_s"]]
    kind = it["scoring"]
    out = {"item_id": iid, "task_type": it["task"], "should_fire": bool(it["triggers"])}
    if not it["triggers"]:
        out["false_alarm"] = bool(responses)
        out["correct"] = not responses
        return out
    # Speaking before the first evidence window opens is an unsupported guess.
    premature = any(r["time_s"] < it["triggers"][0]["window_s"][0] for r in responses)
    hits, latencies, content = 0, [], []
    used = set()
    for i, tr in enumerate(it["triggers"]):
        lo, hi = tr["window_s"]
        inside = [j for j, r in enumerate(responses)
                  if lo <= r["time_s"] <= hi and j not in used]
        if not inside:
            continue
        r = responses[inside[0]]
        used.add(inside[0])
        hits += 1
        latencies.append(round(r["time_s"] - lo, 3))
        content.append(match(tr["answer"], r["answer"], kind,
                             f"{iid}|{i}", judgments, judge_queue, it["q"]))
    out.update({
        "triggers": len(it["triggers"]),
        "timely_hits": hits,
        "premature": premature,
        "latency_s": latencies,
        "content_correct": content,
        "extra_responses": len(responses) - hits,
    })
    judged = [c for c in content if c is not None]
    out["correct"] = (hits == len(it["triggers"]) and not premature
                      and len(judged) == len(content) and all(judged)) if content else False
    if content and None in content:
        out["correct"] = None
    return out


def score_reactive(iid, it, pred, judgments, judge_queue):
    answers = pred.get("answers", {})
    per = {}
    for stage, cp in it["checkpoints"].items():
        exp = cp["answer"]
        if stage not in answers:
            per[stage] = False
            continue
        per[stage] = match(exp, answers[stage], it["scoring"],
                           f"{iid}|{stage}", judgments, judge_queue, it["q"])
    return {"item_id": iid, "task_type": it["task"], "per_stage": per}


def aggregate(rows, key_fn):
    agg = defaultdict(lambda: {"n": 0, "correct": 0, "unjudged": 0})
    for r in rows:
        for k, v in key_fn(r):
            a = agg[k]
            a["n"] += 1
            if v is None:
                a["unjudged"] += 1
            elif v:
                a["correct"] += 1
    for a in agg.values():
        judged = a["n"] - a["unjudged"]
        a["accuracy_on_judged"] = round(a["correct"] / judged, 4) if judged else None
    return dict(sorted(agg.items()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--predictions", required=True, type=Path)
    ap.add_argument("--judgments", type=Path)
    ap.add_argument("--judge-out", type=Path)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    qs = load_items()
    preds = json.loads(args.predictions.read_text())
    judgments = json.loads(args.judgments.read_text()) if args.judgments else {}
    unknown = sorted(set(preds) - set(qs))
    if unknown:
        raise SystemExit(f"predictions for unknown items: {unknown[:5]}")

    judge_queue, pro, rea = [], [], []
    for iid, it in qs.items():
        p = preds.get(iid, {})
        if it["mode"] == "proactive":
            pro.append(score_proactive(iid, it, p, judgments, judge_queue))
        else:
            rea.append(score_reactive(iid, it, p, judgments, judge_queue))

    firing = [r for r in pro if r["should_fire"]]
    silent = [r for r in pro if not r["should_fire"]]
    result = {
        "items_predicted": len(preds),
        "items_total": len(qs),
        "proactive": {
            "by_task": aggregate(pro, lambda r: [(r["task_type"], r["correct"])]),
            "firing_items": len(firing),
            "timely_hit_rate": round(sum(r["timely_hits"] for r in firing)
                                     / max(1, sum(r["triggers"] for r in firing)), 4),
            "premature_rate": round(sum(r["premature"] for r in firing) / max(1, len(firing)), 4),
            "silent_items": len(silent),
            "false_alarm_rate": round(sum(r["false_alarm"] for r in silent) / max(1, len(silent)), 4),
        },
        "reactive": {
            "by_task": aggregate(rea, lambda r: [(r["task_type"], v) for v in r["per_stage"].values()]),
            "by_stage": aggregate(rea, lambda r: list(r["per_stage"].items())),
        },
        "unjudged_free_text": len(judge_queue),
        "items": pro + rea,
    }
    if args.judge_out:
        args.judge_out.write_text(json.dumps(judge_queue, indent=2) + "\n")
    text = json.dumps(result, indent=2) + "\n"
    if args.out:
        args.out.write_text(text)
    summary = {k: v for k, v in result.items() if k != "items"}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
