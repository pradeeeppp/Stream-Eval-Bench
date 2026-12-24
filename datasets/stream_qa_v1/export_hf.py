"""Package Stream-QA with its videos as a Hugging Face dataset folder.

    .venv/bin/python datasets/stream_qa_v1/export_hf.py --holoassist-videos DIR --out DIR

DIR holds the source MP4s from belief_revision_v1/download_videos.py. HD-EPIC
clips come from datasets/hd_epic_v1/media. Needs PyAV and .venv/bin/ffmpeg.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import av

from build import iter_items

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FFMPEG = REPO / ".venv/bin/ffmpeg"
HOLO = REPO / "experiments/holoassist_20/annotated_12_v5"
INPUTS = HOLO / "inputs.json"
# Where each source annotation file or folder goes under annotations/.
ANNOTATIONS = {
    REPO / "datasets/hd_epic_v1/dataset.json": "hd_epic/dataset.json",
    REPO / "datasets/hd_epic_v1/annotations/episodes": "hd_epic/episodes",
    REPO / "datasets/hd_epic_v1/annotations/recordings": "hd_epic/recordings",
    HERE / "visual_review.json": "hd_epic/visual_review.json",
    HERE / "HF_ANNOTATIONS.md": "README.md",
    HOLO / "cases": "holoassist/episodes",
    HOLO / "videos": "holoassist/recordings",
    HOLO / "full_recording_tracking": "holoassist/tracking",
    **{HOLO / n: f"holoassist/{n}" for n in (
        "annotations.json", "guide_rows.json", "inputs.json", "expected.json",
        "annotation_layer_inputs.json", "annotation_layer_expected.json",
        "prefix_review_forms.json", "review_provenance.json", "summary.json",
        "ANNOTATION_REPORT.md", "ANNOTATION_LAYER_AUDIT.md")},
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_times(path):
    with av.open(str(path)) as box:
        assert not box.streams.audio, f"{path} still has audio"
        stream = box.streams.video[0]
        return sorted(float(p.pts * stream.time_base) for p in box.demux(stream) if p.pts is not None)


def evidence_links(folder, ref):
    """Events and observations behind a label, linked both ways by ID."""
    note = json.loads((folder / "annotation.json").read_text())
    stages, found = {}, {}  # observation ID -> checkpoints it supports / its row
    if "source_tasks" in note:  # HD-EPIC: observations name their event
        graph = note["source_evidence_graph"]
        for t in note["source_tasks"]:
            if t["id"] == ref:
                for stage, ids in t["evidence"].items():
                    for o in ids:
                        stages.setdefault(o, []).append(stage)
        for o in graph["observations"]:
            if o["event_id"] == ref:  # the question is about a whole event
                stages[o["id"]] = [o["phase"]]
            found[o["id"]] = (*o["capture_interval_s"], o["description"], [o["event_id"]])
        events = [(v["id"], *v["capture_interval_s"], v["description"]) for v in graph["events"]]
    else:  # HoloAssist: events list their one-second observations
        for c in note["checkpoints"]:
            for o in c["support"][ref]["snapshot_ids"]:
                stages.setdefault(o, []).append(c["stage"])
        for line in (folder / "observations.jsonl").read_text().splitlines():
            o = json.loads(line)
            t = o["frame"]["actual_pts_seconds"]
            found[o["observation_id"]] = (t, t, o["scene_description"], [
                v["event_id"] for v in note["events"] if o["observation_id"] in v["observation_ids"]])
        events = [(v["event_id"], *v["interval_seconds"], v["description"]) for v in note["events"]]
    observations = [{"observation_id": o, "event_ids": found[o][3], "start_s": float(found[o][0]),
                     "end_s": float(found[o][1]), "description": found[o][2], "supports_checkpoints": stages[o]}
                    for o in sorted(stages, key=lambda o: found[o][:2])]
    linked = [{"event_id": i, "start_s": float(a), "end_s": float(b), "description": d,
               "observation_ids": [o["observation_id"] for o in observations if i in o["event_ids"]]}
              for i, a, b, d in events]
    return [v for v in linked if v["observation_ids"]], observations


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--holoassist-videos", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True)
    data = json.loads((HERE / "dataset.json").read_text())

    clips, jobs = {}, []  # episode_id -> (path in repo, source time of the clip's first moment)
    for v in data["videos"]:
        for e in v["episodes"]:
            eid = e["episode_id"]
            if v["source"] == "holoassist":
                rel, offset = f"videos/holoassist/{v['video_id']}.mp4", 0.0
                jobs.append((args.holoassist_videos / v["source_video"], rel))
            else:
                rel, offset = f"videos/hd_epic/{eid}.mp4", e["stream"]["start_s"]
                jobs.append((REPO / "datasets/hd_epic_v1/media" / eid / "post.mp4", rel))
            clips[eid] = (rel, offset)

    def place(job):
        src, rel = job
        dst = args.out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if "holoassist" in rel:  # drop audio, copy the video stream untouched
            subprocess.run([str(FFMPEG), "-nostdin", "-v", "error", "-i", str(src), "-map", "0:v:0",
                            "-c", "copy", "-an", "-copyts", "-map_metadata", "-1", str(dst)], check=True)
        else:
            shutil.copyfile(src, dst)
        return rel, {"sha256": sha256(dst), "bytes": dst.stat().st_size}, packet_times(dst)

    with ThreadPoolExecutor(4) as pool:
        placed = list(pool.map(place, dict.fromkeys(jobs)))
    times = {rel: t for rel, _, t in placed}

    # Every frame the HoloAssist labels cite must keep its timestamp.
    cited = {(r["sample_id"], f["actual_pts_seconds"])
             for r in json.loads(INPUTS.read_text())["requests"] for f in r["frames"]}
    checked = 0
    for sample, t in cited:
        have = times.get(f"videos/holoassist/{sample}.mp4")
        if have:
            assert min(abs(x - t) for x in have) < 0.002, f"{sample}: no frame at {t}"
            checked += 1

    rows = []
    for v, e, i, full_id in iter_items(data):
        rel, offset = clips[e["episode_id"]]
        s = e["stream"]
        assert s["end_s"] - offset <= times[rel][-1] + 0.1, f"{full_id}: past the end of {rel}"
        rows.append({
            "id": full_id, "source": v["source"], "video_id": v["video_id"],
            "split_group": v["split_group"], "episode_id": e["episode_id"],
            "episode_class": e["provenance"].get("classification"),
            "video": rel, "video_offset_s": offset,
            "stream_start_s": s["start_s"], "stream_end_s": s["end_s"],
            "mode": i["mode"], "task": i["task"], "question": i["q"], "format": i["format"],
            "ask_s": i.get("ask_s"),
            "checkpoints": [{"stage": k, "t": c["t"], "answer": c["answer"]}
                            for k, c in i.get("checkpoints", {}).items()],
            "triggers": [{"start_s": t["window_s"][0], "end_s": t["window_s"][1], "answer": t["answer"]}
                         for t in i.get("triggers", [])],
            "answer_at_end": i.get("answer_at_end"), "silence_reason": i.get("silence_reason"),
            "scoring": i["scoring"],
            "annotation_file": f"annotations/{v['source']}/episodes/{e['episode_id']}/annotation.json",
            "annotation_ref": i["ref"],
        })
    for src, rel in ANNOTATIONS.items():
        dst = args.out / "annotations" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("README.md", ".DS_Store"))
        else:
            shutil.copyfile(src, dst)
    for row in rows:
        row["events"], row["observations"] = evidence_links(
            (args.out / row["annotation_file"]).parent, row["annotation_ref"])
        assert row["observations"], f"{row['id']}: no observations"
    (args.out / "data").mkdir()
    (args.out / "data/validation.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (args.out / "videos/manifest.json").write_text(
        json.dumps({rel: m for rel, m, _ in placed}, indent=1) + "\n")
    for name in ("dataset.json", "score.py"):
        shutil.copyfile(HERE / name, args.out / name)
    shutil.copyfile(HERE / "HF_CARD.md", args.out / "README.md")
    print(f"{len(rows)} items, {len(placed)} videos, {checked} cited frame times verified, "
          f"{sum(m['bytes'] for _, m, _ in placed) / 1e6:.0f} MB of video")


if __name__ == "__main__":
    main()
