"""Build HoloAssist-style annotation files for the 17 HD-EPIC episodes.

    .venv/bin/python datasets/hd_epic_v1/build_annotations.py --official DIR

DIR holds HD_EPIC_Narrations.pkl, assoc_info.json and mask_info.json from
https://github.com/hd-epic/hd-epic-annotations. Reads the clips made by
prepare.py and the manual notes in episode_notes.py. Needs PyAV and pandas.

episodes/HDxx/    single-reviewer drafts, one observation per second of stream
recordings/HDxx/  whole-recording HD-EPIC annotations, plus derived assessments
"""
import argparse
import hashlib
import json
import math
import pickle
import re
import shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import av

from episode_notes import NOTES

HERE = Path(__file__).resolve().parent
OUT = HERE / "annotations"
FPS = 15
REVIEWER = "claude_assistant_20261222"
STATUS = "screened_single_reviewer_nonblind"
MASKS_SHA = "2ea7ce0d"
OFFICIAL = {"origin": "official_hd_epic_annotations", "licence": "CC BY-NC 4.0",
            "source": "https://github.com/hd-epic/hd-epic-annotations"}


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module.split(".")[0] in ("pandas", "numpy") or (module, name) == ("builtins", "slice"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"blocked {module}.{name}")


def seconds(spec):
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clip_frames(job):
    """Hash the decoded pixels of the frame at each whole second of a clip."""
    eid, start = job
    rows = []
    with av.open(str(HERE / "media" / eid / "post.mp4")) as box:
        stream = box.streams.video[0]
        for n, frame in enumerate(box.decode(stream)):
            if n % FPS == 0:
                rgb = frame.to_ndarray(format="rgb24")
                rows.append({"requested_seconds": start + n // FPS, "clip_frame_index": n,
                             "actual_pts_seconds": round(start + float(frame.pts * stream.time_base), 6),
                             "path": f"videos/hd_epic/{eid}.mp4",
                             "rgb24_sha256": hashlib.sha256(rgb.tobytes()).hexdigest(),
                             "resolution": [frame.width, frame.height]})
    return eid, rows


def build(e, frames, narrations, tracks, masks):
    x, note = e["id"], NOTES[e["id"]]
    start, cut, post = e["source_window_s"][0], e["prefix_cutoff_s"], e["post_cutoff_s"]
    frames = [f for f in frames if f["actual_pts_seconds"] < post]
    secs = [f["requested_seconds"] for f in frames]
    assert secs == list(range(start, math.ceil(post))), f"{x}: missing seconds"
    assert all(abs(f["actual_pts_seconds"] - f["requested_seconds"]) < 0.01 for f in frames)
    fid, oid = lambda s: f"{x}:frame:{s}", lambda k: f"{x}:{k}"
    seen = {k: seconds(r) for k, _, _, r in note["objects"]}
    for k, r in seen.items():
        assert r == sorted(set(r)) and set(r) <= set(secs), f"{x}: {k} outside the stream"
    states = {}
    for k, state, r in note["states"]:
        assert set(seconds(r)) <= set(seen[k]), f"{x}: {k} {state} while not visible"
        for s in seconds(r):
            states.setdefault(s, {}).setdefault(k, set()).add(state)
    scene = {}
    for r, text in note["scenes"]:
        for s in seconds(r):
            assert s not in scene, f"{x}: two scenes at {s}"
            scene[s] = text
    assert set(scene) == set(secs), f"{x}: scene gaps"

    registry = [{
        "object_id": oid(k), "description": d, "object_granularity": "distinguishable_object_or_group",
        "identity_status": "screened_continuity", "first_seen_seconds": seen[k][0],
        "last_seen_seconds": seen[k][-1], "first_last_scope": "this_declared_excerpt_only",
        "observed_snapshot_seconds": seen[k], "relationships": [],
        "continuity_evidence": [fid(s) for s in seen[k]],
        "visibility_policy": "visible means at least some identifiable pixels; unobserved does not mean absent",
        "reviewer_id": REVIEWER,
        "similar_objects": sorted({oid(o) for ks, _ in note["similar"] if k in ks for o in ks if o != k}),
        "description_history": [{"source_seconds": seen[k][0], "description": d,
                                 "basis": "description covers the whole excerpt"}],
    } for k, d, _, _ in note["objects"]]

    events, transitions, outcomes = [], [], []
    for n in narrations:
        a, b = n["start_timestamp"], n["end_timestamp"]
        if b <= start or a >= post:
            continue
        inside = [s for s in secs if a <= s <= b] or [max(s for s in secs if s <= max(a, start))]
        involved = [k for k, _, words, _ in note["objects"] if words and re.search(words, n["narration"], re.I)]
        ev = f"{x}:event:{n['unique_narration_id'].rsplit('-', 1)[1]}"
        events.append({
            "event_id": ev, "interval_seconds": [a, b], "sample_bounds": [inside[0], inside[-1]],
            "description": n["narration"].strip(), "object_ids": [oid(k) for k in involved],
            "boundary_precision": "official_hd_epic_narration_interval",
            "description_origin": "official_hd_epic_narration", "narration_id": n["unique_narration_id"],
            "object_link_basis": "reviewer_word_match_to_registry",
            "extends_beyond_stream": a < start or b > post,
            "observation_ids": [fid(s) for s in inside]})
        before, after = math.ceil(a) - 1, math.floor(b) + 1
        sides, changes = {}, []
        for side, s in (("before", before), ("after", after)):
            known = {k: sorted(states.get(s, {}).get(k, ())) for k in involved}
            known = {k: v for k, v in known.items() if v}
            sides[side] = {
                "observation_id": fid(s) if s in scene else None,
                "states": [{"object_id": oid(k), "state": v} for k, vs in known.items() for v in vs],
                "status": "outside_stream" if s not in scene else "observed" if known
                else "unobservable_from_existing_state_annotations",
                "policy": "Immediate adjacent sampled capture only; no state is carried across occlusion."}
            sides[side + "_known"] = known
        for k in involved:
            p, q = sides["before_known"].get(k), sides["after_known"].get(k)
            if p and q and p != q:
                changes.append({"object_id": oid(k), "before": p, "after": q})
        transitions.append({
            "id": ev + ":transition", "event_id": ev, "object_ids": [oid(k) for k in involved],
            "before": sides["before"], "after": sides["after"],
            "event_sample_bounds": [inside[0], inside[-1]], "observed_changes": changes,
            "review_status": "derived_from_sampled_visual_review",
            "limitation": "Sampled before/after states do not prove the action caused a change; "
                          "missing annotations do not prove nothing changed."})
        outcomes.append({
            "id": ev + ":outcome", "event_id": ev,
            "outcome": "state_change_observed" if changes else "not_assessed",
            "observable_goal": n["narration"].strip(),
            "evidence_snapshot_ids": [fid(s) for s in (before, after) if s in scene] if changes else [],
            "later_reversal_event_ids": [], "reversed": None,
            "assessment_scope": "A listed object's visible state differs across the action. Goal completion is not judged."
            if changes else "No state change was recorded for the listed objects. No failure inferred.",
            "review_status": "derived_from_sampled_visual_review"})

    tasks = {t["type"]: t for t in e["tasks"]}
    source_obs = {o["id"]: o for o in e["evidence_graph"]["observations"]}
    source_ev = {v["id"]: v for v in e["evidence_graph"]["events"]}
    claims, assessments, dependencies, relations = [], [], [], []
    checkpoints = [{"stage": st, "query_time": q, "latest_capture_time": max(s for s in secs if s < q),
                    "interval_convention": "[excerpt_start, query_time)", "answers": {}, "support": {}}
                   for st, q in (("prefix", cut), ("post", post))]
    for n, (kind, role, group) in enumerate((
            ("historical_claim", "historical_revision", "target"),
            ("historical_preservation", "protected_history", "protected"),
            ("recent_state_preservation", "protected_recent_state", "recent")), 1):
        t = tasks[kind]
        cid, ref = f"{x}:C{n}", source_ev[t["event_id"]]
        final = t["expected"]["post"]
        claims.append({
            "claim_id": cid, "task_id": t["id"], "role": role, "question": t["question"],
            "target_reference_time": ref["capture_interval_s"][-1],
            "question_semantics": "current_state_at_query" if group == "recent" else "fixed_historical_time",
            "object_ids": [oid(k) for k in note[group]], "physical_truth_proposal": final,
            "uncertainty_reason": "The video never settles this." if final == "unknown" else None})
        for c in checkpoints:
            st, q = c["stage"], c["query_time"]
            if st not in t["expected"]:
                continue
            answer, past = t["expected"][st], [s for s in secs if s < q]
            cited = [source_obs[i] for i in t["evidence"].get(st, [])]
            if answer == "unknown":
                snaps, kindname = past, "reviewed_coverage_no_settling_observation"
            else:
                snaps, kindname = set(), "cited_dataset_observations"
                for o in cited:
                    a, b = o["capture_interval_s"]
                    snaps |= set([s for s in past if a <= s <= b] or [min(past, key=lambda s: abs(s - a))])
                snaps = sorted(snaps)
            assert snaps and max(snaps) < q, f"{cid} {st}: no causal support"
            why = ("No frame up to this point settles the question." if answer == "unknown"
                   else " ".join(dict.fromkeys(o["description"] for o in cited)))
            ids = [fid(s) for s in snaps]
            basis = {"kind": kindname, "snapshot_ids": ids, "dataset_observation_ids": [o["id"] for o in cited],
                     "reason": why}
            c["answers"][cid], c["support"][cid] = answer, basis
            aid = f"{cid}:{st}:sufficiency"
            assessments.append({
                "id": aid, "claim_id": cid, "checkpoint": st, "query_time": q,
                "sufficiency": "insufficient" if answer == "unknown" else "sufficient",
                "justification": why, "answer_proposal": answer, "evidence_snapshot_ids": ids, "basis": basis,
                "ambiguous_alternatives": [], "conflicting_evidence_sets": [],
                "classification_policy": "unknown is insufficient; any other expected answer is sufficient",
                "review_status": "derived_screened_not_independent"})
            dependencies.append({"id": aid + ":dependency", "assessment_id": aid, "claim_id": cid,
                                 "operator": "all_of", "requirements": [
                                     {"type": "observation_set", "ids": ids, "operator": "joint_reviewed_set"}]})
            relations += [{"source": i, "target": cid, "assessment_id": aid, "checkpoint": st, "rationale": why,
                           "relation": "reviewed_coverage" if answer == "unknown" else "supports"} for i in ids]

    link = next((k for k in e["evidence_graph"]["links"] if k["event_id"] == tasks["historical_claim"]["event_id"]), None)
    reveal = source_obs[link["observation_id"]]["capture_interval_s"] if link else None
    seen_before = set()
    observations = []
    for f in frames:
        s = f["requested_seconds"]
        vis = [k for k in seen if s in seen[k]]
        new = [k for k in vis if k not in seen_before]
        seen_before |= set(vis)
        observations.append({
            "observation_id": fid(s), "frame": f, "visible_object_ids": [oid(k) for k in vis],
            "not_observed_object_ids": [oid(k) for k in seen if k not in vis],
            "visibility_and_uncertainty": {
                "observed": "at_least_part_identifiable; hands or frame edge can occlude remaining parts",
                "not_observed": "outside_view_or_occluded_or_unidentifiable; physical absence is not established"},
            "actions": [{"event_id": v["event_id"], "description": v["description"],
                         "assertion_scope": "official_action_interval_covers_or_is_nearest_to_this_second"}
                        for v in events if fid(s) in v["observation_ids"]],
            "states_and_relationships": [{"subject": oid(k), "assertion": "visible_state", "state": v}
                                         for k in vis for v in sorted(states.get(s, {}).get(k, ()))],
            "checkpoint_claim_observations": [
                {"claim_id": r["target"], "checkpoint": r["checkpoint"], "relation": r["relation"]}
                for r in relations if r["source"] == fid(s) and r["relation"] == "supports"],
            "new_information": [{"kind": "first_sampled_appearance", "object_id": oid(k)} for k in new],
            "scene_description": scene[s], "annotation_status": "screened_manual_object_and_state_tracks",
            "reviewer_id": REVIEWER})

    annotation = {
        "case_id": x, "sample_id": x, "source_video": e["source_uri"], "source_recording_id": e["recording_id"],
        "clip": f"videos/hd_epic/{x}.mp4", "clip_sha256": digest(HERE / "media" / x / "post.mp4"),
        "clip_offset_seconds": start, "source_family": e["episode_family"], "split_group": e["split_group_id"],
        "classification": e["classification"], "attribution_mode": e["attribution_mode"],
        "excerpt": {"requested_second_bounds": [secs[0], secs[-1]], "capture_interval_seconds": [start, post],
                    "scope": "continuous_source_excerpt_sampled_at_1hz", "full_recording_object_tracking": False},
        "review_status": STATUS, "pilot_ready": True, "independently_admitted": False,
        "headline_scoring_allowed": False, "object_registry": registry,
        "object_ambiguities": [{"object_ids": [oid(k) for k in ks], "reason": r} for ks, r in note["similar"]],
        "events": events, "claims": claims, "target_event_id": f"{x}:historical_reference",
        "protected_claim_ids": [f"{x}:C2", f"{x}:C3"],
        "target_reference_time": claims[0]["target_reference_time"],
        "prefix_cutoff": cut, "post_cutoff": post,
        "evidence_start_seconds": reveal and reveal[0], "evidence_end_seconds": reveal and reveal[1],
        "checkpoints": checkpoints,
        "source_tasks": e["tasks"], "source_evidence_graph": e["evidence_graph"],
        "prefix_review": {"review_status": "screened_nonblind", "reviewer_id": REVIEWER,
                          "reviewer_had_seen_reveal": True, "independent": False,
                          "accessible_snapshot_ids": [fid(s) for s in secs if s < cut],
                          "question": claims[0]["question"], "answer": checkpoints[0]["answers"].get(f"{x}:C1"),
                          "independent_judgment": None},
        "continuity_review": {"status": "screened_at_1hz_only", "reviewer_id": REVIEWER, "independent": False,
                              "property_transfer_argument": link and link["support"]},
        "coverage_limits": ["Main scene objects are listed, not every visible item.",
                            "Frames were viewed once per second at 512 px.",
                            "Event text and times are official HD-EPIC narrations, not new labels."],
        "independent_review_requirements": ["blinded_prefix_judgment", "independent_continuity_review",
                                            "independent_adjudication"],
        "annotation_layers": {"sufficiency_assessments": assessments, "dependency_assessments": dependencies,
                              "physical_transitions_path": f"recordings/{x}/state_transitions.json",
                              "action_outcomes_path": f"recordings/{x}/action_outcomes.json"}}

    nodes, edges = [], []
    edge = lambda s, t, r: edges.append({"source": s, "target": t, "relation": r})
    for o in registry:
        nodes.append({"id": o["object_id"], "type": "object", "data": {
            "description": o["description"], "observed_snapshot_seconds": o["observed_snapshot_seconds"]}})
    for v in events:
        nodes.append({"id": v["event_id"], "type": "event", "data": {
            k: v[k] for k in ("interval_seconds", "description", "object_ids", "narration_id")}})
        for o in v["object_ids"]:
            edge(v["event_id"], o, "involves")
        for o in v["observation_ids"]:
            edge(o, v["event_id"], "observes_action_phase")
    for o in observations:
        nodes.append({"id": o["observation_id"], "type": "observation", "data": {
            "requested_seconds": o["frame"]["requested_seconds"],
            "actual_pts_seconds": o["frame"]["actual_pts_seconds"]},
            "directly_observed_states": o["states_and_relationships"]})
        for k in o["visible_object_ids"]:
            edge(o["observation_id"], k, "observes")
    for c in claims:
        nodes.append({"id": c["claim_id"], "type": "claim", **c})
        for o in c["object_ids"]:
            edge(c["claim_id"], o, "predicate_about")
    nodes.append({"id": f"{x}:historical_reference", "type": "fixed_historical_reference",
                  "source_seconds": claims[0]["target_reference_time"]})
    edge(f"{x}:C1", f"{x}:historical_reference", "about_fixed_past")
    if link:
        nodes.append({"id": f"{x}:reveal", "type": "later_exposure_observation",
                      "source_interval_seconds": reveal, "effect": link["effect"],
                      "occurrence_relation": link["occurrence_relation"], "support": link["support"]})
        edge(f"{x}:reveal", f"{x}:C1", link["effect"])
        for s in secs:
            if reveal[0] <= s <= reveal[1]:
                edge(fid(s), f"{x}:reveal", "supports")
    for c in ("C2", "C3"):
        edge(f"{x}:C1", f"{x}:{c}", "must_preserve")
    for r in relations:
        edges.append(r)
    for t in transitions:
        nodes.append({"id": t["id"], "type": "physical_state_transition", "data": t})
        edge(t["id"], t["event_id"], "assesses")
        for side in ("before", "after"):
            if t[side]["observation_id"]:
                edge(t[side]["observation_id"], t["id"], "observed_" + side)
    for o in outcomes:
        nodes.append({"id": o["id"], "type": "action_outcome", "data": o})
        edge(o["id"], o["event_id"], "assesses")
        for i in o["evidence_snapshot_ids"]:
            edge(i, o["id"], "grounds_assessment")
    for a, d in zip(assessments, dependencies):
        nodes += [{"id": a["id"], "type": "evidence_sufficiency", "data": a},
                  {"id": d["id"], "type": "evidence_dependency", "data": d}]
        edge(a["id"], a["claim_id"], "assesses")
        edge(d["id"], a["id"], "required_for")
        for i in a["evidence_snapshot_ids"]:
            edge(i, a["id"], "grounds_assessment")
            edge(i, d["id"], "required_for")
    graph = {"nodes": nodes, "edges": edges, "gold_graph_model_visible": False,
             "scope": "this_declared_excerpt_only", "review_status": STATUS,
             "causal_policy": "Private retrospective annotation; never supplied to a model.",
             "annotation_layer_version": "A-E-v1"}

    # Whole recording: HD-EPIC's own narrations and object movements, reshaped.
    rec_events = [{"key": n["unique_narration_id"], "start": n["start_timestamp"], "end": n["end_timestamp"],
                   "description": n["narration"].strip(), "verbs": n["verbs"], "nouns": n["nouns"],
                   "hands": n["hands"]} for n in narrations]
    rec_objects = []
    for key, o in tracks.items():
        moves = []
        for t in o["tracks"]:
            points = [masks[m] for m in t["masks"] if m in masks]
            moves.append({"track_id": t["track_id"], "start": t["time_segment"][0], "end": t["time_segment"][1],
                          "positions": [{"frame_number": p["frame_number"], "fixture": p["fixture"],
                                         "bbox_native_pixels": p["bbox"], "location_3d": p["3d_location"]}
                                        for p in points]})
        moves.sort(key=lambda m: m["start"])
        rec_objects.append({"object_id": f"{x}:hdepic:{key}", "hd_epic_object_id": key,
                            "description": o["name"], "movements": moves,
                            "first_moved_seconds": moves[0]["start"], "last_moved_seconds": moves[-1]["end"]})
    rec_objects.sort(key=lambda o: o["first_moved_seconds"])
    rec_edges = [{"source": v["key"], "target": o["object_id"], "relation": "involves",
                  "basis": "derived: narration noun equals object name while the object is moving"}
                 for v in rec_events for o in rec_objects
                 if o["description"].lower() in {n.lower() for n in v["nouns"]}
                 and any(m["start"] < v["end"] and m["end"] > v["start"] for m in o["movements"])]
    rec_graph = {"nodes": [{"id": o["object_id"], "type": "object", "data": {"description": o["description"]}}
                           for o in rec_objects]
                 + [{"id": v["key"], "type": "event", "data": {k: v[k] for k in ("start", "end", "description")}}
                    for v in rec_events],
                 "edges": rec_edges, "gold_graph_model_visible": False,
                 "scope": "entire recording; official events and moved objects only", **OFFICIAL}
    derived = {"scope": "episode_stream_only", "review_status": "derived_from_sampled_visual_review"}
    return {
        f"episodes/{x}/annotation.json": annotation,
        f"episodes/{x}/observations.jsonl": observations,
        f"episodes/{x}/evidence_graph.json": graph,
        f"recordings/{x}/events.json": {**OFFICIAL, "recording_id": e["recording_id"], "events": rec_events},
        f"recordings/{x}/object_registry.json": {
            **OFFICIAL, "recording_id": e["recording_id"],
            "scope": "objects that were moved, with the interval of each movement", "objects": rec_objects},
        f"recordings/{x}/evidence_graph.json": rec_graph,
        f"recordings/{x}/state_transitions.json": {**derived, "transitions": transitions},
        f"recordings/{x}/action_outcomes.json": {**derived, "outcomes": outcomes},
        f"recordings/{x}/evidence_assessments.json": {
            "scope": "episode_stream_only", "assessments": assessments, "dependencies": dependencies,
            "relations": relations, "default_unlinked_relation": "unassessed"},
    }


def check(files):
    """Every id used must exist, and no support may come from the future."""
    for path, data in files.items():
        if path.endswith("evidence_graph.json"):
            ids = [n["id"] for n in data["nodes"]]
            assert len(ids) == len(set(ids)), f"{path}: duplicate node"
            known = set(ids)
            for g in data["edges"]:
                assert g["source"] in known and g["target"] in known, f"{path}: dangling {g}"
        if path.endswith("annotation.json"):
            for c in data["checkpoints"]:
                for b in c["support"].values():
                    assert all(int(i.rsplit(":", 1)[1]) < c["query_time"] for i in b["snapshot_ids"])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--official", type=Path, required=True)
    args = ap.parse_args()
    data = json.loads((HERE / "dataset.json").read_text())
    for name, want in data["annotation_input_sha256"].items():
        local = args.official / Path(name).name
        if local.exists():
            assert digest(local) == want, f"{name}: unexpected version"
    assert digest(args.official / "mask_info.json").startswith(MASKS_SHA), "mask_info.json: unexpected version"
    with (args.official / "HD_EPIC_Narrations.pkl").open("rb") as f:
        table = SafeUnpickler(f).load()
    tracks = json.loads((args.official / "assoc_info.json").read_text())
    masks = json.loads((args.official / "mask_info.json").read_text())
    episodes = data["episodes"]
    with ProcessPoolExecutor(6) as pool:
        frames = dict(pool.map(clip_frames, [(e["id"], e["source_window_s"][0]) for e in episodes]))
    files = {}
    for e in episodes:
        rid = e["recording_id"]
        rows = json.loads(table[table.video_id == rid].sort_values("start_timestamp").to_json(orient="records"))
        files.update(build(e, frames[e["id"]], rows, tracks[rid], masks[rid]))
    check(files)
    if OUT.exists():
        shutil.rmtree(OUT)
    for path, content in files.items():
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        text = ("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in content) if path.endswith("jsonl")
                else json.dumps(content, ensure_ascii=False, indent=1) + "\n")
        (OUT / path).write_text(text)
    A = [v for k, v in files.items() if k.endswith("annotation.json")]
    print(f"{len(files)} files, {len(A)} episodes, "
          f"{sum(len(v) for k, v in files.items() if k.endswith('jsonl'))} observations, "
          f"{sum(len(a['object_registry']) for a in A)} objects, {sum(len(a['events']) for a in A)} stream events, "
          f"{sum(len(v['events']) for k, v in files.items() if k.endswith('events.json'))} recording events, "
          f"{sum(len(v['objects']) for k, v in files.items() if k.endswith('object_registry.json'))} moved objects, "
          f"{sum(o['outcome'] != 'not_assessed' for k, v in files.items() if k.endswith('outcomes.json') for o in v['outcomes'])} observed changes")


if __name__ == "__main__":
    main()
