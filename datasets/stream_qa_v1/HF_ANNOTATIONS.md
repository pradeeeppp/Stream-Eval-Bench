# Source annotations

The full annotations behind the 270 questions. All of these are evaluator-only:
never show them to a model. They are screened drafts, not independently reviewed.

## `hd_epic/` (17 episodes)

| Path | Contents |
|---|---|
| `episodes/<episode>/` | `annotation.json` (object registry, events, claims, checkpoints, protected facts), `observations.jsonl` (one row per second), `evidence_graph.json` |
| `recordings/<episode>/events.json` | Every narrated action in the whole recording |
| `recordings/<episode>/object_registry.json` | Every moved object in the whole recording, with the time, place and box of each movement |
| `recordings/<episode>/evidence_graph.json` | Those events and objects, linked |
| `recordings/<episode>/state_transitions.json`, `action_outcomes.json`, `evidence_assessments.json` | State changes, outcomes and evidence sufficiency, for the episode stream only |
| `dataset.json` | All 17 episodes in one file: source window, cutoffs, evidence graph and 5 tasks |
| `visual_review.json` | Footage check notes for each episode |

**Who labelled what**

- **Official HD-EPIC annotators:** event text and times, and everything in the
  whole-recording `events.json` and `object_registry.json`. CC BY-NC 4.0.
- **One AI reviewer (Claude), not blind:** the episode object registries, visible
  seconds, states and scene descriptions, from one 512-px frame per second.
- **Derived by script:** links between events and objects, state transitions,
  outcomes and evidence sufficiency.

**Differences from HoloAssist**

- Per-second observations cover the episode stream, not the whole recording.
- There is no `tracking/` folder. Whole-recording tracking is in `recordings/`.
- Outcomes are only `state_change_observed` or `not_assessed`. Whether an action
  reached its goal is not judged.

Times are seconds in the original HD-EPIC recording. To find a frame, use
`clip_frame_index` in `videos/hd_epic/<episode>.mp4`. `rgb24_sha256` is the hash of
its decoded pixels and can differ between video decoders. `bbox_native_pixels`
refers to the original recording, not the 512-px clip.

## `holoassist/` (12 recordings, 13 episodes)

| Path | Contents |
|---|---|
| `annotations.json` | All 13 episodes in one file: object registry, events, claims, checkpoints, protected facts |
| `episodes/<episode>/` | The same per episode: `annotation.json`, `observations.jsonl` (one row per second), `evidence_graph.json` |
| `recordings/<video>/` | Whole-recording registry, events, observations and evidence graph with claims linked in, plus state changes, action outcomes and evidence sufficiency |
| `tracking/<video>/` | Whole-recording tracking: `object_registry.json`, `events.json`, `observations.jsonl`, `evidence_graph.json` |
| `guide_rows.json` | Question, evidence time and answer rows |
| `inputs.json`, `expected.json` | The 91 original evaluation requests and their answers |
| `annotation_layer_inputs.json`, `annotation_layer_expected.json` | Extra diagnostic probes (sufficiency, transitions, dependencies, outcomes) and their answers |
| `prefix_review_forms.json` | Forms for blind review of the prefix answers |
| `review_provenance.json` | How the review was done, and by what kind of reviewer |
| `summary.json` | Counts and status |
| `ANNOTATION_REPORT.md`, `ANNOTATION_LAYER_AUDIT.md` | Readable report and coverage audit |

Times are seconds in the matching file under `videos/holoassist/`.

`path` fields that point to PNG or JPG frames refer to the project's working
folders. Those images are not included. Get the frame from the video using
`actual_pts_seconds`. The image hashes apply to the original extracted files.
"Not observed" means hidden, out of view or unidentifiable, not absent.
