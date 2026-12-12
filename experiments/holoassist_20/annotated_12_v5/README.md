# Annotated 12-video evaluation set

Git includes annotation JSON, full-recording and episode evidence graphs, observation logs, tasks, evaluation inputs and expected answers, together with source annotations and provenance. Videos, extracted images and model weights are separate assets. See [rebuild instructions](../../../docs/ANNOTATION_REBUILD.md).


> Full-recording tracking covers all 1,616 snapshots. [Coverage and graph integration](full_recording_tracking/README.md).


11 December 2026. The 12 promising sources from [guide review v4](../guide_review_v4/README.md)
now have **13 screened evaluation episodes, 65 scalar claims and 26 protected
historical facts**. HB09 contributes separate paper-drawer and toner-cover episodes.

Read [ANNOTATION_REPORT.md](ANNOTATION_REPORT.md) for all questions, checkpoint
answers, prefix judgments and evidence arguments. [summary.json](summary.json)
contains the machine-readable counts and status.

**Ready for a screened pilot. Independent benchmark admission remains pending.**
No new Qwen inference was run while preparing this package. The image processor
was checked without loading model weights.

## Evidence sufficiency, transitions, dependencies and outcomes

See [the A–E coverage audit](ANNOTATION_LAYER_AUDIT.md) for existing fields,
new graph layers and remaining annotation gaps. Explicit sufficiency records
cover all 195 claim/checkpoint pairs. All 179 event phases have boundary and
sampled outcome reviews. Of 42 candidate structured pairs, 31 pass the
two-sided object track check, including 19 original pairs. The remaining
11 candidates are excluded from scoring. Outcome judgments are scoped
to the cited images. See the audit for counts and limitations.

`evaluate.py --score` now writes `error_recovery.json` and
`model_trace_graph.json`, and stratifies answer behavior by sufficiency. It
requires verified actual prompt/response chains before claiming unhinted
recovery. Model mistakes are never inferred solely from oracle video labels.

Optional A/B/C/E tasks and private labels are saved in
`annotation_layer_inputs.json` and `annotation_layer_expected.json`. These are
atomic diagnostic probes, separate from the 91-request baseline. The scorer
accepts external predictions; no model execution adapter is supplied for these
new probes. A uses frozen 448×252 baseline frames; B/C/E use the referenced
640×360 source samples. Layer C receives causal continuity context. No failed,
partial, ambiguous or conflicting examples were fabricated to balance labels.

To score an external prediction file with `inputs_sha256` and a `predictions`
map from task ID to answer string:

```sh
python3 experiments/holoassist_20/annotated_12_v5/layer_probes.py \
  --predictions /absolute/path/predictions.json \
  --output /absolute/path/layer_scores.json
```

## Annotation scope and completed work

Object tracking covers **12 entire recordings and 1,616 snapshots**, with **343
object/component/group IDs and 179 action phases**. The fixed evaluation excerpts
contain 441 snapshots and 230 scoped IDs. Their 65 claims and 26 protected facts
are connected to the full-source observations and events in every case graph;
video graphs combine all cases belonging to that recording. HB09 retains two
separate episodes. Model inputs remain the 13 fixed excerpts and never include
the annotation graph or future observations.

Full-recording annotation is single-reviewer screening of 1 Hz imagery. It does
not certify pixel-level exhaustive detection, segmentation, unseen persistence,
or identities hidden by overlap. Distant overlapping background equipment and
wiring remain explicit unresolved groups. Independent admission remains pending.

Rebuild full tracks before the episode package:

```sh
python3 experiments/holoassist_20/annotated_12_v5/build_full_tracking.py
python3 experiments/holoassist_20/annotated_12_v5/build.py
```

For each excerpt the package includes:

- An object registry with first/last observed times, per-snapshot associations,
  structural relationships, descriptions and unresolved similar-object links.
- A scene log at every sampled second: observed and unobserved objects,
  action-phase/event IDs, relationships, checkpoint claims and evidence effects.
  “Unobserved” does not establish absence or removal. Visible means at least part
  of an identifiable object is present; detailed segmentation masks are not supplied.
- Separate action occurrences for opening, removal, return and later manipulation.
  Similar sheets, overlapping RAM modules and later green boards are not silently
  merged. Connected wiring and unresolvable piles retain explicit group identities.
- One historical target, two protected facts, an uncertainty control and a
  current-state control. Fixed questions retain the same reference and wording
  at prefix, reveal and follow-up; current questions move with the latest capture.
- A documented nonblind prefix judgment and a property-continuity argument.
  Every native frame between each target and its selected reveal was screened
  in contact strips: **2,155 native-frame selections across the 13 episodes**.
  These review images are 320 pixels wide, not original-resolution motion playback.
- A graph separating the earlier historical reference from the later exposing
  event and observation. The graph and all answers remain evaluator-only.

The 43 episode/continuity contact sheets were inspected. Target and protected
support frames were additionally inspected at the actual evaluated resolution.
First/last object times apply to the declared excerpt only. First sufficient
1 Hz observations are designated; an exact first native visibility boundary is
not asserted and should not be used to report subsecond revision latency.

## Important label revisions

The broad inherited tasks were rewritten as single predicates with explicit
historical times. HB04's prefix was moved earlier, before sufficient side-door
visibility. HB03's reveal checkpoint uses the clearer fully extracted battery
view. HA07's follow-up uses the unobscured repeated battery extraction at 62 s,
rather than a hand-occluded 66 s endpoint.

HA04's final frame looks at another gate/shelf. Its current main-door answer is
**UNKNOWN**, while its earlier closed-door fact remains fixed. A last-seen open
door is not automatically a currently observed open door.

Cabinet questions describe a **copper-coloured coil component**, without claiming
the visual record establishes the winding's material. No label transcription is
required for the small tabletop markings. Printer paper exposed by opening is
kept distinct from externally handled sheets and later loading.

## Evaluation contract

Model images are frozen RGB PNGs at **448×252**, using Pillow LANCZOS resizing
from the v4 640×360 JPEG snapshots, with no captions or overlays. Native indices,
actual source PTS and both source/evaluated image hashes are retained. Audio is
excluded. Source timestamps remain in the prompt.

The processor audit confirms Qwen's patch grid for this rendition is `[1,18,32]`
for a two-frame tubelet, without an additional spatial resize. Packets with an
odd number of frames repeat the last frame; repeated capture timestamps are
explicit and do not denote another event. The presentation rate is 1 fps.

| Condition | Requests | What the model receives |
|---|---:|---|
| Incremental prefix | 13 | Excerpt start through prefix, five questions |
| Incremental reveal | 13 | New 1 Hz frames only, plus exact prior raw response |
| Incremental follow-up | 13 | Next new frames only, plus exact reveal response |
| Joint reveal reference | 13 | Full excerpt history through reveal |
| Joint follow-up reference | 13 | Full excerpt history through follow-up |
| Replay control | 13 | Prior prefix response and the same last prefix capture replayed; no new capture |
| Perception control | 13 | One designated sufficient reveal image, temporally duplicated, and a visible-predicate question |

There are **91 planned requests**, with at most 74 padded frames in a packet.
Question order is deterministic and shuffled per episode; it remains identical
across that episode's repeated queries. No gold answers, object tracks or graph
are inserted into prompts. Incremental deltas are disjoint and their union equals
the joint visual history.

Historical/perception answer polarity is seven YES and six NO after the reveal.
The six negative/count variants use the same original episodes; **they are not
six new empty-container or unrelated-evidence videos**. Source diversity and
negative physical episodes remain limitations.

The scorer reports field accuracy, malformed outputs, UNKNOWN-to-known completion
conditional on an observed UNKNOWN prior, protected-fact loss conditional on a
correct prior, uncertainty preservation, and false commitments after replay.
A wrong prior remaining wrong is not scored as knowledge loss. Invalid output is
never silently converted into UNKNOWN. Every run binds inputs, labels, code,
checkpoint files, package versions, prompts and actual prior-response bytes.

The 65 items are question specifications, not independent factual trials.
At ten prefix checkpoints the fixed protected-state question and the current-state
question refer to the same predicate/time. Those aliases are explicitly recorded;
the scorer reports raw fields and within-request deduplicated claim checks,
including contradictory answers across aliases. Repeated checks across conditions
remain dependent observations.

These conditions test a bounded sampled-stream protocol with prior-answer memory.
They do not establish continuous live perception, natural multi-event retrieval,
causal model internals or a benefit from graph memory. The uncertainty controls
include some facts that cannot be established visually, such as electrical
function; they are abstention controls rather than standalone evidence of a
streaming limitation. Shared hardware/activity families and the two HB09 episodes
must remain grouped in data splits and source-level statistical summaries.

## Files

| File | Purpose |
|---|---|
| `annotations.json` | All episode scopes, objects, actions, claims, checkpoint labels and provenance |
| `cases/<ID>/annotation.json` | One complete screened episode record |
| `cases/<ID>/observations.jsonl` | One observation per sampled second in that excerpt |
| `cases/<ID>/evidence_graph.json` | Private claim/event/evidence links and preservation dependencies |
| `videos/<ID>/observations.jsonl` | Per-video union of annotated excerpt observations |
| `inputs.json` | Frozen model-facing requests and causal image packets |
| `expected.json` | Separate evaluator labels and claim-role mappings |
| `guide_rows.json` | 195 A–V-compatible claim/checkpoint rows, plus explicit temporal fields |
| `prefix_review_forms.json` | Unfilled independent prefix-review forms with exact inputs |
| `independent_admission.template.json` | Separate post-prefix adjudication template; not a blinded packet |
| `evaluation_media_manifest.json` | Frozen 448×252 images and original snapshot provenance |
| `review_media_manifest.json` | Full native-index continuity coverage and inspected strips |
| `review_provenance.json` | Review method, inspected sheets and prior reveal exposure |
| `processor_audit.json` | Processor-only rendition/grid check; no model-generated answer |
| `validation.json` | Data/protocol integrity checks |

`case_notes.py` and `track_notes.py` are the manually authored source annotations.
Media and future run outputs are ignored by Git. Existing v1–v4 annotations and
model results are preserved.

## Rebuild and verify

From the repository root:

```bash
.venv-qwen3b/bin/python experiments/holoassist_20/annotated_12_v5/prepare_review_media.py
.venv-qwen3b/bin/python experiments/holoassist_20/annotated_12_v5/audit_processor.py
python3 experiments/holoassist_20/annotated_12_v5/build.py
python3 experiments/holoassist_20/annotated_12_v5/build.py --check
python3 -m unittest discover -s experiments/holoassist_20/annotated_12_v5 -p 'test_evaluation.py'
python3 experiments/holoassist_20/annotated_12_v5/evaluate.py --dry-run
```

The manual review provenance pins inspected artifacts. If extraction settings,
images or scopes change, re-inspect affected artifacts and update provenance
before rebuilding. Mechanical validation cannot independently establish visual
truth.

When model inference is requested, the prepared runner uses the cached official
Qwen2.5-VL-3B-Instruct checkpoint, pinned revision
`66285546d2b821cf421d4f5eb2576359d3770cd3`, greedy FP16/SDPA and seed 20261211:

```bash
.venv-qwen3b/bin/python experiments/holoassist_20/annotated_12_v5/evaluate.py --run
.venv-qwen3b/bin/python experiments/holoassist_20/annotated_12_v5/evaluate.py --score
```

A small infrastructure run can use `--max-calls 3`; the same directory resumes
only when signatures and memory dependencies match. The runner has not been
executed against model weights for this version. Default scoring is explicitly
screened/provisional.

## Independent review and admission

The annotating assistant had already seen the reveals. The 13 saved prefix
judgments therefore cannot count as independent blind-prefix judgments. The
[guide](../../../docs/VIDEO_ANNOTATION_GUIDE.md) requires reviewer provenance and
independent prefix/continuity judgments before advancing admission.

A prefix-only review bundle has been exported to
`media/blind_prefix_review.zip`. It contains exact prefix PNGs and empty forms,
with no reveal images or proposed answers. Keep the proposed annotations and
admission template away from that reviewer until their prefix judgment is saved.
An independent reviewer then reviews continuity, the protected facts and all
checkpoint labels, recording disagreements explicitly.

After adjudication, fill `independent_admission.template.json`, save it separately
as `independent_admission.json`, and retain the reviewer provenance. The optional
`--tier independent` check rejects missing/stale records, a reveal-exposed prefix
reviewer, the original annotator approving their own work, or unresolved label
disagreements. It does not authenticate reviewer attestations. No current case
has independent admission or permission for headline benchmark scoring.
