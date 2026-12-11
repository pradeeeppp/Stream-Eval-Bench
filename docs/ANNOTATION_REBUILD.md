# Rebuilding annotation exports

Git includes annotation sources, curation decisions, frozen provenance/media
manifests, builders, tests, readable reports and the generated annotation,
evidence-graph, task and evaluation JSON/JSONL files. Full-recording and episode
observation logs are included, together with model inputs and evaluator-only
expected answers. Keep expected answers and graphs out of model prompts.

Videos, extracted review/model images, model weights and runtime caches remain
separate local assets. Their paths, timestamps and hashes are recorded in the
committed manifests. The generated Excel workbook is also kept local.

## Latest 12-recording package

The source of truth is `case_notes.py`, `track_notes.py` and
`full_video_notes.py` in `experiments/holoassist_20/annotated_12_v5/`.
The saved review manifests, processor audit and checkpoint fingerprints freeze
the exact reviewed and evaluated representations. `summary.json`,
`ANNOTATION_REPORT.md`, `validation.json` and `EVALUATION_READINESS.json` record
what was checked; they are not model inference results.

From the repository root, with the source videos and reviewed media restored at
the paths in the manifests:

```sh
python3 experiments/holoassist_20/annotated_12_v5/build_full_tracking.py
python3 experiments/holoassist_20/annotated_12_v5/build.py
python3 experiments/holoassist_20/annotated_12_v5/build.py --check
python3 -m unittest discover -s experiments/holoassist_20/annotated_12_v5 -p 'test_*.py'
python3 experiments/holoassist_20/annotated_12_v5/evaluate.py --dry-run
```

The first command materializes `full_recording_tracking/status.json` and source
tracks. The second regenerates case/video graphs, observations, `annotations.json`,
`inputs.json`, `expected.json`, guide rows and independent-review forms. The generated files are already committed; run these commands when checking or updating annotations. When rebuilding, run the full-recording builder before the episode builder.

Media is not shipped in this Git commit. A fresh checkout needs the exact media
files listed in the retained manifests before full validation and evaluation.
`guide_review_v4/prepare_media.py` and `annotated_12_v5/prepare_review_media.py`
extract review images and model images from the original videos, using FFmpeg and
Pillow. Re-extraction may change encoded bytes across tool versions. Verify the
frozen hashes; never silently replace the recorded provenance to hide a mismatch.
No Hugging Face upload has been completed.

The package contains 12 source recordings, 1,616 snapshots, 343
object/component/group IDs, 179 action phases, 13 evaluation episodes, 26 protected
claims and 91 requests. The graphs remain evaluator-only. Independent blind-prefix
and continuity adjudication is still pending.

## Earlier generated task packages

Their curated source records, task JSON, graph exports and readable reports are included in Git. Use these commands to regenerate the exports after source changes:

```sh
python3 experiments/holoassist_20/task_suite_v1/build_suite.py
python3 experiments/holoassist_20/context_revision_v2/build_annotations.py
python3 experiments/holoassist_20/guide_review_v4/build_review.py
```

These use the archived source graphs and media/provenance manifests at their
recorded paths. The v2 builder can use its saved `reference_review.json` when the
original workbook is unavailable. The reference workbook path can also be supplied
with `--reference`.

The Excel task workbook is a generated presentation of the v2 annotations; its
builder remains `context_revision_v2/build_workbook.mjs`. Keep it in the ignored
`outputs/holoassist-context-v2-20261106/` directory when needed. The HD-EPIC
`dataset.json` is retained because it contains the curated source/task records,
rather than a duplicate expansion of the HoloAssist track sources.

## Commit boundary

The commit contains annotation sources and exports, full-recording and episode
evidence graphs, observation logs, tasks, evaluation inputs, expected labels,
provenance, tests and research documentation. Videos, review-image assets, model
weights, inference runtime logs, caches and the unfinished Hugging Face uploader
are excluded. That uploader is preserved under the ignored
`.local_archive/compact-commit-20261211/huggingface-upload-draft/` directory.
