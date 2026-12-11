"""Validate the HD-EPIC candidate set and prepare local, silent review clips."""

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "dataset.json"
MEDIA = ROOT / "media"
FRAME_RATE = 15
WIDTH = 512
PHASES = ("prefix", "post")
TASK_TYPES = {
    "historical_claim",
    "reveal_perception",
    "event_attribution",
    "historical_preservation",
    "recent_state_preservation",
}
CLASS_EFFECTS = {
    "natural_reveal_candidate": "refines",
    "confirmation_control": "confirms",
    "state_change_control": "no_new_information",
    "unresolved_control": "unresolved",
}
ENCODER = [
    "-map", "0:v:0", "-c:v", "libx264", "-threads", "2", "-crf", "19",
    "-preset", "ultrafast", "-an", "-map_metadata", "-1",
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(dataset):
    episodes = dataset["episodes"]
    require(10 <= len(episodes) <= 20, "Expected 10–20 recordings")
    require(len({row["id"] for row in episodes}) == len(episodes), "Duplicate episode")
    require(len({row["recording_id"] for row in episodes}) == len(episodes), "Duplicate source")
    for row in episodes:
        episode_id = row["id"]
        start, end = row["source_window_s"]
        cutoff, post = row["prefix_cutoff_s"], row["post_cutoff_s"]
        require(0 <= start < cutoff < post <= end <= row["source_duration_s"], episode_id)
        for boundary in (start, end, cutoff, post):
            require((Fraction(str(boundary)) * FRAME_RATE).denominator == 1, episode_id)
        require(row["split_group_id"] == row["recording_id"].split("-")[0], episode_id)
        require(row["admission"]["status"] == "screened", episode_id)
        require(all(row["admission"][gate] is None for gate in (
            "blind_prefix", "independent_continuity", "independent_adjudication",
        )), episode_id)

        observations = {item["id"]: item for item in row["evidence_graph"]["observations"]}
        events = {item["id"]: item for item in row["evidence_graph"]["events"]}
        require(len(observations) == len(row["evidence_graph"]["observations"]), episode_id)
        require(len(events) == len(row["evidence_graph"]["events"]), episode_id)
        for event in events.values():
            a, b = event["capture_interval_s"]
            require(start <= a <= b < post, f"{episode_id} {event['id']} interval")
        for observation in observations.values():
            a, b = observation["capture_interval_s"]
            earliest, latest = (start, cutoff) if observation["phase"] == "prefix" else (cutoff, post)
            require(observation["phase"] in PHASES and earliest <= a <= b < latest, episode_id)
            require(observation["event_id"] in events, episode_id)
        links = row["evidence_graph"]["links"]
        require(links and all(link["observation_id"] in observations and link["event_id"] in events
                              for link in links), episode_id)
        for link in links:
            evidence = observations[link["observation_id"]]
            require(evidence["phase"] == "post", episode_id)
            same_event = link["occurrence_relation"] == "same_event"
            require(same_event == (link["event_id"] == evidence["event_id"]), episode_id)
            require(link["occurrence_relation"] == (
                "new_event" if row["classification"] == "state_change_control" else "same_event"
            ), episode_id)
            require(link["effect"] == CLASS_EFFECTS[row["classification"]], episode_id)
            require(link["evidence_observed_by_s"] == evidence["capture_interval_s"][1],
                    episode_id)
        tasks = row["tasks"]
        require(len(tasks) == 5 and {task["type"] for task in tasks} == TASK_TYPES, episode_id)
        require(len({task["id"] for task in tasks}) == 5, episode_id)
        for task in tasks:
            require(task["event_id"] in events and task["question"].strip(), task["id"])
            expected_phases = {"post"} if task["type"] in {
                "reveal_perception", "event_attribution",
            } else set(PHASES)
            require(set(task["expected"]) == expected_phases == set(task["evidence"]), task["id"])
            if task["type"] == "historical_claim":
                require((task["expected"]["prefix"] != task["expected"]["post"])
                        == (row["classification"] == "natural_reveal_candidate"), task["id"])
            for phase, answer in task["expected"].items():
                require(phase in PHASES and answer, task["id"])
                cited = task["evidence"][phase]
                require(cited and all(cite in observations for cite in cited), task["id"])
                if phase == "prefix":
                    require(all(observations[cite]["phase"] == "prefix" for cite in cited),
                            f"{task['id']} uses later evidence at prefix")


def ffmpeg(input_args, output_args, path):
    subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", *input_args,
         *output_args, *ENCODER, str(path)],
        check=True,
    )


def describe(path, duration):
    command = [
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path),
    ]
    stream, = json.loads(subprocess.check_output(command))["streams"]
    require(stream["codec_type"] == "video" and stream["width"] == WIDTH, str(path))
    require(Fraction(stream["avg_frame_rate"]) == FRAME_RATE, str(path))
    frames = int(stream["nb_frames"])
    require(frames == round(duration * FRAME_RATE), f"{path} duration")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return {
        "sha256": digest.hexdigest(),
        "frames": frames,
        "resolution": [stream["width"], stream["height"]],
        "fps": FRAME_RATE,
    }


def prepare(row, output, scout_dir):
    start, end = row["source_window_s"]
    cutoff, post = row["prefix_cutoff_s"], row["post_cutoff_s"]
    clips = output / row["id"]
    clips.mkdir()
    window = clips / "window.mp4"
    if scout_dir:
        shutil.copyfile(scout_dir / f"{row['recording_id']}.mp4", window)
    else:
        ffmpeg(
            ["-rw_timeout", "30000000", "-short_seek_size", "1048576", "-ss", str(start),
             "-i", row["source_uri"]],
            ["-t", str(end - start), "-vf", f"scale={WIDTH}:-2,fps={FRAME_RATE}"],
            window,
        )
    manifest = {"window.mp4": describe(window, end - start)}
    manifest["window.mp4"]["source_interval_s"] = [start, end]
    for name, left, right in (
        ("prefix.mp4", start, cutoff),
        ("arrival.mp4", cutoff, post),
        ("post.mp4", start, post),
    ):
        target = clips / name
        ffmpeg(["-ss", str(left - start), "-i", str(window)], ["-t", str(right - left)], target)
        manifest[name] = describe(target, right - left)
        manifest[name]["source_interval_s"] = [left, right]
    return manifest


def review_questions(episodes):
    return [
        {
            "episode_id": row["id"],
            "clip": f"{row['id']}/prefix.mp4",
            "questions": [
                {"id": task["id"], "question": task["question"]}
                for task in row["tasks"] if "prefix" in task["expected"]
            ],
        }
        for row in episodes
    ]


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def verify_media(episodes):
    manifest = json.loads((MEDIA / "manifest.json").read_text())
    require(set(manifest) == {row["id"] for row in episodes}, "Media IDs differ from dataset")
    for row in episodes:
        start, end = row["source_window_s"]
        cutoff, post = row["prefix_cutoff_s"], row["post_cutoff_s"]
        entries = manifest[row["id"]]
        intervals = {
            "window.mp4": [start, end],
            "prefix.mp4": [start, cutoff],
            "arrival.mp4": [cutoff, post],
            "post.mp4": [start, post],
        }
        require(set(entries) == set(intervals), f"{row['id']} missing clips")
        for name, (left, right) in intervals.items():
            path = MEDIA / row["id"] / name
            actual = describe(path, right - left)
            actual["source_interval_s"] = [left, right]
            require(actual == entries[name], f"{path} differs from media manifest")
    actual_questions = json.loads((MEDIA / "prefix_review.json").read_text())
    require(actual_questions == review_questions(episodes), "Prefix review prompts are stale")
    print(f"Verified {len(episodes) * 4} media files and prefix review prompts")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="Build local review MP4s")
    parser.add_argument("--scout-dir", type=Path, help="Use matching pre-extracted review windows")
    parser.add_argument("--verify-media", action="store_true", help="Verify the local media build")
    args = parser.parse_args()
    dataset = json.loads(DATASET.read_text())
    validate(dataset)
    episodes = dataset["episodes"]
    print(f"Validated {len(episodes)} recordings and {sum(len(row['tasks']) for row in episodes)} tasks")
    if args.prepare:
        require(not MEDIA.exists(), f"Move existing {MEDIA} before preparing a fresh build")
        with tempfile.TemporaryDirectory(prefix="hd-epic-", dir=ROOT) as folder:
            output = Path(folder) / "media"
            output.mkdir()
            manifest = {row["id"]: prepare(row, output, args.scout_dir) for row in episodes}
            write_json(output / "manifest.json", manifest)
            write_json(output / "prefix_review.json", review_questions(episodes))
            output.rename(MEDIA)
    if args.verify_media:
        verify_media(episodes)


if __name__ == "__main__":
    main()
