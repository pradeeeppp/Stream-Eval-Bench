# HoloAssist 20: annotation-guide transformation and usefulness screen

Machine-readable annotations, tasks and graph exports are included in Git alongside their builders. See [rebuild instructions](../../../docs/ANNOTATION_REBUILD.md).


The 12 promising sources now have a separate [screened annotation/evaluation
package](../annotated_12_v5/README.md), with object tracks in explicit continuous
excerpts, protected facts and documented prefix judgments. This v4 screen remains
preserved as the selection record.

11 December 2026. Applies [the annotation guide](../../../docs/VIDEO_ANNOTATION_GUIDE.md)
to the existing 20 HoloAssist recordings. This is a **screened review package,
not a fully annotated or independently admitted benchmark**. The earlier
annotations and model results are preserved.

Read [ASSESSMENT.md](ASSESSMENT.md) for the per-video decision and research value,
or [TASKS.md](TASKS.md) for every transformed question and query time.

## What was done

- Extracted and screened 3,245 full-video snapshots, one per integer source second,
  across 78 contact sheets. Inspected 57 additional native-frame selections around
  the newly identified HA03 and HB06 transitions.
- Preserved exact native indices, actual presentation times, image hashes, source
  video hashes and resolution. Snapshot selection takes the latest source frame
  at or before the requested second. Audio is excluded.
- Converted 93 previous task drafts and added two new historical-property leads:
  HA03 tabletop markings and HB06 concealed internal circuit board. There are
  95 task drafts, four or five per video.
- Added per-video object-inventory seeds, scene-phase descriptions, 34 manually
  described visual anchors and per-second records with explicit missing fields.
- Built 20 provisional evidence graphs separating the fixed historical reference,
  later exposing action, arriving evidence and claim. Legacy nodes are namespaced
  and retain their source annotation. Conditional transfer is explicitly unverified.
- Froze 170 causal 1 Hz review packets. Comparison questions occur only after their
  later observations. Gold answers for these changed inputs are null until reviewed.
  These are full-history reference packets, not a streaming memory protocol.

**Decision:** pursue 12 videos as revision candidates, keep five as controls,
and defer three proposed revision cases. These are source-level usefulness
judgments, not model performance or benchmark admission decisions. Sixteen
revision-task proposals exist: 13 in the pursue group and three deferred.

## Contents

| File | Purpose |
|---|---|
| `summary.json` | Counts, per-video verdicts and source/guide provenance |
| `tasks.json` | All task drafts, old proposed labels, temporal semantics and review gaps |
| `guide_rows.json` | A–V column names from the guide, with explicit query/reference fields; unadjudicated ground-truth cells are null |
| `model_review_packets.jsonl` | Model-visible questions and exact causal frame paths, without evaluator answers or graphs |
| `media_manifest.json` | 1 Hz images and contact sheets, with exact source frame provenance |
| `detail_manifest.json` | Additional frames for HA03 and HB06 transition inspection |
| `samples/<ID>/annotation.json` | Source-specific assessment, inventory seed, anchors and tasks |
| `samples/<ID>/observations.jsonl` | One record per second, including phase context; missing frame-exact fields are null |
| `samples/<ID>/evidence_graph.json` | Provisional claim/evidence links and distinct later-exposure events |
| `review_notes.py` | Manually authored visual-screen findings; not model-generated labels |
| `validation.json` | Mechanical integrity checks; no semantic-gold claim |

`media/` is ignored by Git and reproducible from the existing local videos and
native PTS maps. Its hashes remain in the manifests. Paths in JSON are relative
to the repository root.

## What is still incomplete under the guide

A contact-sheet screen does not substitute for continuous motion review. The
object registry is a seed; it does not yet enumerate every background object,
resolve every rail/card/fastener instance, or supply exhaustive visibility at each
second. Phase context must not be interpreted as an assertion about every frame.
`null` object/action/state fields mean unannotated, not absent or unknown truth.

Each task still needs an atomic-question check, object-ID mapping, exact-packet
labels, two prefix-supported protected claims and independently adjudicated
continuity/prefix answerability. A later distractor checkpoint is explicitly
unadjudicated. Some inherited UNKNOWN labels may change under a full prefix.

All cases are excluded from headline scoring. No Qwen request was run for this
review, and no graph-memory method was evaluated.
An incremental streaming treatment still needs an explicit prior-memory and
new-frame delivery policy, compared against these full-history references.

## Reproduce and check

From the repository root, using FFmpeg and Python with Pillow:

```bash
.venv-qwen3b/bin/python experiments/holoassist_20/guide_review_v4/prepare_media.py
python3 experiments/holoassist_20/guide_review_v4/build_review.py
python3 experiments/holoassist_20/guide_review_v4/build_review.py --check
```

The check validates all 20 source hashes and PTS maps, snapshot selection and
image hashes, dense-detail and legacy evidence hashes, unique IDs, graph
endpoints, causal packet membership, post-only attribution scheduling and null
gold labels. It also checks generated files against their source notes. It does
not validate the visual truth of an annotation.
