# ECHO: Evidence-Constrained Historical Operations

## Research hypothesis

Can a VLM that actively inspects raw visual evidence and requests a guarded
historical transaction outperform a VLM that repeatedly rewrites its entire
state conditioned on its own text? ECHO is a proposed inference-time system,
not a trained model or an established novel result.

Inspiration: Bagherieh et al., [On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892),
v4, sections 4A–4B and Figure 6. AMP1 exposes small primitives through which a
generalist model closes a sense/action/feedback loop. ECHO applies that design
principle to temporal visual reasoning rather than robot control. No AMP1
implementation, assets, movement tools or training are copied. We consulted
the HTML rendering; exact PDF page 14 was not accessible.

## Motivation from the existing findings

| Public diagnostic | Observed limitation | ECHO intervention |
|---|---|---|
| fixed_hypothesis/FINDINGS.md: printer | Correct joint output, incorrect self-conditioned output on identical final images; one exploratory pair, initial uncertainty gate failed | Isolated visual read without prior model beliefs |
| fixed_hypothesis/FINDINGS.md: camera | Both joint and update bound a recognized fact to wrong record | Capture-time candidate retrieval plus order-balanced visual correspondence, abstain if unresolved |
| evidence_revision_pilot/direct_revision/RESULTS.md | Corrected 2B pilot: recognition 4/6, static matching 2/6, visual update 0/6, oracle-ID update 1/6 | Separate read, bind, verify and write; no whole-state generation |
| Same pilot and public prototype decision | Perception and instruction-following failures are confounds | Unknown output, strict schema, inference budget and qualification gates |

These observations do not establish prevalence or a streaming-specific causal
mechanism. The prior invalidated feature-cache results must not be reused.

## Design

```mermaid
flowchart LR
  A[Arriving visual packet] --> B[Arrival-only evidence store]
  B --> C[Search eligible anchors]
  C --> D[Model planner or automatic policy]
  D --> E[Blind visual read]
  D --> F[Order-balanced visual binding]
  E --> G[Agreement receipt]
  F --> G
  G --> H{Version and evidence checks}
  H -->|Pass| I[Single-slot historical commit]
  H -->|Reject| D
  I --> J[State plus audit trace]
  D -->|Uncertain or budget exhausted| J
```

### SDK and environment

- ingest: immutable media-content digest, capture interval, arrival watermark.
- search: considers only arrived anchor packets whose supplied intervals overlap.
- inspect: isolated raw media interpretation, no prior generated state.
- inspect_region: active zoom on one arrived image using normalized bounds; the planner may request a region and verify it against a padded crop. Original media hashes and crop coordinates make the operation replayable. This is a candidate mitigation for small visual details, not a guarantee of perception.
- bind: compare incoming media against arrived anchors, reverse candidate order
  on the check; accept explicit unknown.
- verify: require binding and value agreement, mint a versioned receipt.
- commit: compare-and-swap; reject stale, duplicate or consumed evidence; write
  only the selected record. Unrelated slots cannot be overwritten by a transaction.
- state: read the flattened belief ledger. Trace records raw calls, rejection,
  duration, packet digests and before/after values.
- agentic_revise: model chooses search/inspect/inspect_region/verify/commit/finish via JSON.
  No arbitrary generated Python execution; the only exposed mutation is commit.
- evaluate: arrival-only delivery, final and target accuracy, non-target accuracy,
  coverage, last-arrival justified correction and collateral corruption, false non-target changes, call count, gate qualification. Expected answers stay evaluator-side.

A receipt is a consistency check, not a ground-truth certificate. Greedy repeated
reads may agree while wrong; same-model checks are not independent. Incorrect
binding among overlapping candidates and systematic perceptual hallucination
remain possible. The policy isolates collateral writes at the transaction level,
not human truth. Predeclared event IDs and anchor references are supplied in this
version; autonomous event discovery and natural replay classification are open.
The default policy is deliberately conservative and consumes up to five model
calls per attempted packet; abstentions can harm recall. Stronger models may
prefer the minimally assisted policy.

## Run

From the repository root:

```bash
pip install -e ".[dev,vlm]"
python -m pytest -q
python -m stream_eval.revision_harness --model Qwen/Qwen2-VL-2B-Instruct --device cpu --dtype float32 --output scratch/echo_pilot.json
# Optional model-directed tool loop:
python -m stream_eval.revision_harness --model Qwen/Qwen2-VL-2B-Instruct --policy agentic --budget 45 --output scratch/echo_agentic.json
```

The CLI uses the six existing controlled masked/full HoloAssist pairs; it is
not new natural-stream data. Both policies receive the same arriving images,
and the baseline receives accumulated images plus its previous output. Exact
capture-time matching is intentionally removed by overlapping the intervals
of both anchors. The intervention uses more model calls than baseline, so
this comparison is a feasibility diagnostic, not a matched-compute claim.
The traces preserve raw answers and expose cost. No model performance results
are asserted until a real run finishes. Local unit tests use test doubles.

## Research experiment to establish whether this is useful

1. Independently annotate and freeze natural replay/delayed-evidence episodes
   with original capture time, event identity, uncertainty and reveal semantics.
   Include repeated actions, withheld reveals, false matches and equal-time
   competing events. Split by source recording, never by adjacent frames.
2. Evaluate perception, joint correspondence, chronological memory and clean
   initial uncertainty before interpreting causal revision claims; report all
   episodes and the qualified subset separately. Gate labels must come from
   actual independent control trials, not hard-coded passes.
3. Compare raw history, structured memory without verification, read-only
   decomposition, timestamp-only binding, automatic ECHO, model-directed ECHO,
   and an oracle-binding ceiling. Randomize anchor order and target position.
4. Match inference/token/visual budgets via repeated baseline calls; vary
   budgets and model scale, and report accuracy–coverage–latency curves.
5. Primary estimand: paired episode exact-state success difference. Secondary:
   justified correction rate, wrong-event writes, collateral corruption,
   false-revision rate, abstention, call count and wall time. Bootstrap by
   source session, repeat across decoding seeds, report uncertainties.
6. Reject the hypothesis if improvement disappears with budget matching or
   if it is explained solely by ground-truth timestamp routing. Verify novelty
   through a separate literature survey before claiming priority.

## Status

Implemented prototype: SDK, evaluator, backend bridge, CLI, optional model
planner and deterministic regression tests. No new VLM training, independent
human labels, real-model runs, scientific performance improvement or novelty
claim is established by this commit.
