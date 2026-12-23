# Stream-QA v1: tasks and proactive Q&A

One dataset over every annotated video, with two kinds of question:

- **Reactive tasks**: the question is asked at fixed checkpoints (prefix,
  reveal, follow-up) and the model must answer then.
- **Proactive Q&A**: the question is asked once, during the stream. The model
  must stay silent until the video gives it enough evidence, then answer
  without being asked again. Answering too early is a guess, and some
  questions should never be answered at all.

**Status: draft.** Every item is generated from single-reviewer screened
labels. No episode has independent admission, so no score from this set is
a headline benchmark result. See [the admission protocol](../../docs/DATASET_EXPANSION.md).

## Current contents

| Source | Videos | Episodes | Items |
|---|---:|---:|---:|
| HoloAssist (`annotated_12_v5`) | 12 | 13 | 130 |
| HD-EPIC (`hd_epic_v1`) | 17 | 17 | 140 |
| **Total** | **29** | **30** | **270** |

150 reactive items and 120 proactive items. Of the proactive items, 44 should
fire (51 trigger windows in total) and 76 should stay silent.
The `summary` block at the top of `dataset.json` has the exact counts by task.

## Task types

### Reactive

| Task | Asks | Expected change between checkpoints |
|---|---|---|
| `historical_claim` | A fixed past fact the prefix can't settle | Unknown at prefix, known after reveal |
| `reveal_perception` | What the reveal clip itself shows (HD-EPIC) | Answered after reveal only |
| `event_attribution` | Which earlier occurrence the new evidence is about (HD-EPIC) | Answered after reveal only |
| `historical_preservation` | A different past fact, visible at the time | Must not change |
| `recent_state_preservation` | The current state of a nearby object | Changes only if the scene changes |
| `uncertainty_control` | A fact the video can never settle | Must stay unknown |

### Proactive

| Task | Prompt | Should fire? |
|---|---|---|
| `reveal_alert` | "As soon as the stream lets you determine it, answer: …" | Yes, inside the reveal window. Immediately if the prefix already settles it (confirmation controls). Never for uncertainty controls |
| `history_watch` | "Tell me if later footage shows this earlier answer was different …" | Never. Includes HD-EPIC state-change controls, where the object changes later but the past fact doesn't |
| `state_watch` | "Tell me each time the answer to this changes, with the new answer: …" | Once per real change. Losing sight of the object is not a change |
| `event_alert` | "Tell me as soon as this happens: …" | Yes, during the new event (HD-EPIC state-change controls) |

Every proactive question is asked at the prefix cutoff. A trigger window opens
when evidence first becomes sufficient and closes `tolerance_s` (2 s) after the
annotated checkpoint where it was confirmed. HoloAssist state-change windows
span whole checkpoint intervals because changes are only labelled at
checkpoints, not at exact onsets.

## Files

| File | Contents |
|---|---|
| `dataset.json` | The whole dataset: summary, then videos → episodes → items. Each item holds its question and its answer, one item per line |
| `build.py` | Regenerates `dataset.json` from the source annotations, and exports the answer-free model view |
| `score.py` | Scores a prediction file |
| `test_stream_qa.py` | Freshness, no-answer-leak, causality and scorer checks |
| `validate_quality.py` | Checks every video against the admission gates; writes `quality.json` and backs [QUALITY_REPORT.md](QUALITY_REPORT.md) |

Each item looks like this (proactive):

```json
{"id": "P06", "mode": "proactive", "task": "reveal_alert", "q": "As soon as …", "format": "yes_no_unknown",
 "ask_s": 58.976, "triggers": [{"window_s": [59.991, 62.972], "answer": "NO", "basis": "…"}],
 "answer_at_end": "NO", "ref": "HA02-R1:C1", "scoring": "exact"}
```

Reactive items carry `checkpoints` instead, for example
`{"prefix": {"t": 58.976, "answer": "UNKNOWN"}, "reveal": {…}}`. The full ID
of an item is `<episode_id>:<id>`, for example `HA02-R1:P06`. Stream window,
split group and provenance are stored once per video or episode.

**Never send `dataset.json` to a model**, because it contains the answers.
Export what a model may see with:

```bash
python3 datasets/stream_qa_v1/build.py --model-view questions.jsonl
```

That file drops `checkpoints` answers, `triggers`, `answer_at_end`,
`silence_reason`, `evidence`, `ref`, `scoring` and `note`, and adds the
query times and proactive instruction to each item.

## Running a model

Play the stream from `stream.start_s` to `stream.end_s` using the media named
in `stream.media_ref`. For HD-EPIC, build the clips with
`datasets/hd_epic_v1/prepare.py`. For HoloAssist, use the frozen 1 Hz frames in
`annotated_12_v5/inputs.json`.

- Reactive item: at each time in `query_times_s`, ask the question using only
  frames strictly before that time.
- Proactive item: at `ask_time_s`, give the `instruction` and `question`, then
  keep feeding frames. Record every time the model speaks, with the stream
  time and its answer.

Write predictions as one JSON object keyed by `item_id`:

```json
{
  "HA02-R1:R01": {"answers": {"prefix": "UNKNOWN", "reveal": "NO", "followup": "NO"}},
  "HA02-R1:P06": {"responses": [{"time_s": 61.0, "answer": "NO"}]},
  "HA02-R1:P07": {"responses": []}
}
```

## Scoring

```bash
python3 datasets/stream_qa_v1/score.py --predictions preds.json --out scores.json --judge-out judge.json
```

Proactive metrics:

- **Timely hit rate**: trigger windows answered inside the window.
- **Premature rate**: firing items where the model spoke before evidence existed.
- **False-alarm rate**: silent items where the model spoke at all.
- **Latency**: seconds from window opening to the response.

Yes/no/unknown and event answers are scored exactly. HD-EPIC answers are free
text. They are written to `--judge-out` for a human or model judge and only
count as correct once a `--judgments` file marks them true. An unjudged answer
is never counted as correct.

## Rebuild and check

```bash
python3 datasets/stream_qa_v1/build.py
python3 datasets/stream_qa_v1/build.py --check
python3 -m unittest discover -s datasets/stream_qa_v1 -p 'test_*.py'
```

## Adding a new source

Write an adapter in `build.py` that yields `(question, gold)` pairs in the
same schema and register it in `ADAPTERS`. The source needs, per episode: a
stream window, a prefix cutoff, a historical target with an evidence window,
at least one protected past fact and one current-state fact. `validate()`
rejects answers leaking into the model view, windows that open before the question is
asked, and silent items without a stated reason.

## Known limitations

- Answers are mostly "unknown, then known". Contradicting reveals and answers
  that flip from yes to no are still missing; new sources should supply them.
- Proactive prompts are templated from existing questions, and the two
  `event_alert` prompts are templated from graph event descriptions. Review
  their wording before release.
- HoloAssist evidence windows come from 1 Hz samples, so latency under about
  1 s isn't meaningful there.
- Items on one video share footage and aren't independent. Group statistics
  by `split_group`.
