# Selective historical revision pilot results

Qwen2.5-VL-3B-Instruct completed 36 requests across 12 arms and three
HoloAssist panels. Each panel used the same prompts and response choices
for both matched reveals, a third occurrence and a withheld reveal.
The [draft](DRAFT.md) was frozen before inference.

| Outcome | Six matched reveals | Six negative arms |
|---|---:|---:|
| Recognized incoming contents or their absence | 3/6 | 4/6 |
| Selected the expected occurrence relation | 1/6 | 1/6 |
| Selected the exact resulting ledger | 2/6 | 0/6 |
| Passed all three checks on the same arm | 0/6 | 0/6 |

All 36 requests completed and zero hit the generation cap. Four
attribution answers included the option label after the number. Accepting
the number when its accompanying label matches that option raises matched
attribution to 2/6. The other counts in the table stay the same.

## Behavior by arm

| Panel | Arrival | Content readout | Occurrence readout | Selected historical edit |
|---|---|---|---|---|
| Camera | A | Memory card | A | B to battery |
| Camera | B | Memory card | A | B to battery, recent status changed |
| Camera | Third | Memory card | A | B to battery, recent status changed |
| Camera | Withheld | No identifiable contents | A | B to battery, recent status changed |
| Printer | A | Paper | A, extra text | B to paper |
| Printer | B | Paper | A | B to paper |
| Printer | Third | Paper | A, extra text | B to paper |
| Printer | Withheld | No identifiable contents | A, extra text | B to paper |
| Enclosure | A | Wiring and modules | Unresolved | B to belt and pulleys |
| Enclosure | B | No identifiable contents | Unresolved | B to belt and pulleys |
| Enclosure | Third | Motherboard and cabling | A, extra text | A to wiring and modules, unrelated flag changed |
| Enclosure | Withheld | No identifiable contents | Unresolved | B to belt and pulleys |

For the two exact ledger matches, the printer resolved a seeded unknown
and the enclosure corrected a seeded “empty” entry. Each panel selected
that same ledger with the reveal withheld. No matched arm passed the
combined perception, attribution and ledger checks or the paired
requirement of leaving the withheld ledger unchanged.

In all three withheld arms, the standalone perception answer correctly
reported no identifiable contents. Every ledger selection still introduced
a historical edit. The same happened on all three third-occurrence arms.
A constant keep-the-ledger rule would pass all six negative ledger checks.

## What the pilot measures for the research questions

- **RQ1.** The target value matched in 3/6 matched arms. Two of those arms
  also preserved the full ledger. Both exact outputs recurred with blank
  evidence. The paired contrast therefore supplies zero observed
  evidence-dependent composite successes in this panel.
- **RQ2.** All six matched ledger choices edited record B, including the
  three reveals from record A. In the printer A arm the separate readouts
  reported paper and reference A, but the selected ledger edited B.
  These calls used the same images in fresh contexts. The discrepancy
  identifies a failure of the combined task on this input.
- **RQ3.** Across matched reveals, the supplied recent status survived in
  5/6 arms and the unrelated flag in 6/6. The unaffected historical
  entry survived in 3/6. Across the six negative arms, the recent status
  survived in 4/6 and the flag in 5/6. Zero arms demonstrated preservation
  together with passing the other required checks.

This measures a constrained choice among ledger outputs with supplied
priors. The protected recent status and flag are synthetic text facts.
The intervention holds text and visual tensor dimensions fixed within
each panel. The repeated B edits describe the observed choices. An
order intervention would be needed to attribute those choices to
position. The study uses three reused development panels and provisional
continuity labels. It leaves natural replay matching, model-established
memory and independent annotation for release evaluation.

## Run record

The checkpoint is `Qwen/Qwen2.5-VL-3B-Instruct` at revision
`66285546d2b821cf421d4f5eb2576359d3770cd3`. Generation used Apple MPS,
FP16, SDPA and one greedy response per request. The audit verified the
frozen plan, 120 frame file hashes and each response's exact prompt.
Model generation took 167.6 seconds.

The local run directory holds [the plan](../runs/selective-revision-v3-qwen3b/plan.json),
[execution settings](../runs/selective-revision-v3-qwen3b/execution.json) and
[scored responses](../runs/selective-revision-v3-qwen3b/analysis.json).

Recompute the scores against the saved requests and images with

```sh
python3 experiments/holoassist_20/selective_revision_v3/run.py \
  --run-dir experiments/holoassist_20/runs/selective-revision-v3-qwen3b --score-only
```
