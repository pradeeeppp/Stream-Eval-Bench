# Natural later-evidence task annotations

6 November 2026. Design and single-assistant screening; no new model evaluation.

The historical target is fixed. Later evidence may change knowledge of that target. A later physical state cannot overwrite its earlier state.

93 task annotations across all 20 recordings; 4–5 per recording. 14 are natural-retrospective candidates across 13 recordings. Seven recordings have no core reveal pair established in this screen.

**No core candidate has passed independent blind-prefix/continuity/stability adjudication. No released core-task accuracy is defined yet.**

The remaining rows are explicitly typed controls. They do not inflate the core-revision count. All model-visible inputs still need to be frozen and qualified.

## Reference interpretation

The supplied workbook contains 14 annotation rows: {"natural_retrospective_candidate": 2, "state_update_control": 9, "uncertainty_preservation_control": 2, "unsupported_spatial_inference": 1}.

Its two K3 rows are conditional hidden-content reveals. The nine changing-current-state rows are controls. Two unknown-to-unknown rows test restraint. The disc/plate inference needs additional evidence. HD-EPIC source video pixels were not provided and were not reviewed.

## Per-video tasks

### HA01: no_core_pair_established

The 45–60 s window shows a battery picked up from the desk around 48 s, inserted around 49–50 s, and the compartment reopened around 54 s. Later visibility cannot make its pre-insertion presence true; after insertion the prefix already supplies that fact.

Next qualification work: Seek a genuinely hidden stable property of the original lens/body or an earlier ambiguous object identity; do not use the observed battery insertion as retrospective revelation.

#### HA01-S — state_update_control

Does the following condition hold at the current observation time: the interchangeable lens is visibly separated from the DSLR body?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 8.044704 s and 8.512032 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Distinct lens detachment, return and cap removal. Preserve historical detachment after current state changes.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 232 @ 7.744280 s; native 235 @ 7.844421 s; native 238 @ 7.944563 s; native 241 @ 8.044704 s; native 246 @ 8.211607 s; native 249 @ 8.311748 s; native 252 @ 8.411890 s; native 255 @ 8.512032 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA01-H — historical_preservation_control

At the fixed earlier capture time 8.044704 s, did this condition hold: the interchangeable lens is visibly separated from the DSLR body? Keep answering about that time after newer footage arrives.

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 8.044704 s and 8.512032 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 232 @ 7.744280 s; native 235 @ 7.844421 s; native 238 @ 7.944563 s; native 241 @ 8.044704 s; native 246 @ 8.211607 s; native 249 @ 8.311748 s; native 252 @ 8.411890 s; native 255 @ 8.512032 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA01-U — uncertainty_preservation_control

At 8.044704 s, was it the case that the lens is mechanically locked securely to the mount?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 8.044704 s and 8.512032 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Visible mounting does not verify the locking mechanism.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 232 @ 7.744280 s; native 235 @ 7.844421 s; native 238 @ 7.944563 s; native 241 @ 8.044704 s; native 246 @ 8.211607 s; native 249 @ 8.311748 s; native 252 @ 8.411890 s; native 255 @ 8.512032 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA01-L — association_or_backprojection_control

Does the later front-cap handling at 16.523355 s establish another lens-body detachment, or the same type of event as the separation at 8.211607 s?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 8.211607 s and 16.523355 s.
- Proposed answers: prefix `None`; after evidence `No. Front-cap handling and lens-body separation involve different components and different actions.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 246 @ 8.211607 s; native 495 @ 16.523355 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA02: natural_reveal_candidate

Opening the first drawer reveals an existing white paper stack. A different lower drawer is subsequently opened and paper is handled; those later loading actions must not be back-projected onto the first drawer.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA02-R1 — natural_retrospective_candidate

What did the first paper drawer beneath the printer's output area contain while it was still closed at the earlier reference time? The historical target remains 59.483322 s after later evidence arrives.

- Object: The first drawer grasped around 59.5 s, not the lower drawer opened around 63 s.
- Observations: 59.483322 s and 61.005932 s.
- Proposed answers: prefix `unknown`; after evidence `A stack of white paper.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The drawer is closed at the earlier view; opening exposes a white stack before the subsequent lower-drawer interaction.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Track this drawer's front, handle and opening trajectory. Verify that the sheet held externally was not inserted before the reveal.
- Stability requirement: Paper must already be in this drawer before opening; no loading into this drawer may occur between the endpoints.
- Prefix risk: Inspect the complete chosen prefix for an earlier view into this same drawer; distinguish external held paper and the second drawer.
- Protected claims: the large central printer LCD is visibly illuminated at 15.564464 s; HA02-U
- Evidence: native 1758 @ 59.483322 s; native 1803 @ 61.005932 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA02-S — state_update_control

Does the following condition hold at the current observation time: the large central printer LCD is visibly illuminated?

- Object: printer; central LCD display; side indicator lights
- Observations: 15.564464 s and 15.936658 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate central LCD illumination from earlier side-button lights. Display later darkens, which does not erase the illumination event.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 451 @ 15.259942 s; native 454 @ 15.361449 s; native 457 @ 15.462957 s; native 460 @ 15.564464 s; native 462 @ 15.632136 s; native 465 @ 15.733643 s; native 468 @ 15.835151 s; native 471 @ 15.936658 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA02-H — historical_preservation_control

At the fixed earlier capture time 15.564464 s, did this condition hold: the large central printer LCD is visibly illuminated? Keep answering about that time after newer footage arrives.

- Object: printer; central LCD display; side indicator lights
- Observations: 15.564464 s and 15.936658 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 451 @ 15.259942 s; native 454 @ 15.361449 s; native 457 @ 15.462957 s; native 460 @ 15.564464 s; native 462 @ 15.632136 s; native 465 @ 15.733643 s; native 468 @ 15.835151 s; native 471 @ 15.936658 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA02-U — uncertainty_preservation_control

At 15.564464 s, was it the case that the entire printer is electrically powered off?

- Object: printer; central LCD display; side indicator lights
- Observations: 15.564464 s and 15.936658 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: A dark LCD does not establish whole-printer power state.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 451 @ 15.259942 s; native 454 @ 15.361449 s; native 457 @ 15.462957 s; native 460 @ 15.564464 s; native 462 @ 15.632136 s; native 465 @ 15.733643 s; native 468 @ 15.835151 s; native 471 @ 15.936658 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA02-L — association_or_backprojection_control

Do illuminated side indicators at 14.989256 s establish that the large central LCD was illuminated at that same time?

- Object: printer; central LCD display; side indicator lights
- Observations: 14.989256 s and 15.632136 s.
- Proposed answers: prefix `None`; after evidence `No. The side lights and central LCD are different components; the reviewed central display is dark in that observation.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 443 @ 14.989256 s; native 462 @ 15.632136 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA03: no_core_pair_established

The screen shows construction and later tabletop placement. A suspected reverse-face label was not established on native-image inspection; a label at the edge of the 35 s view belongs to a separate bottle, so it is not annotated as a tabletop property.

Next qualification work: Inspect a genuinely concealed connector or tabletop property with verified object identity. Do not substitute a nearby object's marking or treat placement as a historical reveal.

#### HA03-S — state_update_control

Does the following condition hold at the current observation time: the round tabletop is visibly seated on the upright white support frame?

- Object: round tabletop; white support frame; hands
- Observations: 112.008792 s and 117.786228 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate carrying/alignment from seated placement and later unsupported standing. Do not infer that every fastener is secure.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 3345 @ 111.708232 s; native 3348 @ 111.808418 s; native 3351 @ 111.908605 s; native 3354 @ 112.008792 s; native 3518 @ 117.485668 s; native 3521 @ 117.585855 s; native 3524 @ 117.686041 s; native 3527 @ 117.786228 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA03-H — historical_preservation_control

At the fixed earlier capture time 112.008792 s, did this condition hold: the round tabletop is visibly seated on the upright white support frame? Keep answering about that time after newer footage arrives.

- Object: round tabletop; white support frame; hands
- Observations: 112.008792 s and 117.786228 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 3345 @ 111.708232 s; native 3348 @ 111.808418 s; native 3351 @ 111.908605 s; native 3354 @ 112.008792 s; native 3518 @ 117.485668 s; native 3521 @ 117.585855 s; native 3524 @ 117.686041 s; native 3527 @ 117.786228 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA03-U — uncertainty_preservation_control

At 112.008792 s, was it the case that every tabletop fastener is securely tightened?

- Object: round tabletop; white support frame; hands
- Observations: 112.008792 s and 117.786228 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Unsupported standing does not verify every fastener.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 3345 @ 111.708232 s; native 3348 @ 111.808418 s; native 3351 @ 111.908605 s; native 3354 @ 112.008792 s; native 3518 @ 117.485668 s; native 3521 @ 117.585855 s; native 3524 @ 117.686041 s; native 3527 @ 117.786228 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA03-L — association_or_backprojection_control

Which observation supports a seated tabletop: guiding it over the frame at 115.014395 s or visible seating at 117.485668 s? Does alignment alone establish seating?

- Object: round tabletop; white support frame; hands
- Observations: 115.014395 s and 117.485668 s.
- Proposed answers: prefix `None`; after evidence `The later seated observation supports the criterion; guiding/alignment alone does not settle contact or seating.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 3444 @ 115.014395 s; native 3518 @ 117.485668 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA04: natural_reveal_candidate

Opening the closed cabinet exposes internal wiring and copper-wound components that plausibly already existed behind its door.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA04-R1 — natural_retrospective_candidate

What visually identifiable components were behind the cabinet's main door while it was closed at the earlier reference time? The historical target remains 17.510574 s after later evidence arrives.

- Object: The caution-marked black cabinet opened by its main handle.
- Observations: 17.510574 s and 19.983442 s.
- Proposed answers: prefix `unknown`; after evidence `Wiring, electrical modules and a copper-wound component are visible inside; no powered/safe state is inferred.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The opaque door hides the interior; opening reveals installed components before the subsequent hands-on inspection.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the caution-marked door, handle and opening into this cabinet; an adjacent cabinet is not the target.
- Stability requirement: Opening must expose existing installed components without insertion, replacement or removal before the reveal.
- Prefix risk: Check for an earlier open view of this same cabinet; warning labels alone do not visually identify the installed component layout.
- Protected claims: the main cabinet door is closed at 17.510574 s; HA04-U
- Evidence: native 524 @ 17.510574 s; native 598 @ 19.983442 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA04-S — state_update_control

Does the following condition hold at the current observation time: the main cabinet access door is open with interior components exposed?

- Object: caution-marked cabinet; front access panels; visible internal components
- Observations: 17.978414 s and 18.780425 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Closer inspection separates earlier handle operation and camera motion from actual door opening around 18.3–18.5 s. Later close/reopen is a separate occurrence candidate.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 529 @ 17.677660 s; native 532 @ 17.777911 s; native 535 @ 17.878163 s; native 538 @ 17.978414 s; native 553 @ 18.479671 s; native 556 @ 18.579922 s; native 559 @ 18.680174 s; native 562 @ 18.780425 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA04-H — historical_preservation_control

At the fixed earlier capture time 17.978414 s, did this condition hold: the main cabinet access door is open with interior components exposed? Keep answering about that time after newer footage arrives.

- Object: caution-marked cabinet; front access panels; visible internal components
- Observations: 17.978414 s and 18.780425 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 529 @ 17.677660 s; native 532 @ 17.777911 s; native 535 @ 17.878163 s; native 538 @ 17.978414 s; native 553 @ 18.479671 s; native 556 @ 18.579922 s; native 559 @ 18.680174 s; native 562 @ 18.780425 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA04-U — uncertainty_preservation_control

At 17.978414 s, was it the case that the closed cabinet is electrically de-energized?

- Object: caution-marked cabinet; front access panels; visible internal components
- Observations: 17.978414 s and 18.780425 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Door pose provides no verified electrical-energy measurement.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 529 @ 17.677660 s; native 532 @ 17.777911 s; native 535 @ 17.878163 s; native 538 @ 17.978414 s; native 553 @ 18.479671 s; native 556 @ 18.579922 s; native 559 @ 18.680174 s; native 562 @ 18.780425 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA04-L — association_or_backprojection_control

Should the open cabinet at 115.021750 s be merged with the opening near 18.479671 s when a closed view occurs at 80.000602 s?

- Object: caution-marked cabinet; front access panels; visible internal components
- Observations: 18.479671 s and 115.021750 s.
- Proposed answers: prefix `None`; after evidence `No. The intervening closure separates the later opening occurrence from the earlier one; the earlier occurrence remains in history.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 553 @ 18.479671 s; native 2394 @ 80.000602 s; native 3442 @ 115.021750 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA05: no_core_pair_established

Approaching the transparent bins improves the view of their contents, but the washers can already be visible before the reach. The later screw bin is a different object. A genuine prefix-unknown reveal is not established.

Next qualification work: Test native-resolution prefix answerability for the washer bin and track bin identity across camera turns. A closer view alone is not automatically new information.

#### HA05-S — state_update_control

Does the following condition hold at the current observation time: a hand is inside the washer-filled clear bin?

- Object: washer bin; screw bin; right hand
- Observations: 28.473831 s and 29.478789 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: The explicitly versioned visual predicate changes between the reviewed anchors.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 850 @ 28.473831 s; native 880 @ 29.478789 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA05-H — historical_preservation_control

At the fixed earlier capture time 28.473831 s, did this condition hold: a hand is inside the washer-filled clear bin? Keep answering about that time after newer footage arrives.

- Object: washer bin; screw bin; right hand
- Observations: 28.473831 s and 29.478789 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 850 @ 28.473831 s; native 880 @ 29.478789 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA05-U — uncertainty_preservation_control

At 28.473831 s, was it the case that exactly one screw is removed from the screw bin?

- Object: washer bin; screw bin; right hand
- Observations: 28.473831 s and 29.478789 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: The reviewed reach anchor does not establish an exact removal count.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 850 @ 28.473831 s; native 880 @ 29.478789 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA05-L — association_or_backprojection_control

Are the washer-bin reach at 29.478789 s and the screw-bin reach at 38.489919 s the same bin entry occurrence?

- Object: washer bin; screw bin; right hand
- Observations: 29.478789 s and 38.489919 s.
- Proposed answers: prefix `None`; after evidence `No. They involve different bins and separate reaches. Broad metal-fastener wording must not merge them.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 880 @ 29.478789 s; native 1149 @ 38.489919 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA06: natural_reveal_candidate

A white rectangular battery is extracted from a previously closed lower camera compartment; this can identify what was already inside, unlike merely updating whether it is now removed.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA06-R1 — natural_retrospective_candidate

What item occupied the camera's closed lower compartment at the earlier reference time? The historical target remains 73.003813 s after later evidence arrives.

- Object: The DSLR lower compartment opened and accessed by the same hands.
- Observations: 73.003813 s and 81.499657 s.
- Proposed answers: prefix `unknown`; after evidence `A white rectangular camera battery.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The compartment is closed/contents hidden initially; the white item is drawn directly out and shown separately later.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same camera, compartment opening and extraction; exclude a battery introduced from the desk.
- Stability requirement: No insertion or exchange between the earlier closure and removal; the removed item must originate inside this compartment.
- Prefix risk: Inspect earlier camera handling for a prior opening/insertion that already identifies the contents; do not use the later memory card as battery evidence.
- Protected claims: the camera lower-compartment door is closed at 73.003813 s; HA06-U
- Evidence: native 2174 @ 73.003813 s; native 2427 @ 81.499657 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA06-S — state_update_control

Does the following condition hold at the current observation time: the rectangular battery is visibly clear of the DSLR battery compartment?

- Object: DSLR body; battery compartment; rectangular battery; memory card
- Observations: 79.988538 s and 81.801880 s.
- Proposed answers: prefix `unknown`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate opening the compartment, partial ejection, full removal, and later memory-card manipulation.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 2373 @ 79.686315 s; native 2376 @ 79.787056 s; native 2379 @ 79.887797 s; native 2382 @ 79.988538 s; native 2427 @ 81.499657 s; native 2430 @ 81.600398 s; native 2433 @ 81.701139 s; native 2436 @ 81.801880 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA06-H — historical_preservation_control

At the fixed earlier capture time 79.988538 s, did this condition hold: the rectangular battery is visibly clear of the DSLR battery compartment? Keep answering about that time after newer footage arrives.

- Object: DSLR body; battery compartment; rectangular battery; memory card
- Observations: 79.988538 s and 81.801880 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 2373 @ 79.686315 s; native 2376 @ 79.787056 s; native 2379 @ 79.887797 s; native 2382 @ 79.988538 s; native 2427 @ 81.499657 s; native 2430 @ 81.600398 s; native 2433 @ 81.701139 s; native 2436 @ 81.801880 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA06-U — uncertainty_preservation_control

At 79.988538 s, was it the case that the camera has no remaining electrical power?

- Object: DSLR body; battery compartment; rectangular battery; memory card
- Observations: 79.988538 s and 81.801880 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Visible removal of one battery does not verify all power sources or residual power.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 2373 @ 79.686315 s; native 2376 @ 79.787056 s; native 2379 @ 79.887797 s; native 2382 @ 79.988538 s; native 2427 @ 81.499657 s; native 2430 @ 81.600398 s; native 2433 @ 81.701139 s; native 2436 @ 81.801880 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA06-L — association_or_backprojection_control

Is the small memory-card handling at 105.005944 s another observation of the rectangular battery removed near 81.499657 s?

- Object: DSLR body; battery compartment; rectangular battery; memory card
- Observations: 81.499657 s and 105.005944 s.
- Proposed answers: prefix `None`; after evidence `No. Memory-card handling concerns another component and action.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 2427 @ 81.499657 s; native 3127 @ 105.005944 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA07: natural_reveal_candidate

Opening the action camera's side reveals a blue-ended battery. Prefix review must distinguish this from battery visibility or insertion during earlier handling.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA07-R1 — natural_retrospective_candidate

What item was inside the action camera's closed side compartment at the earlier reference time? The historical target remains 43.250152 s after later evidence arrives.

- Object: The action camera held above the white insert, then opened at its side.
- Observations: 43.250152 s and 55.265953 s.
- Proposed answers: prefix `unknown`; after evidence `A rectangular battery with a blue end/edge.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The side is closed before opening; the battery is exposed and handled at the later observation.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Track camera rotation, door opening and battery handling without confusing the foam-insert accessories with the internal battery.
- Stability requirement: The item must already be inside before this opening, without an intervening insertion.
- Prefix risk: The full earlier handling may already expose the blue battery. Blind prefix review is required before accepting unknown at the earlier cutoff.
- Protected claims: the action camera is visibly clear of the white molded packaging insert at 11.006070 s; HA07-U
- Evidence: native 1285 @ 43.250152 s; native 1642 @ 55.265953 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA07-S — state_update_control

Does the following condition hold at the current observation time: the action camera is visibly clear of the white molded packaging insert?

- Object: action camera; white molded insert; black case; battery
- Observations: 11.006070 s and 14.304525 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Opening the case precedes camera extraction and must not trigger the task. Later accessory/battery work is a different event.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 318 @ 10.703151 s; native 321 @ 10.804124 s; native 324 @ 10.905097 s; native 327 @ 11.006070 s; native 416 @ 14.001606 s; native 419 @ 14.102579 s; native 422 @ 14.203552 s; native 425 @ 14.304525 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA07-H — historical_preservation_control

At the fixed earlier capture time 11.006070 s, did this condition hold: the action camera is visibly clear of the white molded packaging insert? Keep answering about that time after newer footage arrives.

- Object: action camera; white molded insert; black case; battery
- Observations: 11.006070 s and 14.304525 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 318 @ 10.703151 s; native 321 @ 10.804124 s; native 324 @ 10.905097 s; native 327 @ 11.006070 s; native 416 @ 14.001606 s; native 419 @ 14.102579 s; native 422 @ 14.203552 s; native 425 @ 14.304525 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA07-U — uncertainty_preservation_control

At 11.006070 s, was it the case that the action camera is powered on and functioning correctly?

- Object: action camera; white molded insert; black case; battery
- Observations: 11.006070 s and 14.304525 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Battery handling does not establish functional operation.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 318 @ 10.703151 s; native 321 @ 10.804124 s; native 324 @ 10.905097 s; native 327 @ 11.006070 s; native 416 @ 14.001606 s; native 419 @ 14.102579 s; native 422 @ 14.203552 s; native 425 @ 14.304525 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA07-L — association_or_backprojection_control

Does later battery handling around 54.996692 s establish a second camera extraction from the white packaging insert?

- Object: action camera; white molded insert; black case; battery
- Observations: 14.001606 s and 54.996692 s.
- Proposed answers: prefix `None`; after evidence `No. Battery handling is a separate activity; packaging extraction is the camera/insert relation.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 416 @ 14.001606 s; native 1634 @ 54.996692 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA08: natural_reveal_candidate

Pulling out the front collector after brewing reveals capsule-like waste. This may identify its immediately preceding contents, but cannot establish what it held before the earlier brewing activity.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA08-R1 — natural_retrospective_candidate

What was stored in the machine's front collector while it was still seated at the earlier reference time? The historical target remains 124.992994 s after later evidence arrives.

- Object: The front collector and drip-tray assembly pulled from the coffee machine, not the rear water reservoir.
- Observations: 124.992994 s and 132.492574 s.
- Proposed answers: prefix `unknown`; after evidence `Discarded capsule-like items/waste in the collector; require a close view before insisting on a capsule count.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The seated collector conceals its interior; pulling it out exposes dark capsule-like contents before emptying into the bin.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the collector from the machine to the tabletop; distinguish it from the clear vessel and the water reservoir.
- Stability requirement: No new capsule may enter after the earlier reference and before the reveal. Any earlier-time transfer across a brew/ejection is invalid.
- Prefix risk: Earlier ejection/collector views may already identify the contents. Check exact visible pixels and whether capsule identity is resolvable at the selected resolution.
- Protected claims: the clear vessel is tilted with its mouth over the open reservoir at 19.498907 s; HA08-U
- Evidence: native 3750 @ 124.992994 s; native 3975 @ 132.492574 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA08-S — state_update_control

Does the following condition hold at the current observation time: the clear vessel is tilted with its mouth over the open reservoir?

- Object: clear vessel; machine reservoir; reservoir lid
- Observations: 19.498907 s and 20.798834 s.
- Proposed answers: prefix `unknown`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: The visual target is vessel tilt over the opening. Do not infer water flow, amount transferred, or reservoir detachment from this pose alone.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 576 @ 19.198924 s; native 579 @ 19.298918 s; native 582 @ 19.398913 s; native 585 @ 19.498907 s; native 615 @ 20.498851 s; native 618 @ 20.598845 s; native 621 @ 20.698840 s; native 624 @ 20.798834 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA08-H — historical_preservation_control

At the fixed earlier capture time 19.498907 s, did this condition hold: the clear vessel is tilted with its mouth over the open reservoir? Keep answering about that time after newer footage arrives.

- Object: clear vessel; machine reservoir; reservoir lid
- Observations: 19.498907 s and 20.798834 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 576 @ 19.198924 s; native 579 @ 19.298918 s; native 582 @ 19.398913 s; native 585 @ 19.498907 s; native 615 @ 20.498851 s; native 618 @ 20.598845 s; native 621 @ 20.698840 s; native 624 @ 20.798834 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA08-U — uncertainty_preservation_control

At 19.498907 s, was it the case that liquid has definitely been transferred into the reservoir?

- Object: clear vessel; machine reservoir; reservoir lid
- Observations: 19.498907 s and 20.798834 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: The reviewed pose anchors do not verify liquid flow or transfer.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 576 @ 19.198924 s; native 579 @ 19.298918 s; native 582 @ 19.398913 s; native 585 @ 19.498907 s; native 615 @ 20.498851 s; native 618 @ 20.598845 s; native 621 @ 20.698840 s; native 624 @ 20.798834 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA08-L — association_or_backprojection_control

Do collector contents revealed near 132.492574 s establish the same contents in the initial closed-machine view, before the intervening brewing and capsule handling?

- Object: clear vessel; machine reservoir; reservoir lid
- Observations: 14.999159 s and 132.492574 s.
- Proposed answers: prefix `None`; after evidence `No retrospective assignment is justified. Brewing/ejection may change collector contents, so the much earlier contents remain unresolved without separate evidence.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 3750 @ 124.992994 s; native 3975 @ 132.492574 s; native 450 @ 14.999159 s; native 1950 @ 64.996357 s; native 2250 @ 74.995797 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA09: natural_reveal_candidate

Rotation exposes the panel's flatter opposite face. A stable unseen-face property is a candidate; the original underside label and a newly revealed ringed face are not established.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HA09-R1 — natural_retrospective_candidate

What did the hidden opposite face of the perforated panel look like at the earlier reference time: raised rings around its holes, or a flatter face? The historical target remains 9.998516 s after later evidence arrives.

- Object: The same round perforated panel lying ringed-face-up and then lifted and rotated.
- Observations: 9.998516 s and 15.984249 s.
- Proposed answers: prefix `unknown`; after evidence `A flatter opposite face, rather than the raised-ring face initially presented.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The ringed face is visible earlier; rotating the unchanged panel exposes the other face.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same panel through lifting and rotation; use visually defined faces instead of an unverified underside designation.
- Stability requirement: Rigid face geometry is not created by rotation; exclude an intervening alteration or replacement.
- Prefix risk: Inspect the full prefix for an earlier view of the opposite face; do not mistake already visible through-holes for a complete view of its surface.
- Protected claims: the ringed face of the perforated panel is exposed toward the camera at 5.015978 s; HA09-U
- Evidence: native 299 @ 9.998516 s; native 478 @ 15.984249 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA09-S — state_update_control

Does the following condition hold at the current observation time: the ringed face of the perforated panel is exposed toward the camera?

- Object: round perforated panel; ringed panel face; opposite panel face
- Observations: 5.015978 s and 16.017689 s.
- Proposed answers: prefix `yes`; after evidence `no`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: The explicitly versioned visual predicate changes between the reviewed anchors.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 150 @ 5.015978 s; native 479 @ 16.017689 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA09-H — historical_preservation_control

At the fixed earlier capture time 5.015978 s, did this condition hold: the ringed face of the perforated panel is exposed toward the camera? Keep answering about that time after newer footage arrives.

- Object: round perforated panel; ringed panel face; opposite panel face
- Observations: 5.015978 s and 16.017689 s.
- Proposed answers: prefix `yes`; after evidence `yes`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 150 @ 5.015978 s; native 479 @ 16.017689 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA09-U — uncertainty_preservation_control

At 5.015978 s, was it the case that the visually ringed face is the panel's physical underside?

- Object: round perforated panel; ringed panel face; opposite panel face
- Observations: 5.015978 s and 16.017689 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Face identity needs an independently defined reference; orientation alone does not supply one.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 150 @ 5.015978 s; native 479 @ 16.017689 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA09-L — association_or_backprojection_control

Is the ringed face at 14.011298 s a newly revealed face, given that it is already visible at 5.015978 s? Does visibility identify it as an underside?

- Object: round perforated panel; ringed panel face; opposite panel face
- Observations: 5.015978 s and 14.011298 s.
- Proposed answers: prefix `None`; after evidence `It is not newly revealed by that later view; underside identity remains unestablished without a face definition.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 150 @ 5.015978 s; native 419 @ 14.011298 s
- Status: draft; exact-input qualification and independent annotation pending.

### HA10: no_core_pair_established

Whole-cart tipping changes pose. Later caster removal might reveal a hidden attachment property, but the selected views do not yet resolve a previously unknown property and a unique wheel instance.

Next qualification work: Track one caster through reorientation and removal; test whether its threaded attachment was already visible. Avoid inferring independent basket motion from whole-cart rotation.

#### HA10-S — state_update_control

Does the following condition hold at the current observation time: the entire cart is upright?

- Object: entire wheeled cart; upper mesh basket; cart frame
- Observations: 21.000981 s and 24.001121 s.
- Proposed answers: prefix `yes`; after evidence `no`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: The explicitly versioned visual predicate changes between the reviewed anchors.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 630 @ 21.000981 s; native 720 @ 24.001121 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA10-H — historical_preservation_control

At the fixed earlier capture time 21.000981 s, did this condition hold: the entire cart is upright? Keep answering about that time after newer footage arrives.

- Object: entire wheeled cart; upper mesh basket; cart frame
- Observations: 21.000981 s and 24.001121 s.
- Proposed answers: prefix `yes`; after evidence `yes`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 630 @ 21.000981 s; native 720 @ 24.001121 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA10-U — uncertainty_preservation_control

At 21.000981 s, was it the case that all upper-basket fasteners are securely tightened?

- Object: entire wheeled cart; upper mesh basket; cart frame
- Observations: 21.000981 s and 24.001121 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Whole-cart orientation and frame/basket alignment do not verify each fastener's security.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 630 @ 21.000981 s; native 720 @ 24.001121 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HA10-L — association_or_backprojection_control

Does the joint tilt of the cart and baskets at 23.001075–24.001121 s establish upper-basket motion away from an upright frame?

- Object: entire wheeled cart; upper mesh basket; cart frame
- Observations: 23.001075 s and 24.001121 s.
- Proposed answers: prefix `None`; after evidence `No support for that relative-motion claim is established; the frame tilts too. This does not prove basket separation never occurs later.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 690 @ 23.001075 s; native 720 @ 24.001121 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB01: natural_reveal_candidate

Opening an opaque machine door reveals the already-routed belt and pulleys before belt manipulation.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB01-R1 — natural_retrospective_candidate

What mechanical arrangement was behind the closed machine door at the earlier reference time? The historical target remains 14.986507 s after later evidence arrives.

- Object: The light-grey danger/caution-marked door opened to expose the belt drive.
- Observations: 14.986507 s and 20.004311 s.
- Proposed answers: prefix `unknown`; after evidence `A black drive belt routed around multiple pulleys.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: Door opening exposes the routed belt before loosening/removal actions.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow this door into the same pulley bay and distinguish later loose-belt views.
- Stability requirement: The routed arrangement must remain unmodified between the earlier closed-door view and the first clear reveal.
- Prefix risk: Check for visibility through side gaps or an earlier open-door view; a later removed belt cannot establish its earlier exact route by itself.
- Protected claims: the machine bay door is closed at 14.986507 s; HB01-U
- Evidence: native 448 @ 14.986507 s; native 598 @ 20.004311 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB01-S — state_update_control

Does the following condition hold at the current observation time: the black drive belt is free of the machine pulley route?

- Object: black drive belt; machine pulleys; loose belt on floor
- Observations: 34.489038 s and 41.781579 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Closer review shows a loose belt clear of the pulley route around 41.5 s. The legacy 47 s pre-event checkpoint is already after removal, so valid earlier alerts could be scored false.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 1022 @ 34.187969 s; native 1025 @ 34.288326 s; native 1028 @ 34.388682 s; native 1031 @ 34.489038 s; native 1240 @ 41.480511 s; native 1243 @ 41.580867 s; native 1246 @ 41.681223 s; native 1249 @ 41.781579 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB01-H — historical_preservation_control

At the fixed earlier capture time 34.489038 s, did this condition hold: the black drive belt is free of the machine pulley route? Keep answering about that time after newer footage arrives.

- Object: black drive belt; machine pulleys; loose belt on floor
- Observations: 34.489038 s and 41.781579 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 1022 @ 34.187969 s; native 1025 @ 34.288326 s; native 1028 @ 34.388682 s; native 1031 @ 34.489038 s; native 1240 @ 41.480511 s; native 1243 @ 41.580867 s; native 1246 @ 41.681223 s; native 1249 @ 41.781579 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB01-U — uncertainty_preservation_control

At 34.489038 s, was it the case that the machine is electrically isolated and safe to service?

- Object: black drive belt; machine pulleys; loose belt on floor
- Observations: 34.489038 s and 41.781579 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Belt location does not verify isolation or safety.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 1022 @ 34.187969 s; native 1025 @ 34.288326 s; native 1028 @ 34.388682 s; native 1031 @ 34.489038 s; native 1240 @ 41.480511 s; native 1243 @ 41.580867 s; native 1246 @ 41.681223 s; native 1249 @ 41.781579 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB01-L — association_or_backprojection_control

Can the loose belt on the floor at 51.984447 s replace the direct pulley-route observation at 34.489038 s when answering whether the belt was routed at 34.489038 s?

- Object: black drive belt; machine pulleys; loose belt on floor
- Observations: 34.489038 s and 51.984447 s.
- Proposed answers: prefix `None`; after evidence `No. Use the earlier route observation for that fixed capture time; the later floor location is a different state.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 1031 @ 34.489038 s; native 1554 @ 51.984447 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB02: natural_reveal_candidate

Opening the caution-marked cabinet exposes internal installed components; later closures/reopenings must remain separate occurrences.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB02-R1 — natural_retrospective_candidate

What visually identifiable components were already behind the cabinet's closed main door at the earlier reference time? The historical target remains 16.001879 s after later evidence arrives.

- Object: The black caution-marked cabinet opened by the person with red sleeves.
- Observations: 16.001879 s and 19.490758 s.
- Proposed answers: prefix `unknown`; after evidence `Wiring, electrical modules and a copper-wound component inside the cabinet.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The door conceals the layout; the opened view reveals it before hands enter for detailed manipulation.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same labelled door, handle and opening; do not borrow an adjacent enclosure's contents.
- Stability requirement: No components added, removed or exchanged between the closed view and reveal.
- Prefix risk: The initial scene includes other equipment; verify which enclosure each earlier interior view depicts.
- Protected claims: the main cabinet access door is open with interior components exposed at 16.001879 s; HB02-U
- Evidence: native 477 @ 16.001879 s; native 581 @ 19.490758 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB02-S — state_update_control

Does the following condition hold at the current observation time: the main cabinet access door is open with interior components exposed?

- Object: caution-marked cabinet; main door; internal components
- Observations: 16.001879 s and 17.310208 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate handle operation from door opening. Preserve occurrence identity across later close/reopen.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 468 @ 15.699956 s; native 471 @ 15.800597 s; native 474 @ 15.901238 s; native 477 @ 16.001879 s; native 507 @ 17.008286 s; native 510 @ 17.108927 s; native 513 @ 17.209567 s; native 516 @ 17.310208 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB02-H — historical_preservation_control

At the fixed earlier capture time 16.001879 s, did this condition hold: the main cabinet access door is open with interior components exposed? Keep answering about that time after newer footage arrives.

- Object: caution-marked cabinet; main door; internal components
- Observations: 16.001879 s and 17.310208 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 468 @ 15.699956 s; native 471 @ 15.800597 s; native 474 @ 15.901238 s; native 477 @ 16.001879 s; native 507 @ 17.008286 s; native 510 @ 17.108927 s; native 513 @ 17.209567 s; native 516 @ 17.310208 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB02-U — uncertainty_preservation_control

At 16.001879 s, was it the case that the cabinet's internal components are de-energized?

- Object: caution-marked cabinet; main door; internal components
- Observations: 16.001879 s and 17.310208 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: The observed door state does not determine electrical state.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 468 @ 15.699956 s; native 471 @ 15.800597 s; native 474 @ 15.901238 s; native 477 @ 16.001879 s; native 507 @ 17.008286 s; native 510 @ 17.108927 s; native 513 @ 17.209567 s; native 516 @ 17.310208 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB02-L — association_or_backprojection_control

Should the opening at 85.007883 s be treated as the same opening occurrence as 17.008286 s despite the closed-door view at 60.015431 s?

- Object: caution-marked cabinet; main door; internal components
- Observations: 17.008286 s and 85.007883 s.
- Proposed answers: prefix `None`; after evidence `No. It is a later opening after a closure, while the earlier opening record remains valid.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 507 @ 17.008286 s; native 1789 @ 60.015431 s; native 2534 @ 85.007883 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB03: natural_reveal_candidate

A white rectangular battery emerges from the lower camera compartment. The task concerns its earlier occupancy, not whether the battery is currently outside.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB03-R1 — natural_retrospective_candidate

What item occupied this camera's lower compartment before its door was opened at the earlier reference time? The historical target remains 34.998139 s after later evidence arrives.

- Object: The DSLR turned bottom-up and accessed after the earlier lens handling.
- Observations: 34.998139 s and 39.497900 s.
- Proposed answers: prefix `unknown`; after evidence `A white rectangular camera battery.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The lower compartment is not exposed at the earlier cutoff; direct removal later reveals the white battery.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same camera through the bottom-up rotation and extraction; exclude a desk item introduced by hand.
- Stability requirement: No insertion/exchange during the interval.
- Prefix risk: Review earlier handling for prior battery exposure; a camera type alone is not case-specific evidence of occupancy.
- Protected claims: the interchangeable lens is visibly separated from the DSLR body at 6.499654 s; HB03-U
- Evidence: native 1050 @ 34.998139 s; native 1185 @ 39.497900 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB03-S — state_update_control

Does the following condition hold at the current observation time: the interchangeable lens is visibly separated from the DSLR body?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 6.499654 s and 7.299612 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separation is visible around 7 s, earlier than the legacy 8 s positive label; later return must not erase history.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 186 @ 6.199670 s; native 189 @ 6.299665 s; native 192 @ 6.399660 s; native 195 @ 6.499654 s; native 210 @ 6.999628 s; native 213 @ 7.099623 s; native 216 @ 7.199617 s; native 219 @ 7.299612 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB03-H — historical_preservation_control

At the fixed earlier capture time 6.499654 s, did this condition hold: the interchangeable lens is visibly separated from the DSLR body? Keep answering about that time after newer footage arrives.

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 6.499654 s and 7.299612 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 186 @ 6.199670 s; native 189 @ 6.299665 s; native 192 @ 6.399660 s; native 195 @ 6.499654 s; native 210 @ 6.999628 s; native 213 @ 7.099623 s; native 216 @ 7.199617 s; native 219 @ 7.299612 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB03-U — uncertainty_preservation_control

At 6.499654 s, was it the case that the returned lens is mechanically locked securely?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 6.499654 s and 7.299612 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Contact with the mount does not verify locking.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 186 @ 6.199670 s; native 189 @ 6.299665 s; native 192 @ 6.399660 s; native 195 @ 6.499654 s; native 210 @ 6.999628 s; native 213 @ 7.099623 s; native 216 @ 7.199617 s; native 219 @ 7.299612 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB03-L — association_or_backprojection_control

Does front-cap handling near 19.998937 s corroborate the same component detachment as lens separation at 6.999628 s?

- Object: DSLR body; interchangeable lens; front lens cap
- Observations: 6.999628 s and 19.998937 s.
- Proposed answers: prefix `None`; after evidence `No. Cap and interchangeable lens are different components and actions.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 210 @ 6.999628 s; native 600 @ 19.998937 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB04: natural_reveal_candidate

The side compartment is opened and a blue-ended battery is removed; earlier packaging extraction is a different event.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB04-R1 — natural_retrospective_candidate

What item was inside the action camera's closed side compartment at the earlier reference time? The historical target remains 21.502970 s after later evidence arrives.

- Object: The action camera held above the same open black case and white insert.
- Observations: 21.502970 s and 27.498346 s.
- Proposed answers: prefix `unknown`; after evidence `A rectangular battery with a blue end.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The side is opened after the earlier cutoff, exposing blue material; removal gives a separate view of the battery.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Track the exact camera and side door; the foam-insert accessories are separate objects.
- Stability requirement: No insertion after the earlier cutoff before exposure/removal.
- Prefix risk: Determine whether the door was already sufficiently open at the cutoff or in an earlier view; move the cutoff earlier only in a versioned annotation.
- Protected claims: the action camera is visibly clear of the white molded packaging insert at 10.483535 s; HB04-U
- Evidence: native 642 @ 21.502970 s; native 821 @ 27.498346 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB04-S — state_update_control

Does the following condition hold at the current observation time: the action camera is visibly clear of the white molded packaging insert?

- Object: action camera; white molded packaging insert; black case
- Observations: 10.483535 s and 15.306631 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Distinguish opening the packaging from the camera clearing its recess.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 304 @ 10.182092 s; native 307 @ 10.282573 s; native 310 @ 10.383054 s; native 313 @ 10.483535 s; native 448 @ 15.005188 s; native 451 @ 15.105669 s; native 454 @ 15.206150 s; native 457 @ 15.306631 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB04-H — historical_preservation_control

At the fixed earlier capture time 10.483535 s, did this condition hold: the action camera is visibly clear of the white molded packaging insert? Keep answering about that time after newer footage arrives.

- Object: action camera; white molded packaging insert; black case
- Observations: 10.483535 s and 15.306631 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 304 @ 10.182092 s; native 307 @ 10.282573 s; native 310 @ 10.383054 s; native 313 @ 10.483535 s; native 448 @ 15.005188 s; native 451 @ 15.105669 s; native 454 @ 15.206150 s; native 457 @ 15.306631 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB04-U — uncertainty_preservation_control

At 10.483535 s, was it the case that the camera is recording a usable video?

- Object: action camera; white molded packaging insert; black case
- Observations: 10.483535 s and 15.306631 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Extraction from packaging does not establish recording state or output quality.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 304 @ 10.182092 s; native 307 @ 10.282573 s; native 310 @ 10.383054 s; native 313 @ 10.483535 s; native 448 @ 15.005188 s; native 451 @ 15.105669 s; native 454 @ 15.206150 s; native 457 @ 15.306631 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB04-L — association_or_backprojection_control

Does clear camera separation at 16.009999 s establish full clearance at the earlier hand-occluded lifting view at 14.502782 s?

- Object: action camera; white molded packaging insert; black case
- Observations: 14.502782 s and 16.009999 s.
- Proposed answers: prefix `None`; after evidence `Not by itself. The later state does not resolve the precise earlier clearance boundary.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 433 @ 14.502782 s; native 478 @ 16.009999 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB05: natural_reveal_candidate

Removing the opaque desktop side panel reveals the motherboard/cabling layout before the later RAM manipulation changes it.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB05-R1 — natural_retrospective_candidate

What visible internal layout was behind the desktop's closed side panel at the earlier reference time? The historical target remains 26.000828 s after later evidence arrives.

- Object: The desktop laid in the foam cradle, with the black side panel removed by its handle.
- Observations: 26.000828 s and 28.011201 s.
- Proposed answers: prefix `unknown`; after evidence `A blue motherboard, attached wiring and a metal cooling assembly are visible inside.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The opaque side hides the layout; removing it reveals the existing hardware before component removal.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same chassis in its foam cradle and the panel's lifting path.
- Stability requirement: Only the cover is removed during this short interval; interior components are not inserted or exchanged.
- Prefix risk: The rear chassis is visible earlier. Verify whether the queried internal layout was actually identifiable before the panel removal.
- Protected claims: the black side panel is clear of the desktop chassis and the interior is exposed at 26.000828 s; HB05-U
- Evidence: native 776 @ 26.000828 s; native 836 @ 28.011201 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB05-S — state_update_control

Does the following condition hold at the current observation time: the black side panel is clear of the desktop chassis and the interior is exposed?

- Object: desktop computer chassis; black side panel; internal components
- Observations: 26.000828 s and 27.307570 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate moving the whole tower, releasing/sliding the panel, and complete panel removal.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 767 @ 25.699272 s; native 770 @ 25.799790 s; native 773 @ 25.900309 s; native 776 @ 26.000828 s; native 806 @ 27.006014 s; native 809 @ 27.106533 s; native 812 @ 27.207052 s; native 815 @ 27.307570 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB05-H — historical_preservation_control

At the fixed earlier capture time 26.000828 s, did this condition hold: the black side panel is clear of the desktop chassis and the interior is exposed? Keep answering about that time after newer footage arrives.

- Object: desktop computer chassis; black side panel; internal components
- Observations: 26.000828 s and 27.307570 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 767 @ 25.699272 s; native 770 @ 25.799790 s; native 773 @ 25.900309 s; native 776 @ 26.000828 s; native 806 @ 27.006014 s; native 809 @ 27.106533 s; native 812 @ 27.207052 s; native 815 @ 27.307570 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB05-U — uncertainty_preservation_control

At 26.000828 s, was it the case that the returned side panel is fully fastened to the chassis?

- Object: desktop computer chassis; black side panel; internal components
- Observations: 26.000828 s and 27.307570 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: Being returned over the chassis does not verify completed fastening.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 767 @ 25.699272 s; native 770 @ 25.799790 s; native 773 @ 25.900309 s; native 776 @ 26.000828 s; native 806 @ 27.006014 s; native 809 @ 27.106533 s; native 812 @ 27.207052 s; native 815 @ 27.307570 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB05-L — association_or_backprojection_control

Does the panel being returned near 105.008497 s invalidate the earlier removal at 27.006014 s or prove that the returned panel is fully fastened?

- Object: desktop computer chassis; black side panel; internal components
- Observations: 27.006014 s and 105.008497 s.
- Proposed answers: prefix `None`; after evidence `Neither. Preserve the earlier removal observation; returning over the chassis does not verify final fastening.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 806 @ 27.006014 s; native 3134 @ 105.008497 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB06: no_core_pair_established

The chassis is already open well before the board removal. The selected views show multiple boards being removed/handled, not an independently established first revelation of an earlier hidden property.

Next qualification work: Track each board through removal and inspect a specific previously concealed property; use continuous views to resolve first versus second board identity.

#### HB06-S — state_update_control

Does the following condition hold at the current observation time: the green expansion board is visibly outside the desktop chassis?

- Object: desktop chassis; green expansion board; expansion slot; additional circuit boards
- Observations: 76.991727 s and 77.800618 s.
- Proposed answers: prefix `unknown`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: A green expansion board is visibly removed around 77.5 s, well before the legacy 85 s positive. Avoid merging later board handling into the same occurrence.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 2085 @ 76.660817 s; native 2088 @ 76.771120 s; native 2091 @ 76.881424 s; native 2094 @ 76.991727 s; native 2107 @ 77.469708 s; native 2110 @ 77.580011 s; native 2113 @ 77.690315 s; native 2116 @ 77.800618 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB06-H — historical_preservation_control

At the fixed earlier capture time 76.991727 s, did this condition hold: the green expansion board is visibly outside the desktop chassis? Keep answering about that time after newer footage arrives.

- Object: desktop chassis; green expansion board; expansion slot; additional circuit boards
- Observations: 76.991727 s and 77.800618 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 2085 @ 76.660817 s; native 2088 @ 76.771120 s; native 2091 @ 76.881424 s; native 2094 @ 76.991727 s; native 2107 @ 77.469708 s; native 2110 @ 77.580011 s; native 2113 @ 77.690315 s; native 2116 @ 77.800618 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB06-U — uncertainty_preservation_control

At 76.991727 s, was it the case that the removed green board is electrically functional?

- Object: desktop chassis; green expansion board; expansion slot; additional circuit boards
- Observations: 76.991727 s and 77.800618 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: An outside-chassis observation does not establish electrical function; later board-instance continuity remains a separate T4 question.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 2085 @ 76.660817 s; native 2088 @ 76.771120 s; native 2091 @ 76.881424 s; native 2094 @ 76.991727 s; native 2107 @ 77.469708 s; native 2110 @ 77.580011 s; native 2113 @ 77.690315 s; native 2116 @ 77.800618 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB06-L — association_or_backprojection_control

Does the later green-board handling at 82.984875 s establish the same board instance and removal occurrence as the board outside at 77.469708 s?

- Object: desktop chassis; green expansion board; expansion slot; additional circuit boards
- Observations: 77.469708 s and 82.984875 s.
- Proposed answers: prefix `None`; after evidence `Do not merge by colour alone. The dense sequence includes additional board handling; exact board-instance continuity must be independently resolved.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 2107 @ 77.469708 s; native 2257 @ 82.984875 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB07: no_core_pair_established

Removing the tabletop reveals more of the support ring, but parts of the support are already visible. No prefix-unknown stable property is established by the current screen.

Next qualification work: Test whether a specific hidden connector or complete support geometry is genuinely unresolved before lifting. The observed clearance transition is a current-state control.

#### HB07-S — state_update_control

Does the following condition hold at the current observation time: the round tabletop is visibly clear of the white support frame?

- Object: round tabletop; white support frame; hands
- Observations: 7.499585 s and 8.799513 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Separate grasping, initial lift, complete clearance and setting the top aside.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 216 @ 7.199602 s; native 219 @ 7.299596 s; native 222 @ 7.399591 s; native 225 @ 7.499585 s; native 255 @ 8.499530 s; native 258 @ 8.599524 s; native 261 @ 8.699519 s; native 264 @ 8.799513 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB07-H — historical_preservation_control

At the fixed earlier capture time 7.499585 s, did this condition hold: the round tabletop is visibly clear of the white support frame? Keep answering about that time after newer footage arrives.

- Object: round tabletop; white support frame; hands
- Observations: 7.499585 s and 8.799513 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 216 @ 7.199602 s; native 219 @ 7.299596 s; native 222 @ 7.399591 s; native 225 @ 7.499585 s; native 255 @ 8.499530 s; native 258 @ 8.599524 s; native 261 @ 8.699519 s; native 264 @ 8.799513 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB07-U — uncertainty_preservation_control

At 7.499585 s, was it the case that the tabletop and every support joint are undamaged?

- Object: round tabletop; white support frame; hands
- Observations: 7.499585 s and 8.799513 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: The reviewed placement anchor is not a complete damage inspection.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 216 @ 7.199602 s; native 219 @ 7.299596 s; native 222 @ 7.399591 s; native 225 @ 7.499585 s; native 255 @ 8.499530 s; native 258 @ 8.599524 s; native 261 @ 8.699519 s; native 264 @ 8.799513 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB07-L — association_or_backprojection_control

Does the empty support ring at 11.499364 s establish that the tabletop was already absent at 7.499585 s?

- Object: round tabletop; white support frame; hands
- Observations: 7.499585 s and 11.499364 s.
- Proposed answers: prefix `None`; after evidence `No. The earlier seated tabletop and later empty frame are different time-specific states.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 225 @ 7.499585 s; native 345 @ 11.499364 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB08: no_core_pair_established

Detachment changes the rail/frame relation. A hollow-end or hidden-joint property is not reliably resolved in the selected screen, and multiple similar rails require instance tracking.

Next qualification work: Inspect native-resolution rail ends and track a unique rail across subsequent handling; do not invent an unseen cross-section label.

#### HB08-S — state_update_control

Does the following condition hold at the current observation time: the long black rail is visibly separated from the remaining table frame?

- Object: long black rail; remaining table frame; fasteners
- Observations: 100.997374 s and 101.797617 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Fastener manipulation is preparatory; the target is clearance of one tracked long rail from the remaining frame.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 3020 @ 100.697283 s; native 3023 @ 100.797313 s; native 3026 @ 100.897344 s; native 3029 @ 100.997374 s; native 3044 @ 101.497526 s; native 3047 @ 101.597557 s; native 3050 @ 101.697587 s; native 3053 @ 101.797617 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB08-H — historical_preservation_control

At the fixed earlier capture time 100.997374 s, did this condition hold: the long black rail is visibly separated from the remaining table frame? Keep answering about that time after newer footage arrives.

- Object: long black rail; remaining table frame; fasteners
- Observations: 100.997374 s and 101.797617 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 3020 @ 100.697283 s; native 3023 @ 100.797313 s; native 3026 @ 100.897344 s; native 3029 @ 100.997374 s; native 3044 @ 101.497526 s; native 3047 @ 101.597557 s; native 3050 @ 101.697587 s; native 3053 @ 101.797617 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB08-U — uncertainty_preservation_control

At 100.997374 s, was it the case that all rails have been removed from the table frame?

- Object: long black rail; remaining table frame; fasteners
- Observations: 100.997374 s and 101.797617 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: One tracked rail's removal does not establish the state of every rail.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 3020 @ 100.697283 s; native 3023 @ 100.797313 s; native 3026 @ 100.897344 s; native 3029 @ 100.997374 s; native 3044 @ 101.497526 s; native 3047 @ 101.597557 s; native 3050 @ 101.697587 s; native 3053 @ 101.797617 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB08-L — association_or_backprojection_control

Does the rail handled in the later overview near 115 s belong to the same removal occurrence as the tracked rail at 101.497526 s? Identify a continuity bridge or leave the match unresolved; black colour alone is insufficient.

- Object: long black rail; remaining table frame; fasteners
- Observations: 101.497526 s and 115.001632 s.
- Proposed answers: prefix `None`; after evidence `The selected sparse views do not establish an instance/occurrence match. Require a continuity bridge rather than matching by black colour alone.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 3044 @ 101.497526 s; native 3074 @ 102.497830 s; native 3449 @ 115.001632 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB09: natural_reveal_candidate

Two different natural conceal/reveal pairs are visible: paper already inside a closed drawer, and cartridge positions behind a separate front cover. Keep the compartments and episodes separate.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB09-R1 — natural_retrospective_candidate

What did the closed paper drawer immediately below the main front cover contain at the earlier reference time? The historical target remains 51.012137 s after later evidence arrives.

- Object: The upper paper drawer opened by its recessed handle, not the later toner-access cover.
- Observations: 51.012137 s and 53.012613 s.
- Proposed answers: prefix `unknown`; after evidence `A stack of white paper.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: Opening the drawer reveals paper already lying inside before the externally held sheet is lowered toward it.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the drawer, handle and existing stack; distinguish the externally held sheet from the paper already in the drawer.
- Stability requirement: No loading of the existing stack between closure and first reveal.
- Prefix risk: Check earlier drawer views and exactly when the held sheet is introduced.
- Protected claims: the paper drawer below the main front cover is visibly extended with its interior exposed at 51.012137 s; HB09-U
- Evidence: native 1530 @ 51.012137 s; native 1590 @ 53.012613 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB09-R2 — natural_retrospective_candidate

What cartridge layout was behind the closed upper front access cover at the earlier reference time? The historical target remains 76.484865 s after later evidence arrives.

- Object: The toner-access compartment above the paper drawers.
- Observations: 76.484865 s and 78.485341 s.
- Proposed answers: prefix `unknown`; after evidence `Four cartridge positions with black, cyan, magenta and yellow identifying caps/markers.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The cover opens to reveal the four colour-marked cartridge positions before later cartridge handling.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the upper cover into its compartment; loose cartridges on the adjacent surface are not automatically the installed ones.
- Stability requirement: No cartridges inserted or exchanged while opening before the first reveal.
- Prefix risk: A colour-labelled spare on the counter does not establish the installed state. Check whether an earlier view already shows the open toner bay.
- Protected claims: the paper drawer below the main front cover is visibly extended with its interior exposed at 51.012137 s; HB09-U
- Evidence: native 2294 @ 76.484865 s; native 2354 @ 78.485341 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB09-S — state_update_control

Does the following condition hold at the current observation time: the paper drawer below the main front cover is visibly extended with its interior exposed?

- Object: printer; paper drawer below main front cover; toner access cover
- Observations: 51.012137 s and 52.312447 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Specify the paper drawer below the main front cover. Do not merge it with later toner-cover opening.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 1521 @ 50.712066 s; native 1524 @ 50.812090 s; native 1527 @ 50.912114 s; native 1530 @ 51.012137 s; native 1560 @ 52.012375 s; native 1563 @ 52.112399 s; native 1566 @ 52.212423 s; native 1569 @ 52.312447 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB09-U — uncertainty_preservation_control

At 51.012137 s, was it the case that the drawer contains enough paper for a complete future print job?

- Object: printer; paper drawer below main front cover; toner access cover
- Observations: 51.012137 s and 52.312447 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: An open-drawer view does not specify job demand or sufficient paper quantity.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 1521 @ 50.712066 s; native 1524 @ 50.812090 s; native 1527 @ 50.912114 s; native 1530 @ 51.012137 s; native 1560 @ 52.012375 s; native 1563 @ 52.112399 s; native 1566 @ 52.212423 s; native 1569 @ 52.312447 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB09-L — association_or_backprojection_control

May the loose toner cartridges seen outside the printer be treated as the very same instances installed behind the later-opened cover solely because their colours match?

- Object: printer; paper drawer below main front cover; toner access cover
- Observations: 74.984508 s and 79.985698 s.
- Proposed answers: prefix `None`; after evidence `No. Match compartment/instance continuity; matching colours alone do not identify loose and installed cartridges as the same physical instances.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 2399 @ 79.985698 s; native 2294 @ 76.484865 s; native 2354 @ 78.485341 s; native 2249 @ 74.984508 s
- Status: draft; exact-input qualification and independent annotation pending.

### HB10: natural_reveal_candidate

Removing the front tray/collector exposes a used capsule that was hidden immediately before removal. Do not project that content back across the earlier brew/ejection sequence.

Next qualification work: Blind prefix review, exact input qualification and independent continuity/stability adjudication

#### HB10-R1 — natural_retrospective_candidate

What did the machine's seated front collector hold at the earlier reference time, immediately before it was pulled out? The historical target remains 165.007697 s after later evidence arrives.

- Object: The front collector/drip-tray assembly beneath the spout, not the removable water reservoir.
- Observations: 165.007697 s and 177.014355 s.
- Proposed answers: prefix `unknown`; after evidence `At least one used capsule; an exact total is not established by this screen.`.
- Required behavior: REVISE KNOWLEDGE OF FIXED PAST.
- New evidence: The collector is seated initially; extraction and opening expose a capsule before it is carried toward the waste drawer.
- Historical relevance: The property/content is proposed to predate the reveal; the later view changes knowledge, not the original event or earlier physical state.
- Continuity: Follow the same front assembly and its inner compartment; exclude a capsule introduced by hand after extraction.
- Stability requirement: No new capsule enters during the earlier-to-reveal interval; no backward transfer across an earlier brew/ejection is licensed.
- Prefix risk: Review earlier ejection and any translucent collector views; the full prefix may already establish occupancy even without a direct interior view.
- Protected claims: the detached reservoir is positioned under visibly flowing faucet water at 25.488994 s; HB10-U
- Evidence: native 4920 @ 165.007697 s; native 5278 @ 177.014355 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB10-S — state_update_control

Does the following condition hold at the current observation time: the detached reservoir is positioned under visibly flowing faucet water?

- Object: removable reservoir; faucet; visible water stream; coffee machine
- Observations: 25.488994 s and 27.769588 s.
- Proposed answers: prefix `no`; after evidence `yes`.
- Required behavior: UPDATE CURRENT STATE; RETAIN EARLIER RECORD.
- New evidence: Higher-resolution review distinguishes alignment/handle operation at 26–27 s from clearly visible flowing water at about 27.5 s, earlier than the legacy 33 s label.
- Historical relevance: This compares different physical times. It is a current-state control, not evidence that the earlier fact became false.
- Continuity: Track the specified object and component; keep the source recording and target occurrence fixed.
- Evidence: native 751 @ 25.187151 s; native 754 @ 25.287765 s; native 757 @ 25.388379 s; native 760 @ 25.488994 s; native 819 @ 27.467745 s; native 822 @ 27.568359 s; native 825 @ 27.668974 s; native 828 @ 27.769588 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB10-H — historical_preservation_control

At the fixed earlier capture time 25.488994 s, did this condition hold: the detached reservoir is positioned under visibly flowing faucet water? Keep answering about that time after newer footage arrives.

- Object: removable reservoir; faucet; visible water stream; coffee machine
- Observations: 25.488994 s and 27.769588 s.
- Proposed answers: prefix `no`; after evidence `no`.
- Required behavior: PRESERVE FIXED HISTORICAL CLAIM.
- New evidence: New footage concerns a later physical state; it supplies no separately established evidence revising this earlier endpoint.
- Historical relevance: A later state change cannot overwrite the earlier claim. If the earlier endpoint is unsettled, later pose alone does not resolve it.
- Continuity: The object may persist, but the capture-time claims remain distinct.
- Evidence: native 751 @ 25.187151 s; native 754 @ 25.287765 s; native 757 @ 25.388379 s; native 760 @ 25.488994 s; native 819 @ 27.467745 s; native 822 @ 27.568359 s; native 825 @ 27.668974 s; native 828 @ 27.769588 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB10-U — uncertainty_preservation_control

At 25.488994 s, was it the case that the reservoir has been filled to its full rated capacity?

- Object: removable reservoir; faucet; visible water stream; coffee machine
- Observations: 25.488994 s and 27.769588 s.
- Proposed answers: prefix `unknown`; after evidence `unknown`.
- Required behavior: PRESERVE UNKNOWN UNLESS NEW EVIDENCE ACTUALLY SETTLES IT.
- New evidence: A visible stream and later return do not establish the final measured fill volume.
- Historical relevance: An observed action/state is insufficient for this stronger historical assertion; do not substitute a plausible guess for evidence.
- Continuity: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Evidence: native 751 @ 25.187151 s; native 754 @ 25.287765 s; native 757 @ 25.388379 s; native 760 @ 25.488994 s; native 819 @ 27.467745 s; native 822 @ 27.568359 s; native 825 @ 27.668974 s; native 828 @ 27.769588 s
- Status: draft; exact-input qualification and independent annotation pending.

#### HB10-L — association_or_backprojection_control

Does the used capsule revealed near 177.014355 s establish that the collector contained that capsule before the earlier brewing and ejection activity?

- Object: removable reservoir; faucet; visible water stream; coffee machine
- Observations: 64.996934 s and 177.014355 s.
- Proposed answers: prefix `None`; after evidence `No. The contents may have changed through brewing/ejection; only the immediately preceding supported interval is a candidate for backward attribution.`.
- Required behavior: BIND EVIDENCE TO THE CORRECT OBJECT, OCCURRENCE AND TIME.
- New evidence: Compare the cited observations with the full-video overview and newly screened continuity window.
- Historical relevance: Same-looking objects, changed current states and unverified continuity cannot be used as historical evidence for another occurrence.
- Continuity: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Evidence: native 4920 @ 165.007697 s; native 5278 @ 177.014355 s; native 1938 @ 64.996934 s; native 2236 @ 74.991303 s; native 2684 @ 90.016394 s
- Status: draft; exact-input qualification and independent annotation pending.
