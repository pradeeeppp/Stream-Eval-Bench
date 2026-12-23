"""Check every video in Stream-QA v1 against the benchmark admission gates.

Checks the recorded annotations, and folds in footage review notes from
visual_review.json where they exist. A 'conflict' there makes the episode
need work.

Writes quality.json (per video, per gate) and prints a summary table.

  python3 datasets/stream_qa_v1/validate_quality.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
HA_DIR = REPO / "experiments/holoassist_20/annotated_12_v5"
HD_FILE = REPO / "datasets/hd_epic_v1/dataset.json"

# Thresholds (seconds)
MIN_STREAM = 10.0
MIN_MEMORY_GAP = 2.0   # time between the past event and the question
MIN_PREFIX = 3.0       # footage the model sees before the question
MIN_EVENT_TO_REVEAL = 5.0  # how long the model must hold the open question

GATES = {
    "G1_claim": "One clear predicate about a specific past occurrence",
    "G2_event_identity": "Target event fixed; look-alike events recorded",
    "G3_prefix_unknown": "Prefix can't settle the answer (or control says why)",
    "G4_evidence": "Reveal lies after the cutoff, inside the stream, with an effect label",
    "G5_protected": "At least two protected facts, known at the prefix",
    "G6_clock": "Times in a consistent order on one source clock",
    "G7_exact_input": "Exact model frames/clips frozen with hashes",
    "G8_independent": "Independent blind-prefix review and adjudication",
    "G9_shortcut": "Answer not guessable from the question pattern alone",
    "G10_provenance": "Source identity, hash and split group recorded",
}


def gate(status, note=""):
    return {"status": status, "note": note}


def compound(q):
    """Two conditions joined by 'and' (an either/or choice is one question)."""
    return bool(re.search(r"(?<!-)\band\b(?!-)", q.split("?")[0])) and "between" not in q


# ---------------------------------------------------------------- HoloAssist

def holoassist():
    ann = json.loads((HA_DIR / "annotations.json").read_text())
    media = json.loads((HA_DIR / "evaluation_media_manifest.json").read_text())["frames"]
    media_dir_exists = (HA_DIR / "media/evaluation").exists()
    by_video = {}
    for ep in ann["episodes"]:
        by_video.setdefault(ep["sample_id"], []).append(ep)
    for vid, eps in sorted(by_video.items()):
        for ep in eps:
            g, m = {}, {}
            cps = {c["stage"]: c for c in ep["checkpoints"]}
            claims = {c["claim_id"]: c for c in ep["claims"]}
            target = next(c for c in ep["claims"] if c["role"] == "historical_revision")
            start, end = ep["excerpt"]["capture_interval_seconds"]
            m.update(stream_s=round(end - start, 1),
                     prefix_s=round(ep["prefix_cutoff"] - start, 1),
                     memory_gap_s=round(ep["prefix_cutoff"] - target["target_reference_time"], 1),
                     reveal_gap_s=round(ep["evidence_start_seconds"] - ep["prefix_cutoff"], 1),
                     target_pattern=f"{cps['prefix']['answers'][target['claim_id']]}->"
                                    f"{cps['reveal']['answers'][target['claim_id']]}")

            q = target["question"]
            g["G1_claim"] = (gate("warn", "question joins two conditions") if compound(q)
                             else gate("pass", "fixed historical time"))

            amb = ep.get("object_ambiguities") or []
            similar = any(o.get("similar_objects") for o in ep["object_registry"])
            g["G2_event_identity"] = gate(
                "pass" if (amb or similar) else "warn",
                f"{len(amb)} ambiguity group(s), similar objects: {similar}"
                if (amb or similar) else "no look-alike object or event recorded")

            pre = cps["prefix"]["answers"][target["claim_id"]]
            pr = ep["prefix_review"]
            if pre != "UNKNOWN":
                g["G3_prefix_unknown"] = gate("fail", f"prefix answer is {pre}")
            else:
                g["G3_prefix_unknown"] = gate(
                    "warn", "prefix judged by a reviewer who had seen the reveal"
                    if pr.get("reviewer_had_seen_reveal") else "screened")

            ok = (ep["prefix_cutoff"] <= ep["evidence_start_seconds"]
                  <= ep["evidence_end_seconds"] <= ep["followup_cutoff"])
            g["G4_evidence"] = gate("pass" if ok else "fail",
                                    ep["knowledge_transition"] if ok else "evidence outside stream")

            prot = [claims[c] for c in ep["protected_claim_ids"]]
            known = [c for c in prot if cps["prefix"]["answers"][c["claim_id"]] != "UNKNOWN"]
            g["G5_protected"] = gate("pass" if len(known) >= 2 else "fail",
                                     f"{len(known)}/{len(prot)} known at prefix")

            order = [start, target["target_reference_time"], ep["prefix_cutoff"],
                     ep["evidence_start_seconds"], ep["post_cutoff"], ep["followup_cutoff"], end]
            mono = all(a <= b + 1e-6 for a, b in zip(order, order[1:]))
            g["G6_clock"] = gate("pass" if mono else "fail", "source PTS, 1 Hz samples")

            frames = [k for k in media if k.startswith(f"{vid}:")]
            hashed = all(media[k].get("sha256") for k in frames)
            g["G7_exact_input"] = gate(
                "pass" if frames and hashed else "fail",
                f"{len(frames)} frozen 448x252 frames with hashes"
                + ("" if media_dir_exists else "; image files not on this machine"))

            g["G8_independent"] = gate("pending", "single reviewer; no independent admission")

            post = cps["reveal"]["answers"][target["claim_id"]]
            g["G9_shortcut"] = gate("warn" if post == "YES" else "pass",
                                    f"target goes {m['target_pattern']}"
                                    + ("; matches the common no-then-yes pattern" if post == "YES" else ""))

            g["G10_provenance"] = gate("pass" if ep.get("source_sha256") and ep.get("split_group")
                                       else "fail", f"split group {ep['split_group']}")
            yield {"source": "holoassist", "video_id": vid, "episode_id": ep["case_id"],
                   "class": "natural_reveal", "gates": g, "metrics": m}


# ------------------------------------------------------------------ HD-EPIC

def hd_epic():
    data = json.loads(HD_FILE.read_text())
    media_manifest = (HD_FILE.parent / "media/manifest.json").exists()
    for ep in data["episodes"]:
        g, m = {}, {}
        graph = ep["evidence_graph"]
        tasks = {t["type"]: t for t in ep["tasks"]}
        target = next(e for e in graph["events"] if e["role"] == "historical_target")
        link = graph["links"][0] if graph["links"] else None
        cls = ep["classification"]
        start, end = ep["source_window_s"]
        post_obs = [o for o in graph["observations"]
                    if o["event_id"] == "E1" and o["phase"] == "post"]
        ev_start = post_obs[0]["capture_interval_s"][0] if post_obs else None
        m.update(stream_s=round(ep["post_cutoff_s"] - start, 1),
                 prefix_s=round(ep["prefix_cutoff_s"] - start, 1),
                 memory_gap_s=round(ep["prefix_cutoff_s"] - target["capture_interval_s"][1], 1),
                 reveal_gap_s=round(ev_start - ep["prefix_cutoff_s"], 1) if ev_start else None,
                 target_pattern=f"{tasks['historical_claim']['expected']['prefix'][:20]}->"
                                f"{tasks['historical_claim']['expected']['post'][:20]}")

        q = tasks["historical_claim"]["question"]
        g["G1_claim"] = gate("warn", "question joins two conditions") if compound(q) \
            else gate("pass", "anchored to a described occurrence")

        mode = ep["attribution_mode"]
        g["G2_event_identity"] = gate(
            "pass" if mode != "single_target_localization" else "warn",
            mode.replace("_", " "))

        pre = tasks["historical_claim"]["expected"]["prefix"]
        if cls == "natural_reveal_candidate":
            g["G3_prefix_unknown"] = gate("warn" if pre == "unknown" else "fail",
                                          "draft prefix label; no blind review" if pre == "unknown"
                                          else f"prefix answer is {pre}")
        else:
            g["G3_prefix_unknown"] = gate("pass", f"{cls.replace('_', ' ')}: prefix answer by design")

        if cls == "state_change_control":
            ok = any(e["role"] == "new_occurrence" for e in graph["events"])
            g["G4_evidence"] = gate("pass" if ok else "fail", "new occurrence recorded")
        else:
            ok = bool(link) and ev_start is not None and \
                ep["prefix_cutoff_s"] <= ev_start <= link["evidence_observed_by_s"] <= ep["post_cutoff_s"]
            note = f"{link['effect']}" if link else "no evidence link"
            if link and "First visibility needs frame-level review" in link.get("support", ""):
                note += "; first visibility not frame-checked"
            g["G4_evidence"] = gate("pass" if ok else "fail", note)

        prot = [tasks["historical_preservation"], tasks["recent_state_preservation"]]
        known = [t for t in prot if t["expected"].get("prefix") not in (None, "unknown")]
        g["G5_protected"] = gate("pass" if len(known) == 2 else "fail",
                                 f"{len(known)}/2 known at prefix (one past, one current)")

        order = [start, target["capture_interval_s"][0], ep["prefix_cutoff_s"],
                 ep["post_cutoff_s"], end]
        mono = all(a <= b + 1e-6 for a, b in zip(order, order[1:]))
        g["G6_clock"] = gate("pass" if mono else "fail", "source MP4 seconds")

        g["G7_exact_input"] = gate("pass" if media_manifest else "fail",
                                   "clip manifest present" if media_manifest
                                   else "clips not built; run hd_epic_v1/prepare.py --prepare")

        adm = ep["admission"]
        done = [k for k in ("blind_prefix", "independent_continuity", "independent_adjudication")
                if adm.get(k)]
        g["G8_independent"] = gate("pass" if len(done) == 3 else "pending",
                                   f"{len(done)}/3 independent reviews recorded")

        if cls == "natural_reveal_candidate":
            g["G9_shortcut"] = gate("warn", "unknown->known, the common pattern")
        else:
            g["G9_shortcut"] = gate("pass", f"{cls.replace('_', ' ')} breaks the pattern")

        g["G10_provenance"] = gate(
            "warn", f"split group {ep['split_group_id']}; source URI but no file hash")
        yield {"source": "hd_epic", "video_id": ep["recording_id"], "episode_id": ep["id"],
               "class": cls, "gates": g, "metrics": m}


# --------------------------------------------------------------- verdicts

def extra_flags(r):
    m, flags = r["metrics"], []
    if m["stream_s"] < MIN_STREAM:
        flags.append(f"short stream ({m['stream_s']} s)")
    if m["prefix_s"] < MIN_PREFIX:
        flags.append(f"short prefix ({m['prefix_s']} s)")
    if m["memory_gap_s"] < MIN_MEMORY_GAP:
        flags.append(f"past event only {m['memory_gap_s']} s before the question")
    if m["reveal_gap_s"] is not None:
        m["event_to_reveal_s"] = round(m["memory_gap_s"] + m["reveal_gap_s"], 1)
        if m["event_to_reveal_s"] < MIN_EVENT_TO_REVEAL:
            flags.append(f"reveal only {m['event_to_reveal_s']} s after the event")
    return flags


def load_visual():
    """Footage review notes, if any (visual_review.json)."""
    path = ROOT / "visual_review.json"
    return json.loads(path.read_text())["episodes"] if path.exists() else {}


def verdict(r):
    s = [v["status"] for k, v in r["gates"].items() if k != "G8_independent"]
    if "fail" in s or r["visual"]["status"] == "conflict":
        return "needs_work"
    return "pilot_ready"


def main():
    rows = list(holoassist()) + list(hd_epic())
    visual = load_visual()
    for r in rows:
        r["visual"] = visual.get(r["episode_id"], {"status": "not_viewed"})
        r["flags"] = extra_flags(r)
        r["verdict"] = verdict(r)
        r["benchmark_admitted"] = r["gates"]["G8_independent"]["status"] == "pass"

    gate_tally = {k: {} for k in GATES}
    for r in rows:
        for k, v in r["gates"].items():
            gate_tally[k][v["status"]] = gate_tally[k].get(v["status"], 0) + 1
    out = {
        "checked": "recorded annotations for all episodes; footage for those in visual_review.json",
        "visual": {st: sum(r["visual"]["status"] == st for r in rows)
                   for st in ("consistent", "check", "conflict", "not_viewed")},
        "gates": GATES,
        "thresholds_s": {"min_stream": MIN_STREAM, "min_prefix": MIN_PREFIX,
                         "min_memory_gap": MIN_MEMORY_GAP,
                         "min_event_to_reveal": MIN_EVENT_TO_REVEAL},
        "videos": len({(r["source"], r["video_id"]) for r in rows}),
        "episodes": len(rows),
        "verdicts": {v: sum(r["verdict"] == v for r in rows) for v in ("pilot_ready", "needs_work")},
        "benchmark_admitted": sum(r["benchmark_admitted"] for r in rows),
        "gate_tally": gate_tally,
        "episodes_detail": rows,
    }
    (ROOT / "quality.json").write_text(json.dumps(out, indent=1) + "\n")

    sym = {"pass": "✓", "warn": "~", "fail": "✗", "pending": "…"}
    print(f"{'episode':9} {'video':22} {'class':12} " + " ".join(k.split('_')[0] for k in GATES)
          + "  verdict      stream memgap reveal")
    for r in rows:
        print(f"{r['episode_id']:9} {r['video_id'][:22]:22} {r['class'][:12]:12} "
              + " ".join(f"{sym[r['gates'][k]['status']]:>2}" for k in GATES)
              + f"  {r['verdict']:12} {r['metrics']['stream_s']:>6} {r['metrics']['memory_gap_s']:>6}"
              f" {str(r['metrics']['reveal_gap_s']):>6}")
    print(json.dumps({k: out[k] for k in ("videos", "episodes", "verdicts", "benchmark_admitted",
                                          "visual")}, indent=1))


if __name__ == "__main__":
    main()
