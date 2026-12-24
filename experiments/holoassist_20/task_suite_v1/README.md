# Twenty-video evaluation task suite v1

Machine-readable annotations, tasks and graph exports are included in Git alongside their builders. See [rebuild instructions](../../../docs/ANNOTATION_REBUILD.md).


For the user's later-evidence/hidden-context selection requirement, use the newer
[natural-context annotation design](../context_revision_v2/README.md). It re-screens
all twenty sources against the supplied HD-EPIC annotation pattern. This v1 suite
remains a controlled diagnostic design; its 100 task instances are not 100 natural
historical-reveal episodes.

Created 5 November 2026 from the frozen HoloAssist endpoints, reviewed evidence
graphs and [failure taxonomy](../belief_revision_v1/taxonomy/README.md).
**100 task specifications: five per sample. No new model evaluations have run.**

Read [TASKS.md](TASKS.md) for every sample's questions, exact capture times,
packet schedule, proposed answers and boundaries. [tasks.json](tasks.json) is the
machine-readable design; [gold.json](gold.json) contains evaluator-only labels
and graph references. The design preserves the archived experiment unchanged.

## What the five tasks measure

| Task | Intervention and question | Connection to the findings | Scoring unit |
|---|---|---|---|
| T1: atomic endpoints | Query A alone and B alone in fresh contexts, one claim each. Is the visible condition yes, no or unresolved at this time? | Controls duplicate/moving temporal slots and tests visual-state extraction before attributing sequential failure to updating | One claim per independent endpoint probe; two probes per task |
| T2: delayed historical evidence | Receive B, then A. Resolve A if possible while preserving B's value and evidence | Separates historical unknown-to-known resolution from the observed loss of recent citations; HA06/HA08/HB06 instead test uncertainty maintenance | Fixed historical and recent claims across two requests |
| T3: chronological preservation | Receive A, then B. Keep A at its original time while filling B's separate slot | Addresses known past withdrawal and inappropriate certainty; the later physical state cannot overwrite the earlier claim | Fixed claims across two requests, with conditional preservation |
| T4: target/criterion contrast | Compare sample-specific anchors: cap/lens, LEDs/LCD, grasp/clearance, drawer/toner cover, whole/relative motion, or unresolved board identity | Expands criterion and component attribution beyond simply producing A/B citations | Evidence selection plus a manually reviewed distinction |
| T5: selective retention | Receive a later observation, then older target evidence. Maintain a past claim, another observation claim and an unsupported stronger inference separately | Tests selective changes to a small ledger and restraint about security, flow, identity, counts or function | Three fixed claims across two requests |

These are distinct tasks on shared recordings, not 100 independent videos or
100 independent events. T1 is a control rather than a revision task. T2 revises
knowledge of a fixed capture-time state; it does not replay or change the event.
T3 tests forward preservation. T4 is a supplied-reference attribution/criterion
diagnostic, not validated natural replay discovery. T5 includes both state changes
and stable controls; its protected observation is **not certified to be an
unrelated event**. Full unrelated-fact and concurrent live-state coverage still
needs independently annotated episodes.

## Eligibility before collecting more results

| Status | Tasks | What is usable now |
|---|---|---|
| `provisional_existing_labels` | 51: T1–T3 for 17 samples | Prompt compilation and provisional scoring using the frozen, single-reviewer endpoints; 102 requests per baseline trial |
| `blocked_legacy_target` | 9: T1–T3 for HA05/HA09/HA10 | No correctness labels or metrics. Explicit ungraded exploration only |
| `candidate_extension` | 40: T4–T5 for all 20 | Concrete questions, anchor hashes and proposed rubrics; inspect exact task inputs and independently adjudicate before quantitative scoring |

All 100 tasks exist. The distinction is qualification, not missing task content.
All 20 sources remain in the suite, including successful cases. No source was
selected or excluded because of the new task's model performance.

HA05's extensions specify the **washer bin** and distinguish the screw bin.
HA09 uses the **visually ringed face**, without assuming an underside definition.
HA10's T4 rejects unsupported basket-relative motion, while T5 explicitly proposes
**whole-cart reorientation** as a different task. These are candidate versions;
they do not silently relabel the three excluded legacy tasks.

For T4/T5, graph descriptions are proposed annotation evidence, not newly
independent labels. A point-image view may not settle a dynamic reach, board
identity or a threshold distinction. The exact chosen inputs must be reviewed;
add a validated multi-frame packet in a new version if needed. Adjudicators may
change a proposed answer, keep it unknown, or reject the task. Record reviewer
disagreement and reasons. Do not promote a candidate merely because it matches
the desired model failure.

## Files and model/evaluator boundary

- `curation.json`: authored per-video contrasts, anchor choices, protected claims,
  unsupported inferences and task-repair notes. Evaluator/design material.
- `build_suite.py`: deterministic generator; checks original graph identities,
  records source hashes and freezes additional anchor JPEG hashes.
- `tasks.json`: schedules, fixed claims and image manifests. This is a complete
  design containing future packet metadata; **do not send the whole file or a
  whole task entry to the model**.
- `task_protocol.py`: compiles only the current step's question, target claims,
  received packet IDs, images and exact prior raw response. It never reads gold.
- `gold.json` and `TASKS.md`: answers, evaluator-only observation descriptions,
  qualification and provenance. Never model inputs.
- `score_tasks.py`: provisional T1–T3 scorer; refuses quantitative candidate or
  excluded-task scoring. T4 requires manual distinction assessment even after
  evidence-selection scoring becomes eligible.
- `test_task_suite.py`: causality-of-input, eligibility, uncertainty, preservation,
  citation, provenance and deterministic-generation checks.

## Run contract

Each request starts a fresh context. Attach the actual images named in the
compiled request; paths and a textual JSON request alone are not video input.
T1's two probes are independent. T2/T3/T5's second request receives only its new
images and the exact preceding raw response. Prior images and hidden state are
not retained in this baseline. Save full prompts, raw outputs, hashes, image order,
preprocessing, model/checkpoint/device configuration, durations and service errors.
Never substitute evaluator answers for the previous model response in this mode.

Claims have stable IDs, predicates and capture timestamps. There is no moving
`latest` slot and no duplicate alias of a claim within one request. Target times
and packet identities are supplied, so correct citations measure compliance with
that association contract rather than discovery of an unlabelled event link.
Opaque packet names alternate against capture order across sources; this is a
name-bias precaution, not a completed within-source counterbalancing experiment.

The common response is:

```json
{
  "claims": {
    "<requested_claim_id>": {
      "value": "yes | no | unknown",
      "basis_packets": ["<received_packet_id>"],
      "uncertainty_reason": "none | not_received | inconclusive"
    }
  }
}
```

The displayed alternatives describe the schema; a real response selects one
value per field. A received but inconclusive target cites its inspected packet;
an unseen target is unknown/not_received with an empty basis. This is an explicit
new contract, different from the archived four-field response. Its scores must
not be pooled with the old run. A reported reason is an output, not verified
calibration or internal reasoning.

T4 instead returns `selected_packet_ids` and a short `distinction`. Select images
that establish the specified criterion, not every image containing the object.
No selection can be correct when the requested relative-motion criterion lacks
support. Selection alone cannot certify same-occurrence identity. Score the
required distinction for supported statements and remaining uncertainty; reject
unsupported first-occurrence, identity or whole-video absence claims.

## Prepare requests and score collected outputs

From the repository root, without model weights or paid API calls:

```sh
python3 experiments/holoassist_20/task_suite_v1/build_suite.py --check
python3 -m unittest discover -s experiments/holoassist_20/task_suite_v1 -p 'test_*.py'
python3 experiments/holoassist_20/task_suite_v1/task_protocol.py --task HA01-T2 --step recent_first --verify-media
```

Pass that request through a model adapter, save its raw text in a file, then
compile the next step with the same task ID:

```sh
python3 experiments/holoassist_20/task_suite_v1/task_protocol.py --task HA01-T2 --step older_arrives --previous-response-file /tmp/ha01-t2-recent-first.txt --verify-media
```

The compiler emits a request description and does **not** call a model. Compiling
a candidate requires `--allow-candidate` and marks the request exploratory and
ungraded. This flag does not make the scorer accept its labels.

For scoring, write one JSON record with `task_id` and `responses`, where responses
maps every exact step ID to its raw response string. Then run:

```sh
python3 experiments/holoassist_20/task_suite_v1/score_tasks.py /path/to/new-task-record.json
```

Create new run directories; do not write into the archived `responses/`. Keep the
task IDs and suite/source hashes with each new result. The compiler checks that a
sequential step has memory, but an execution adapter must additionally verify
that the memory bytes come from this task's actual preceding response. The small
scorer checks output contracts; it cannot authenticate inference provenance.

T1–T3 images are the archived exact-input bundle described in
[the data instructions](../data/README.md). T4–T5 additionally refer to the ignored
review-anchor JPEGs under `full_review/batch_v1/`. Their recorded hashes are
manifested here, but those JPEGs are **not in the old transfer bundle**. Supply
and hash-check those exact images or version a newly extracted packet after
review. Do not silently substitute nearest frames, point images for video, or
different encodings. `--verify-media` fails on absent or changed inputs.
On a clean checkout the generator can reuse saved anchor identities without
claiming those local media bytes have been verified.

## Report outcomes without conflating them

For T1–T3 report schema validity, state correctness, packet basis and uncertainty
reason separately. An exact packet match is not independent visual entailment.
The scorer's value-plus-basis result remains an expressed-output metric.
Do not add these facets into a count of independent failures.

For T2, a clean value-and-basis resolution requires an appropriate missing-evidence
prefix and a correct supported final known value. There are 14 such existing
opportunities; the three unsettled A labels are uncertainty-maintenance cases.
For T2/T3, value preservation is conditional on an initially correct value.
Basis preservation additionally requires an initially correct basis. Wrong
priors are recovery opportunities, not forgetting failures. Missing requests and
invalid output schemas are recorded separately from the semantic facets.

T4's explanation rubric is a separate manual assessment. For T5, jointly inspect
which claims changed, whether the protected claim and its basis survived, and
whether an unsupported inference remained appropriately unresolved. Its positive
historical/protected labels are deliberately still **candidate** labels; this
extension is not a balanced benchmark or a replacement for new negative events.

Before scaling or claiming mechanisms:

1. Independently adjudicate the exact visible inputs and explicit claim scope.
2. Add real unchanged-negative, unchanged-positive and positive-to-negative cases,
   matched predicates and no-video/constant/schedule baselines. Existing A/B labels
   remain 14 no-to-yes and three unknown-to-yes; these tasks do not remove that bias.
3. Compare T1 with sequential tasks before attributing failures to revision.
4. Add predicted versus oracle-already-seen memory, retained-image history and
   matched-fact ledger/graph conditions as separately labelled interventions.
   A deliberately wrong seeded prior can test correction, but is an artificial
   diagnostic condition, not a genuine model-generated prior or headline result.
5. Use model-generated memory for end-to-end comparisons; keep the reviewed gold
   graph evaluator-only. Compare graph and flat ledgers at matched information
   and budgets before claiming a graph benefit.

Split by recording/session and keep all task and prompt variants together. The
source SHA in each task is a minimum grouping key, not proof that near-duplicate
sessions, participants or related sources have been separated. Report paired,
source-level differences and explicit denominators rather than treating repeated
tasks on the same footage as independent examples.
