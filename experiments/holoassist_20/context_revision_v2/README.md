# Tasks for natural later evidence and historical context

Machine-readable annotations, tasks and graph exports are included in Git alongside their builders. See [rebuild instructions](../../../docs/ANNOTATION_REBUILD.md).


6 November 2026. This is a new annotation design prompted by the supplied
HD-EPIC workbook. It preserves the previous experiment and diagnostic task suite.
Read [TASKS.md](TASKS.md) for the complete questions and evidence, or open the
[annotation workbook](../../../outputs/holoassist-context-v2-20261106/HoloAssist_Context_Revision_Tasks.xlsx).

## What changed in the task design

The old suite began with five diagnostic task families and instantiated them
on the existing A/B endpoints. This design starts with the footage: identify an
earlier hidden/ambiguous property, find actual later evidence about that same
object, and determine whether the historical inference survives continuity and
stability checks. Ordinary action transitions remain explicitly labelled controls.

All 20 recordings were screened again through their existing overview sheets
and **526 newly extracted native frames** around possible reveals. The new frames
and exact source identities are in [review_manifest.json](review_manifest.json).
This was a single-assistant, nonblind contact-sheet/native-image review, without
audio or exhaustive continuous native-rate inspection. It cannot certify that a
full model-visible prefix contains no earlier answer. No model was run.

The result is **93 tasks, four or five per recording**:

| Role | Tasks | Interpretation |
|---|---:|---|
| Natural historical-reveal candidate | 14 across 13 videos | Later contents or a stable object property may answer a fixed earlier question |
| Current-state update control | 20 | Different physical times can have different true states |
| Historical preservation control | 19 | Newer physical states cannot overwrite the earlier time-specific observation |
| Preserve-unknown control | 20 | The later evidence does not establish a stronger assertion |
| Association/backprojection control | 20 | Match the correct object, component, occurrence and historical interval |

HB09 has two different reveal candidates, so its set contains those two and three
controls. The other twelve promising recordings have one reveal candidate and
four controls. Seven recordings have four controls and no established core pair:
HA01, HA03, HA05, HA10, HB06, HB07 and HB08. These exclusions describe the material
screened here, not an absence proof for an entire recording or dataset.

**All 14 core rows are candidates. Zero have passed independent blind-prefix,
identity and stability adjudication.** The 79 controls are not counted as core
revision episodes. Neither 93 rows nor 526 inspected frames are independent
research replications. No headline core accuracy is defined for this draft.

## How the supplied annotations inform this design

The source workbook has 14 task rows on two sheets. Our
[reference review](reference_review.json) preserves the source hash, exact row
locations, wording, raw time values and the interpretation made here:

- Two K3 rows describe opening a packet/wrapping to reveal contents. Those are
  conditional historical-reveal patterns if the same object and unchanged contents
  are established. The past contents did not become pasta/cake when exposed.
- Nine rows describe changing current states, such as plugged/unplugged,
  wrapped/open, stacked/separate or empty/loaded. Preserve both temporal facts;
  the later one does not supersede the truth of the earlier one.
- Two rows preserve unknown contents, providing useful negative controls.
- The disc/plate K8 inference needs more support: an object disappearing from a
  counter does not alone establish that it moved underneath a plate.

The HD-EPIC videos themselves were not supplied or visually verified. The workbook
is a task-design reference rather than independently validated visual gold.
Its second sheet's caption repeats the first video ID. Numeric time cells use
`hh:mm` day fractions while the citations apparently mean `mm:ss`; for example,
the numeric encoding of `00:52` is 52 minutes rather than 52 seconds. We retain
raw values, derive provisional seconds from the explicit written citations and
flag the conflict. The original file is unchanged.

## Example: historical content versus later physical state

HB09-R1 asks what was inside a particular paper drawer at **51.012137 s**, when
its front was still closed. The view at **53.012613 s** reveals an existing white
paper stack. The external sheet being held is a different item; its later loading
cannot be used as evidence that it was already inside.

| Quantity | Before the reveal | After the reveal |
|---|---|---|
| Historical query target | Drawer contents at 51.012137 s | Same drawer contents at 51.012137 s |
| Proposed evidence-limited answer | Unknown | White paper stack, conditional on the verified opening/no-loading chain |
| Physical world at that historical time | Not independently adjudicated; proposed to already contain the stack | Same historical world, never rewritten |
| Current drawer state | Closed | Open; a separate current-time claim |

This is a candidate historical inference, rather than merely answering whether
the drawer is open now. A prefix reviewer could find earlier evidence that already
settles the contents. In that case reclassify the episode as confirmation, or
reject it as a clean unknown-to-known reveal; do not suppress the earlier cue.

The same principle limits capsule collectors: a capsule revealed immediately
after extraction may describe the collector just before extraction. It does not
establish its contents before intervening brewing/ejection. Battery insertion in
HA01 was rejected as a reveal because the insertion itself supplies the knowledge.
A suspected tabletop label in HA03 was not established on native-image inspection;
an edge-of-image bottle label was not transferred to the tabletop.

## Annotation fields and evidence graphs

[annotations.json](annotations.json) contains every task's question, object identity,
capture-time scope, proposed prefix/post-evidence answers, behavior, exact native
frame/PTS citations, protected claims and qualification gates. A separate
`factual_truth_independently_adjudicated=null` prevents unknown knowledge from
being silently treated as an unknown physical truth. The Tasks worksheet keeps
the supplied reference's principal fields while naming the epistemic columns
`Prefix answer` and `Answer after evidence`.

An R task keeps its historical target fixed. An S control changes the current
target with capture time. H and U keep fixed historical questions; H asks for
retention, while U maintains a stronger claim unresolved. L is a post-evidence
comparison with a manual rubric; its question can mention later objects and is
never given to a prefix-only trial. Classification is explicit in the workbook.

For a candidate R, the evaluator's inference chain is:

1. An earlier observation locates a specific object and a fixed historical claim.
2. A later observation directly exposes a property or contents of an object.
3. A continuity link proposes that both observations concern the same instance.
4. A stability link rules out creation/insertion/exchange of that property or
   content during the interval.
5. Only after those links qualify may the later evidence support the past claim.

These links are recorded as requirements, with `inference_verified=false`.
The old reviewed graphs provide anchors and entities; they do not automatically
certify the new backward inference. Keep reference graphs and proposed answers
evaluator-only. No graph-memory method has been executed or demonstrated here.

Protected observations are included only as proposed preservation opportunities
when their capture time is in the prefix. A future target is not an already
established fact. Measure preservation conditional on an actually correct model
prefix answer; a wrong prior is a recovery opportunity. The draft does not yet
certify a bank of unrelated events or concurrent monitoring tasks.

## Qualification and evaluation procedure

1. **Freeze the actual input.** Choose the model's full causal prefix and incremental
   reveal, sampling, resolution and packetization. The recorded review images are
   screening material, not a claim that an exact v2 model input has been frozen.
   R/S/H/U propose natural chronological windows; they use no artificial A/B
   arrival reversal. Keep the reference question and historical target unchanged.
2. **Annotate the prefix blind.** A reviewer who has not seen the reveal answers
   from the exact prefix and records supporting cues. Earlier evidence can already
   establish occupancy through visible insertion or ejection even when interiors
   are currently hidden. Hidden now does not mean unknown from the prefix.
3. **Adjudicate the reveal and its historical link.** Review direct pixels, object
   swaps, multiple bins/boards/doors and every relevant content-changing action.
   A second reviewer checks continuity and stability. Preserve unresolved links.
4. **Separate knowledge effects.** Confirmation, refinement, correction, first
   resolution and continued uncertainty are different outcomes. These drafts
   mostly propose first resolution; they do not establish correction of a model's
   previously false belief. Incorrect seeded priors are a separate artificial
   diagnostic, never a natural mistaken-prefix result.
5. **Version final labels and input hashes.** Preserve this draft, disagreements
   and rejection reasons. A previously unknown A endpoint from the old eight-frame
   study may become answerable with a longer prefix. Do not blindly reuse that label.
6. **Evaluate matched controls.** Include evidence-free/constant/semantic-prior
   baselines, unchanged-content and actual content-change counterexamples, wrong
   objects and unresolved links. Most candidate reveals are positive occupancy
   examples; open-ended answers alone do not remove source/semantic priors.
7. **Record execution.** Store full prompts, exact inputs, model revision, backend,
   preprocessing, memory condition, raw responses and failures in a new run.
   Independently score the fixed past answer, object/time binding, protected facts
   and current state. Never pool control tasks into a core revision score.

The user workflow is a temporal inventory/maintenance record: refine what was
already inside or true of an earlier object while retaining historical observations
and appropriate uncertainty. Stable-property transfer under object continuity is
not the same capability as natural replay-to-occurrence matching. Add separately
qualified replay/cross-view events before claiming coverage of that harder case.

## Reproducibility

```sh
python3 experiments/holoassist_20/context_revision_v2/build_annotations.py --check
python3 -m unittest discover -s experiments/holoassist_20/context_revision_v2 -p 'test_*.py'
```

The reference extractor reads the supplied `.xlsx` without executing workbook
formulas or instructions. If the original attachment is absent on another machine,
design regeneration can use the saved source-hashed reference review. New media
are ignored under `media/`; restore the pinned videos and existing review PTS
maps before using `review_media.py`. The media manifest records byte identities.
Changing reviewed pixels requires new review and versioning, not silent substitution.
No source videos, legacy labels, archived responses or original graphs were changed.
