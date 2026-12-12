# Full-recording tracking and graph integration

All **12 recordings / 1,616 snapshots** have single-reviewer screened track logs: **343 object/component/group IDs and 179 action phases**. There are no pending source recordings. `status.json` lists source counts and hashes of annotations, builder and generated files. Groups do not imply known individual counts. Unobserved means occluded, outside view or unidentifiable; it does not establish absence.

Each source here has `object_registry.json`, `observations.jsonl`, `events.json` and `evidence_graph.json`. The main package's `videos/` directory contains full-source logs and graphs. Each `cases/*/evidence_graph.json` includes the entire source recording and its episode-specific claims. Case `annotation.json` and case observation logs retain excerpt scope for evaluation reproducibility.

Observation-to-object and observation-to-action edges ground tracks and events. Event-to-object edges identify participants. Claims link to their objects and timestamped supporting observations. Later exposures refine fixed historical claims, connect to exposing events, and preserve unrelated protected claims. Repeated openings and removals remain separate occurrences. HB09's source graph combines two claim episodes without merging their historical references.

Graph data is private evaluator material. Full-recording integration does not expand the model's excerpt inputs or disclose future evidence. Checkpoint support is validated against the checkpoint cutoff. Registry component/containment associations do not assert current attachment during handling. Similar parts remain provisional where direct continuity is broken.

Rebuild from repository root:

```sh
python3 experiments/holoassist_20/annotated_12_v5/build_full_tracking.py
python3 experiments/holoassist_20/annotated_12_v5/build.py
python3 experiments/holoassist_20/annotated_12_v5/build.py --check
python3 -m unittest discover -s experiments/holoassist_20/annotated_12_v5 -p 'test_*.py'
python3 experiments/holoassist_20/annotated_12_v5/evaluate.py --dry-run
```

Coverage validation checks all source captures and hashes, graph references and event/claim connectivity, states supported by observed objects, and causal claim support. Structural checks cannot certify semantic exhaustiveness. Small or overlapping background objects retain unresolved groups; no bounding boxes, segmentation or native-rate full-recording trajectories are claimed. The original 2,155-frame native continuity inspection is limited to the selected reveal transitions.

The **91 requests across seven evaluation conditions** are ready for a screened pilot. Independent blind-prefix and continuity review remain required for benchmark admission. No new model inference or evaluation scores are claimed.

The graph files in this directory are the tracking-only seed graphs used by the builder. The integrated A–E claim/evidence layers are in the main `videos/` and `cases/` graph exports. See [the layer audit](../ANNOTATION_LAYER_AUDIT.md) for remaining state/outcome review gaps.
