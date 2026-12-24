---
pretty_name: Stream-QA v1
license: other
license_name: mixed-source-licenses
task_categories:
- video-text-to-text
- visual-question-answering
language:
- en
size_categories:
- n<1K
configs:
- config_name: default
  data_files:
  - split: validation
    path: data/validation.jsonl
---

# Stream-QA v1

Can a streaming video model use late evidence to correct what it knows about a
past event, without disturbing other facts, and speak up at the right time?

**Status: draft.** Labels were screened but not independently reviewed. No
episode has been admitted to a final benchmark, so use this for development.

| | Count |
|---|---:|
| Videos | 29 (12 HoloAssist, 17 HD-EPIC) |
| Episodes | 30 |
| Reactive items | 150 |
| Proactive items | 120 (44 should fire, 76 should stay silent) |

## Files

| Path | Contents |
|---|---|
| `data/validation.jsonl` | One row per question, with answers and its video path |
| `annotations/` | Full source annotations: evidence graphs, object registries, events, per-second observations and claims. See [its README](annotations/README.md) |
| `videos/holoassist/` | 12 full recordings, audio removed, video stream unchanged |
| `videos/hd_epic/` | 17 episode clips, silent, 15 fps, 512 px wide |
| `videos/manifest.json` | SHA-256 and size of every video |
| `dataset.json` | The same questions nested as video, episode, item. Used by the scorer |
| `score.py` | Scorer (Python standard library only) |

## Using it

- **Times are on the source recording's clock.** Position in the video file is
  `t - video_offset_s`. The offset is 0 for HoloAssist.
- **Show only the episode.** Start at `stream_start_s`, and show only frames
  strictly before the question's time.
- **Never give a model the answers.** Withhold `checkpoints[].answer`,
  `triggers`, `answer_at_end`, `silence_reason`, `episode_class`, `events`, `observations` and everything in `annotations/`.
- **Events and observations are linked in each row.** `observations` lists what
  was seen and when, with the `event_ids` it belongs to and the checkpoints whose
  answer it supports. `events` lists those events with their `observation_ids`,
  limited to the observations in that row. A few observations fall outside any
  labelled event and have empty `event_ids`.
- `annotation_file` and `annotation_ref` point to the source label for each row.
- `episode_class` is empty for HoloAssist, whose source labels do not record one.
- **Reactive items:** ask `question` at each `checkpoints[].t`.
- **Proactive items:** ask once at `ask_s`, then keep streaming to
  `stream_end_s`. Respond inside a trigger window. No triggers means the
  correct behaviour is silence.

```python
from datasets import load_dataset
from huggingface_hub import snapshot_download

root = snapshot_download("abhishekpandir2001/stream-qa-v1", repo_type="dataset")
items = load_dataset("json", data_files=f"{root}/data/validation.jsonl", split="train")
video_path = f"{root}/{items[0]['video']}"
```

Run `python score.py --help` for scoring. Free-text answers need a judge and
are never counted correct automatically.

## Known limitations

- In all HoloAssist episodes the reveal comes about one second after the event,
  so they test noticing more than long memory.
- Most changed answers go from "unknown" to a positive answer.
- HoloAssist prefix labels were not made blind to the reveal.
- HD03's count of "two" comes from the official HD-EPIC narration. The packs are
  hard to count at this resolution.
- HD-EPIC object, state and scene notes were made by one AI reviewer (Claude) who
  had seen the answers, from one frame per second.

## Sources and licences

- **HoloAssist** (Wang et al., ICCV 2023), <https://holoassist.github.io>.
  CDLA-Permissive-2.0, <https://cdla.dev/permissive-2-0/>. Obtained through the
  `lmms-lab/EgoIT-99K` mirror. Audio removed.
- **HD-EPIC** (Perrett et al., CVPR 2025), <https://hd-epic.github.io>. The
  project page states CC BY-NC 4.0,
  <https://creativecommons.org/licenses/by-nc/4.0/>. Trimmed, resized to 512 px,
  resampled to 15 fps and muted. Its narrations and object movements are
  included, reshaped, under `annotations/hd_epic/`. **Non-commercial use only.**

The source authors do not endorse this dataset. Cite both datasets if you use it.
