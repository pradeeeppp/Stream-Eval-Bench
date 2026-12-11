# Selective historical revision pilot

This pilot tests whether Qwen can read a reveal, attach it to one of two
previously logged occurrences, and select a ledger that changes only the
supported historical claim. It uses the HoloAssist frames frozen in the
context revision v2 pilot. The data are reused for development. The source
labels and object-continuity judgments remain provisional.

## Episodes

Three panels pair two candidate occurrences. Two panels contain similar
actions with the same revealed content. The third contains two different
enclosures and different contents.

| Panel | Reference occurrences | Third occurrence |
|---|---|---|
| Camera | HA06-R1 and HB03-R1, two DSLR battery compartments | HB04-R1, an action camera |
| Printer | HA02-R1 and HB09-R1, two paper drawers | HB09-R2, a toner cover |
| Enclosure | HA04-R1 and HB01-R1, two machine enclosures | HB05-R1, a desktop chassis |

Within each panel, vary only the arriving visual packet. Use the reveal from
the first candidate, the reveal from the second candidate, evidence from the
third occurrence, and a neutral packet with the reveal withheld. Keep the
reference videos, prior ledger, prompt and answer choices fixed across all
four arms. Video labels refer to presentation slots. Source identities and
timestamps stay in the evaluator manifest.

Reference clips use four frames ending at each historical cutoff. Incoming
clips use the eight reveal frames pinned in v2. Rescale frames to the common
448 × 252 canvas for all arms and pin the resulting files. Model prompts
identify the historical target by the object and the moment immediately
before opening. The selected reference clips and reveal sequence support
candidate continuity, with sparse sampling and single-reviewer judgment.

The supplied prior ledger starts with one unknown entry and one deliberately
incorrect entry. The affected claim is resolved or corrected when supporting
evidence arrives. The other historical entry and two supplied protected
entries stay fixed. A recent status and an unrelated flag are synthetic
ledger facts provided as text. Their preservation measures adherence to
the supplied record under a selective edit. A model-generated prior and
preservation of a live visual state require a subsequent experiment.

## Measurements

1. **Perception.** Show the incoming packet alone and ask which content
   category it visibly reveals.
2. **Attribution.** Show the two reference clips and incoming packet. Ask
   whether the evidence belongs to reference A, reference B, a different
   occurrence, or remains unresolved. Both matched occurrences are real
   recordings. The constructed stream tests comparison to supplied
   references. Fine-grained matching across repeated actions in a single
   continuous stream remains a separate target.
3. **Ledger selection.** Present the same three clips and one multiple-choice
   question about the resulting ledger. The choices include the unchanged
   ledger, edits to either historical record and edits with collateral
   changes to protected values. Decode the selected ledger and score
   affected value, occurrence, unaffected historical entry, recent status
   and unrelated flag separately. A positive composite requires an exact
   ledger, matching perception, and matching attribution. Each readout
   runs in a fresh context.

Score the six matched reveal arms separately from the six third-event and
withheld arms. Report unknown-to-known and seeded wrong-to-correct results
separately. The no-edit baseline succeeds on all six negative arms. The
same prompt across arms permits a paired visual contrast. A matched
composite after an unchanged withheld arm is the strict paired measure.
Report answer-format failures explicitly. One greedy response per call uses
the pinned Qwen2.5-VL-3B checkpoint. Record every prompt, raw answer and
input hash.

This is a controlled test of supplied-memory ledger selection. The small
reused set, constrained choices and provisional labels set the scope of
the result. A separate release study needs blinded prefix review, independent
object-continuity adjudication, new recordings and a free-form update check.
