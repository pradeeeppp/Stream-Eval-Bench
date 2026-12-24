# Stream-Eval-Bench

Research prototype for evaluating historical-evidence updates in streaming video understanding. Intended research direction: CVPR. This repository does **not** establish a novel streaming-specific failure or contain a finished benchmark.

## ECHO: Evidence-Constrained Historical Operations

A proposed VLM inference-time harness for retrospective visual revision: arrival-only evidence access, blind perception, order-balanced event binding, versioned single-slot transactions, and a bounded model-directed tool loop.

- [Architecture, motivation, tool SDK and experimental plan](docs/RETROSPECTIVE_HARNESS.md)
- [Implementation](stream_eval/revision_harness/)
- [Regression tests](tests/test_revision_harness.py)

Run the controlled HoloAssist pilot using a local VLM:

```bash
pip install -e ".[dev,vlm]"
python -m stream_eval.revision_harness --model Qwen/Qwen2-VL-2B-Instruct --output scratch/echo_pilot.json
```

This is an engineering prototype, not evidence of improved real-model accuracy or established novelty.

## Streaming Agent Environment (`stream_eval`)

The repository includes a modular, extensible **Agent Environment** for running streaming video evaluation experiments.

### Key Architecture:
- **`StreamingEnvironment`**: Simulates live video streams step-by-step with arrival watermarking (`latest_capture_boundary`) and state memory management.
- **Schedules (`DeliverySchedule`)**:
  - `chronological`: Packets arrive strictly ordered by capture time ($t_1 \to t_2 \to \dots$).
  - `delayed`: Simulates out-of-order / network latency ($t_2 \to t_1$), isolating whether late-arriving past evidence causes historical updates without corrupting current state.
  - `together`: Batch control where all evidence arrives simultaneously.
  - `drop`: Simulates network packet loss.
- **Pluggable Agent Backends (`BaseStreamingAgent`)**:
  - `MockAgent`: Fast deterministic baselines (`oracle`, `recency_bias`, `no_revision`, `intermediate_error`).
  - `VLMStreamingAgent`: Connects to Gradio spaces (Qwen3-VL demo), local HuggingFace models (`Qwen2.5-VL`, `Qwen3-VL`), or OpenAI-compatible vision endpoints.
- **Evaluation Metrics (`StreamEvaluator`)**:
  - **Historical Update Accuracy**: Did late-arriving past evidence update unobserved fields to ground truth?
  - **Recency Preservation Rate**: Was latest capture-time state preserved when older footage arrived?
  - **Trajectory Fidelity**: Step-by-step state adherence across the entire episode.
  - **JSON Schema Adherence & Timing**.

### Quick Start:

```bash
# Install package
pip install -e .

# Run all conditions on the table assembly task with an oracle agent
stream-eval --usecase table_assembly_tray --condition all --agent mock-oracle

# Test a simulated failure mode (e.g. failure to revise history)
stream-eval --usecase table_assembly_tray --condition delayed --agent mock-no-revision

# Run multi-packet camera part detachment sequence
stream-eval --usecase camera_detachment --condition all --agent mock-oracle

# Run Python quickstart tutorial
python examples/quickstart_experiment.py
```

## Start here

| Document | Purpose |
|---|---|
| [CURRENT_STATE.md](CURRENT_STATE.md) | Canonical handoff: work completed, results, limitations and next steps |
| [RESEARCH_QUESTIONS.md](RESEARCH_QUESTIONS.md) | Active questions and evidence required to answer them |
| [Dataset expansion](docs/DATASET_EXPANSION.md) | Candidate sources, admission gates, controls and collection stages |
| [Experiment index](experiments/README.md) | Completed, historical, inconclusive and mock work |
| [Failure taxonomy](experiments/holoassist_20/belief_revision_v1/taxonomy/README.md) | Exclusive outcome rules, all-video assignments and research gaps |
| [New evaluation tasks](experiments/holoassist_20/task_suite_v1/README.md) | Five tasks per video, with prompts, eligibility, evidence manifests and evaluator rubrics |
| [Natural historical-context tasks](experiments/holoassist_20/context_revision_v2/README.md) | Reference-aligned re-screening: 93 annotations, with 14 natural-reveal candidates and explicit controls |
| [Annotation-guide review of the 20 videos](experiments/holoassist_20/guide_review_v4/README.md) | Full 1 Hz screen: 12 videos to pursue, five controls, three deferred; 95 task drafts, with guide-completion gaps explicit |
| [Annotated 12-video pilot](experiments/holoassist_20/annotated_12_v5/README.md) | 12 fully tracked recordings, 1,616 snapshots, 13 evaluation episodes, 26 protected facts and 91 prepared requests; screened labels, independent admission pending |

## Current measured result

The archived HoloAssist experiment contains **100 actual Qwen2.5-VL-3B requests
across 20 recordings**, with exact inputs, raw outputs and a pinned checkpoint.
Seventeen targets are provisionally scored; three require adjudication. This is
a sampled two-packet diagnostic with prior-response memory, not a completed
natural-event-revision benchmark. Gold evidence graphs were used offline and
were not supplied as model memory.

Read the [results](experiments/holoassist_20/belief_revision_v1/RESULTS.md),
[failure-analysis PDF](output/pdf/HOLOASSIST_20_FAILURE_ANALYSIS_EN.pdf),
[protocol](experiments/holoassist_20/belief_revision_v1/README.md), and
[exact-input data instructions](experiments/holoassist_20/data/README.md).
For a new measured GPU run, use the separate
[CUDA rerun procedure](experiments/holoassist_20/belief_revision_v1/CUDA_RERUN.md).

Four older files named for Qwen 7B/72B contain mock-oracle outputs. Their
[provenance correction](experiments/qwen_benchmarks/README.md) explains why they
are not model measurements. No novelty or streaming-specific failure mechanism
has been established by the current pilots.

## Repository map

| Location | Role |
|---|---|
| `stream_eval/` | Generic streaming schedule/agent environment and legacy use cases |
| `tests/` | Environment and benchmark-provenance checks |
| `experiments/holoassist_20/belief_revision_v1/` | Frozen local run, reports, taxonomy, audits and fresh-run tools |
| `experiments/` | Other experiments, each with its own scope and provenance |
| `datasets/` | New-episode template and candidate-record conventions |
| `docs/` | Dataset admission and historical planning records |
| `scripts/legacy/` | Older root utilities retained for historical work |
| `output/pdf/` | Shareable report artifacts |

The older root research filenames for the synthesis, decision and literature
plan remain as links to [historical snapshots](docs/history/README.md).
Source recordings, model caches, environments and scratch/recovery files stay
outside the normal tracked work. The exact evaluated input bundle and legacy
25-video assets are intentional tracked data; their reports specify the scope.

## Verify saved work without model inference

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m unittest discover -s experiments/holoassist_20/belief_revision_v1 -p 'test_*.py'
python3 -m unittest discover -s experiments/holoassist_20/belief_revision_v1/taxonomy -p 'test_*.py'
python3 -m unittest discover -s experiments/holoassist_20/task_suite_v1 -p 'test_*.py'
python3 -m unittest discover -s experiments/holoassist_20/context_revision_v2 -p 'test_*.py'
python3 experiments/holoassist_20/belief_revision_v1/audit.py
```

The audit defaults to committed artifacts; media checks require restored inputs.
See the experiment README for input/source verification and deterministic report
regeneration. Preserve frozen outputs and put every new run in a new directory.

## Generic environment smoke check

```sh
python3 -m pip install -e .
stream-eval --usecase table_assembly_tray --condition all --agent mock-oracle
```

This exercises software with known mock answers. It measures no model ability.
The generic Qwen runner requires explicit `--backend` selection; mock reports
identify the real agent, use `model_name=null` and default to an ignored mock-run
directory. Its legacy aggregate metrics are not the canonical 20-video scorer.

See [third-party provenance](THIRD_PARTY.md) and the experiment-specific data
notices. Original project code is MIT; dataset/model/reference materials retain
their own terms.
