# Qwen2.5-VL-3B-Instruct pilot · 384 of 655 responses

This partial snapshot contains 192 exact matches (50.0%). The run processes most A/C probes first. The pooled score reflects that order and cannot estimate full-run accuracy. Labels are single-reviewer proposals.

| Diagnostic | Coverage | Exact matches | Majority label on observed subset |
|---|---:|---:|---:|
| A · Sufficiency | 185/195 | 111/185 (60.0%) | 134/185 (72.4%) |
| C · Relevance | 197/208 | 80/197 (40.6%) | 67/197 (34.0%) |
| B · State | 1/105 | 0/1 | Pending |
| E · Outcome | 1/147 | 1/1 | Pending |

Qwen judged 41 of 51 insufficient inputs sufficient. Five more returned capitalized `Insufficient`, raising A to 116/185 with case ignored. On C it returned `supports` 161 times out of 197, including 52 of 67 contradictions. The 12 scoped irrelevant facts received zero correct classifications. Check answer-order and wording effects before attributing these errors to vision.

## Research questions

These comparisons use 12 episodes with complete prefix, reveal and follow-up responses. Each question receives its own captures and timestamps without prior responses or graph labels.

- **RQ1 · Historical revision.** Target sufficiency was correct on 0, 9 and 10 of 12 episodes respectively. Only one prediction changed at reveal. A later match can therefore come from an unchanged answer. Target relevance was correct on 2, 7 and 7 episodes, with only one correct across all three checkpoints. Testing self-correction requires linked streaming responses.
- **RQ2 · Attribution.** The support bias and missed irrelevant facts motivate explicit event selection tests. These probes ask about a supplied proposition and do not require choosing between confusable occurrences.
- **RQ3 · Preservation.** Of 15 initially correct protected relevance judgments, 11 remained correct at both later checkpoints. Only 1/12 uncertainty claims and 0/12 current-state claims had correct relevance throughout. Independent prompts measure consistency, so the four protected regressions cannot establish memory loss.

**Outcome confound.** On the full E label file, one capture predicts success and multiple captures predict unobservable perfectly (147/147). Match frame counts before interpreting outcome performance.

## Reproduction

The [predictions](predictions.json) store raw text by task ID and execution fingerprints. [Diagnostics](diagnostics.json) includes confusion counts and target trajectories. From the parent directory run `python3 analyze_probes.py` to reproduce diagnostics without weights. Run `python3 layer_probes.py --predictions qwen3b_results/predictions.json --output /tmp/qwen_probe_scores.json` for per-task correctness.

For local inference with the pinned checkpoint and media, use `python run_probes.py` in the Qwen environment. The runner uses Apple MPS, FP16, greedy decoding, 12 generated tokens maximum and 1 Hz video input. It checks image and checkpoint hashes. Local run records are ignored by Git. Use `python3 analyze_probes.py --snapshot` only to replace this snapshot with the available local responses. Refresh this report separately.
