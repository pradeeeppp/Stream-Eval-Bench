# Annotation-layer audit for 12 recordings

Single-reviewer annotations combine screened claim evidence and sampled phase review. All 1,616 source samples and 13 fixed evaluation episodes remain unchanged.

| Layer | Already present | Added | Remaining gap |
|---|---|---|---|
| A: sufficiency | YES/NO/UNKNOWN checkpoint answers and support lists | 195 explicit checkpoint/claim assessments: 142 sufficient, 53 conservatively insufficient | Ambiguous and contradictory categories require independently reviewed alternatives/conflicting evidence; none fabricated |
| B: physical states | Sparse directly observed state labels | Before/after records for all 179 phases, linked to boundary observations | 31 phases have structured pairs including 19 original pairs. Other notes describe context or visibility only |
| C: relevance/dependency | Observation-to-claim support and preservation edges | Explicit proposition-polarity relations, scoped exclusions and all-of continuity/reference dependencies | Unlinked observations remain unassessed; no blanket irrelevant label |
| D: errors/recovery | Aggregate correctness/preservation counts | Claim-level error traces, verified unhinted-correction checks and evaluator trace graphs | Actual model responses required; no new inference performed |
| E: outcomes | Action-phase descriptions | Sampled goals, unresolved outcomes and non-action phases | No functional success inferred |

## Per-recording coverage

| Recording | Phases | Complete boundary pairs | Supported goals | Unresolved | No goal |
|---|---:|---:|---:|---:|---:|
| HA02 | 11 | 7 | 7 | 2 | 2 |
| HA03 | 12 | 1 | 4 | 6 | 2 |
| HA04 | 19 | 1 | 6 | 6 | 7 |
| HA06 | 15 | 2 | 5 | 8 | 2 |
| HA07 | 18 | 4 | 6 | 10 | 2 |
| HB01 | 17 | 2 | 6 | 7 | 4 |
| HB02 | 15 | 3 | 6 | 8 | 1 |
| HB03 | 12 | 1 | 4 | 6 | 2 |
| HB04 | 19 | 1 | 6 | 11 | 2 |
| HB05 | 13 | 3 | 4 | 6 | 3 |
| HB06 | 13 | 1 | 5 | 6 | 2 |
| HB09 | 15 | 5 | 7 | 5 | 3 |

## Definitions and interpretation

Sufficiency applies to one literal claim at one checkpoint. UNKNOWN alone cannot distinguish ambiguity from insufficient coverage. A NO answer contradicts the literal proposition; this is different from contradictory evidence about that proposition. A later physical state is not evidence that the protected past was different.

Coverage edges mark reviewed frames without asserting individual relevance. Each exclusion is scoped to the separate context fact. Historical dependencies include the sampled interval from the earlier anchor to the reveal.

Boundary states use only immediately adjacent sampled captures. Missing recorded state values are annotation gaps, not proof that the video itself is unobservable. Only changed values of the same object/predicate are recorded as observed attribute changes; causation is not inferred from adjacency.

Unobservable applies only to the supplied captures. A visible milestone may occur mid-phase or at the adjacent endpoint. Null reversal means unchecked. Reopening a previously closed door can reverse its state goal while leaving the earlier closure successful. Compound phases are not decomposed into invented atomic outcomes.

Recovery requires an observed wrong answer, a later correction opportunity and an actual answer revision. Correct UNKNOWN-to-known completion, changing current states, unchanged predictions becoming gold-correct, missing responses and malformed responses are not counted as historical error correction. Independence is asserted only after the scorer verifies the unhinted prompt/prior-response chain. A correction after evidence does not establish that the model used the correct evidence.

## Evaluation use

The original 91 requests and expected answers are unchanged. Baseline scoring now emits error_recovery.json and model_trace_graph.json and stratifies answers by evidence sufficiency. Optional atomic A/B/C/E probes and their private labels are in annotation_layer_inputs.json and annotation_layer_expected.json. Layer D uses actual baseline response trajectories. The optional probes have a JSON scorer but no model execution adapter; their source-resolution inputs are explicitly separate from the 448x252 baseline. E contains successes and unresolved goals and is not a balanced success/failure benchmark.

Use layer_probes.py --predictions PATH --output PATH to score an external prediction file with inputs_sha256 and a predictions map from task ID to string. Do not show annotation_layer_expected.json or oracle graphs to the model. Independent benchmark admission remains pending.
