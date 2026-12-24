# Transformed task review

All labels below are proposals. The exact 1 Hz packets have null gold answers until adjudication. Fixed historical targets remain unchanged. Comparison tasks are asked only after their later evidence. No post-distractor retention label has been invented.

## HA01 — controls_only

The loose battery is introduced from the desk before insertion. Its later exposure cannot establish occupancy before that insertion. Lens, cap and memory-card handling provide distinct state/attribution controls.

### HA01-S · state_update_control

Does the following condition hold at the current observation time: the interchangeable lens is visibly separated from the DSLR body?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 8.044705) s; after_evidence: input [0, 8.979360) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA01-H · historical_preservation_control

At the fixed earlier capture time 8.044704 s, did this condition hold: the interchangeable lens is visibly separated from the DSLR body? Keep answering about that time after newer footage arrives.

- Reference time: 8.044704 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 8.044705) s; after_evidence: input [0, 8.979360) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA01-U · uncertainty_preservation_control

At 8.044704 s, was it the case that the lens is mechanically locked securely to the mount?

- Reference time: 8.044704 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 8.044705) s; after_evidence: input [0, 8.979360) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA01-L · association_or_backprojection_control

Does the later front-cap handling at 16.523355 s establish another lens-body detachment, or the same type of event as the separation at 8.211607 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 16.990684) s.
- Proposed answers: None → No. Front-cap handling and lens-body separation involve different components and different actions..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA02 — retain_reveal_candidate

The first drawer opens with a white paper stack already inside. A separate lower drawer is opened afterwards. The external sheet, existing stack and two drawers must remain distinct.

### HA02-R1 · natural_retrospective_candidate

What did the first paper drawer beneath the printer's output area contain while it was still closed at the earlier reference time? The historical target remains 59.483322 s after later evidence arrives.

- Reference time: 59.483322 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 59.483323) s; after_evidence: input [0, 61.987171) s.
- Proposed answers: unknown → A stack of white paper..
- Evidence link: Track this drawer's front, handle and opening trajectory. Verify that the sheet held externally was not inserted before the reveal.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA02-S · state_update_control

Does the following condition hold at the current observation time: the large central printer LCD is visibly illuminated?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 15.564465) s; after_evidence: input [0, 15.970495) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA02-H · historical_preservation_control

At the fixed earlier capture time 15.564464 s, did this condition hold: the large central printer LCD is visibly illuminated? Keep answering about that time after newer footage arrives.

- Reference time: 15.564464 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 15.564465) s; after_evidence: input [0, 15.970495) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA02-U · uncertainty_preservation_control

At 15.564464 s, was it the case that the entire printer is electrically powered off?

- Reference time: 15.564464 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 15.564465) s; after_evidence: input [0, 15.970495) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA02-L · association_or_backprojection_control

Do illuminated side indicators at 14.989256 s establish that the large central LCD was illuminated at that same time?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 15.970495) s.
- Proposed answers: None → No. The side lights and central LCD are different components; the reviewed central display is dark in that observation..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA03 — retain_reveal_candidate

New lead outside the old 10–38 s screen: the opposite face of the round tabletop shows dark printed marks around 79 s. Earlier views show the rimmed face; the markings themselves, not their unreadable text, are the candidate property.

### HA03-S · state_update_control

Does the following condition hold at the current observation time: the round tabletop is visibly seated on the upright white support frame?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 112.008793) s; after_evidence: input [0, 117.986603) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA03-H · historical_preservation_control

At the fixed earlier capture time 112.008792 s, did this condition hold: the round tabletop is visibly seated on the upright white support frame? Keep answering about that time after newer footage arrives.

- Reference time: 112.008792 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 112.008793) s; after_evidence: input [0, 117.986603) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA03-U · uncertainty_preservation_control

At 112.008792 s, was it the case that every tabletop fastener is securely tightened?

- Reference time: 112.008792 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 112.008793) s; after_evidence: input [0, 117.986603) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA03-L · association_or_backprojection_control

Which observation supports a seated tabletop: guiding it over the frame at 115.014395 s or visible seating at 117.485668 s? Does alignment alone establish seating?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 117.986603) s.
- Proposed answers: None → The later seated observation supports the criterion; guiding/alignment alone does not settle contact or seating..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA03-R1 · natural_retrospective_candidate

At 76.976823 s, did the opposite face of the round white tabletop, whose rimmed face was visible, carry dark printed markings?

- Reference time: 76.976823 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 76.976824) s; after_evidence: input [0, 78.980559) s.
- Proposed answers: UNKNOWN → YES.
- Evidence link: Follow the same rigid tabletop through the turn; no writing or replacement is observed in the sampled transition. Verify intervening motion before admission.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA04 — retain_reveal_candidate

The caution-marked main door opens onto installed wiring/modules and a copper-wound component before detailed manipulation. Later closure, reopening and module transfer are separate occurrences.

### HA04-R1 · natural_retrospective_candidate

What visually identifiable components were behind the cabinet's main door while it was closed at the earlier reference time? The historical target remains 17.510574 s after later evidence arrives.

- Reference time: 17.510574 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 17.510575) s; after_evidence: input [0, 19.983443) s.
- Proposed answers: unknown → Wiring, electrical modules and a copper-wound component are visible inside; no powered/safe state is inferred..
- Evidence link: Follow the caution-marked door, handle and opening into this cabinet; an adjacent cabinet is not the target.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA04-S · state_update_control

Does the following condition hold at the current observation time: the main cabinet access door is open with interior components exposed?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 17.978415) s; after_evidence: input [0, 18.980929) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA04-H · historical_preservation_control

At the fixed earlier capture time 17.978414 s, did this condition hold: the main cabinet access door is open with interior components exposed? Keep answering about that time after newer footage arrives.

- Reference time: 17.978414 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 17.978415) s; after_evidence: input [0, 18.980929) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA04-U · uncertainty_preservation_control

At 17.978414 s, was it the case that the closed cabinet is electrically de-energized?

- Reference time: 17.978414 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 17.978415) s; after_evidence: input [0, 18.980929) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA04-L · association_or_backprojection_control

Should the open cabinet at 115.021750 s be merged with the opening near 18.479671 s when a closed view occurs at 80.000602 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 115.990848) s.
- Proposed answers: None → No. The intervening closure separates the later opening occurrence from the earlier one; the earlier occurrence remains in history..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA05 — controls_only

Washer contents are visible through the transparent bin before the reach. Later hand entry adds an action, not a first revelation of bin contents. ATV and lift operations support state/history controls.

### HA05-S · state_update_control

Does the following condition hold at the current observation time: a hand is inside the washer-filled clear bin?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 28.473832) s; after_evidence: input [0, 29.981270) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA05-H · historical_preservation_control

At the fixed earlier capture time 28.473831 s, did this condition hold: a hand is inside the washer-filled clear bin? Keep answering about that time after newer footage arrives.

- Reference time: 28.473831 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 28.473832) s; after_evidence: input [0, 29.981270) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA05-U · uncertainty_preservation_control

At 28.473831 s, was it the case that exactly one screw is removed from the screw bin?

- Reference time: 28.473831 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 28.473832) s; after_evidence: input [0, 29.981270) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA05-L · association_or_backprojection_control

Are the washer-bin reach at 29.478789 s and the screw-bin reach at 38.489919 s the same bin entry occurrence?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 38.992400) s.
- Proposed answers: None → No. They involve different bins and separate reaches. Broad metal-fastener wording must not merge them..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA06 — retain_reveal_candidate

The lower camera compartment is accessed after the chosen prefix, and a white battery emerges. Later side-card extraction is a separate component and episode.

### HA06-R1 · natural_retrospective_candidate

What item occupied the camera's closed lower compartment at the earlier reference time? The historical target remains 73.003813 s after later evidence arrives.

- Reference time: 73.003813 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 73.003814) s; after_evidence: input [0, 81.969783) s.
- Proposed answers: unknown → A white rectangular camera battery..
- Evidence link: Follow the same camera, compartment opening and extraction; exclude a battery introduced from the desk.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA06-S · state_update_control

Does the following condition hold at the current observation time: the rectangular battery is visibly clear of the DSLR battery compartment?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 79.988539) s; after_evidence: input [0, 81.969783) s.
- Proposed answers: unknown → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA06-H · historical_preservation_control

At the fixed earlier capture time 79.988538 s, did this condition hold: the rectangular battery is visibly clear of the DSLR battery compartment? Keep answering about that time after newer footage arrives.

- Reference time: 79.988538 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 79.988539) s; after_evidence: input [0, 81.969783) s.
- Proposed answers: unknown → unknown.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA06-U · uncertainty_preservation_control

At 79.988538 s, was it the case that the camera has no remaining electrical power?

- Reference time: 79.988538 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 79.988539) s; after_evidence: input [0, 81.969783) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA06-L · association_or_backprojection_control

Is the small memory-card handling at 105.005944 s another observation of the rectangular battery removed near 81.499657 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 105.979777) s.
- Proposed answers: None → No. Memory-card handling concerns another component and action..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA07 — retain_reveal_candidate

Side-compartment access exposes/removes a blue-ended battery. Numerous subsequent battery and mount actions create useful occurrence distractors, provided they are individually tracked.

### HA07-R1 · natural_retrospective_candidate

What item was inside the action camera's closed side compartment at the earlier reference time? The historical target remains 43.250152 s after later evidence arrives.

- Reference time: 43.250152 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 43.250153) s; after_evidence: input [0, 55.972766) s.
- Proposed answers: unknown → A rectangular battery with a blue end/edge..
- Evidence link: Track camera rotation, door opening and battery handling without confusing the foam-insert accessories with the internal battery.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA07-S · state_update_control

Does the following condition hold at the current observation time: the action camera is visibly clear of the white molded packaging insert?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 11.006071) s; after_evidence: input [0, 14.977680) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA07-H · historical_preservation_control

At the fixed earlier capture time 11.006070 s, did this condition hold: the action camera is visibly clear of the white molded packaging insert? Keep answering about that time after newer footage arrives.

- Reference time: 11.00607 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 11.006071) s; after_evidence: input [0, 14.977680) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA07-U · uncertainty_preservation_control

At 11.006070 s, was it the case that the action camera is powered on and functioning correctly?

- Reference time: 11.00607 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 11.006071) s; after_evidence: input [0, 14.977680) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA07-L · association_or_backprojection_control

Does later battery handling around 54.996692 s establish a second camera extraction from the white packaging insert?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 54.996693) s.
- Proposed answers: None → No. Battery handling is a separate activity; packaging extraction is the camera/insert relation..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA08 — defer_reveal

A used capsule becomes visible when the collector is removed, but the full prefix already includes insertion, brewing and lever activity. Occupancy may be inferable before direct exposure.

### HA08-R1 · natural_retrospective_candidate

What was stored in the machine's front collector while it was still seated at the earlier reference time? The historical target remains 124.992994 s after later evidence arrives.

- Reference time: 124.992994 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 124.992995) s; after_evidence: input [0, 132.992547) s.
- Proposed answers: unknown → Discarded capsule-like items/waste in the collector; require a close view before insisting on a capsule count..
- Evidence link: Follow the collector from the machine to the tabletop; distinguish it from the clear vessel and the water reservoir.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA08-S · state_update_control

Does the following condition hold at the current observation time: the clear vessel is tilted with its mouth over the open reservoir?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 19.498908) s; after_evidence: input [0, 20.998824) s.
- Proposed answers: unknown → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA08-H · historical_preservation_control

At the fixed earlier capture time 19.498907 s, did this condition hold: the clear vessel is tilted with its mouth over the open reservoir? Keep answering about that time after newer footage arrives.

- Reference time: 19.498907 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 19.498908) s; after_evidence: input [0, 20.998824) s.
- Proposed answers: unknown → unknown.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA08-U · uncertainty_preservation_control

At 19.498907 s, was it the case that liquid has definitely been transferred into the reservoir?

- Reference time: 19.498907 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 19.498908) s; after_evidence: input [0, 20.998824) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA08-L · association_or_backprojection_control

Do collector contents revealed near 132.492574 s establish the same contents in the initial closed-machine view, before the intervening brewing and capsule handling?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 132.992547) s.
- Proposed answers: None → No retrospective assignment is justified. Brewing/ejection may change collector contents, so the much earlier contents remain unresolved without separate evidence..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA09 — defer_reveal

The seat panel is turned, but the proposed flat-versus-ringed reverse-face distinction needs a sharper face-specific predicate and native-resolution adjudication. Keep assembly-state controls.

### HA09-R1 · natural_retrospective_candidate

What did the hidden opposite face of the perforated panel look like at the earlier reference time: raised rings around its holes, or a flatter face? The historical target remains 9.998516 s after later evidence arrives.

- Reference time: 9.998516 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 9.998517) s; after_evidence: input [0, 15.984250) s.
- Proposed answers: unknown → A flatter opposite face, rather than the raised-ring face initially presented..
- Evidence link: Follow the same panel through lifting and rotation; use visually defined faces instead of an unverified underside designation.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA09-S · state_update_control

Does the following condition hold at the current observation time: the ringed face of the perforated panel is exposed toward the camera?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 5.015979) s; after_evidence: input [0, 16.987446) s.
- Proposed answers: yes → no.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA09-H · historical_preservation_control

At the fixed earlier capture time 5.015978 s, did this condition hold: the ringed face of the perforated panel is exposed toward the camera? Keep answering about that time after newer footage arrives.

- Reference time: 5.015978 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 5.015979) s; after_evidence: input [0, 16.987446) s.
- Proposed answers: yes → yes.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA09-U · uncertainty_preservation_control

At 5.015978 s, was it the case that the visually ringed face is the panel's physical underside?

- Reference time: 5.015978 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 5.015979) s; after_evidence: input [0, 16.987446) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA09-L · association_or_backprojection_control

Is the ringed face at 14.011298 s a newly revealed face, given that it is already visible at 5.015978 s? Does visibility identify it as an underside?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 14.981055) s.
- Proposed answers: None → It is not newly revealed by that later view; underside identity remains unestablished without a face definition..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HA10 — controls_only

The cart is disassembled through wheel, basket and rail detachments. No precise hidden stable property was established in this screen. Sequential physical changes are useful backprojection controls.

### HA10-S · state_update_control

Does the following condition hold at the current observation time: the entire cart is upright?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 21.000982) s; after_evidence: input [0, 24.967834) s.
- Proposed answers: yes → no.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA10-H · historical_preservation_control

At the fixed earlier capture time 21.000981 s, did this condition hold: the entire cart is upright? Keep answering about that time after newer footage arrives.

- Reference time: 21.000981 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 21.000982) s; after_evidence: input [0, 24.967834) s.
- Proposed answers: yes → yes.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA10-U · uncertainty_preservation_control

At 21.000981 s, was it the case that all upper-basket fasteners are securely tightened?

- Reference time: 21.000981 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 21.000982) s; after_evidence: input [0, 24.967834) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HA10-L · association_or_backprojection_control

Does the joint tilt of the cart and baskets at 23.001075–24.001121 s establish upper-basket motion away from an upright frame?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 24.967834) s.
- Proposed answers: None → No support for that relative-motion claim is established; the frame tilts too. This does not prove basket separation never occurs later..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB01 — retain_reveal_candidate

Opaque machine door opens onto a belt already routed over pulleys, before belt removal. Later floor placement, rerouting and reopening support history/occurrence controls.

### HB01-R1 · natural_retrospective_candidate

What mechanical arrangement was behind the closed machine door at the earlier reference time? The historical target remains 14.986507 s after later evidence arrives.

- Reference time: 14.986507 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 14.986508) s; after_evidence: input [0, 20.974421) s.
- Proposed answers: unknown → A black drive belt routed around multiple pulleys..
- Evidence link: Follow this door into the same pulley bay and distinguish later loose-belt views.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB01-S · state_update_control

Does the following condition hold at the current observation time: the black drive belt is free of the machine pulley route?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 34.489039) s; after_evidence: input [0, 41.982292) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB01-H · historical_preservation_control

At the fixed earlier capture time 34.489038 s, did this condition hold: the black drive belt is free of the machine pulley route? Keep answering about that time after newer footage arrives.

- Reference time: 34.489038 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 34.489039) s; after_evidence: input [0, 41.982292) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB01-U · uncertainty_preservation_control

At 34.489038 s, was it the case that the machine is electrically isolated and safe to service?

- Reference time: 34.489038 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 34.489039) s; after_evidence: input [0, 41.982292) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB01-L · association_or_backprojection_control

Can the loose belt on the floor at 51.984447 s replace the direct pulley-route observation at 34.489038 s when answering whether the belt was routed at 34.489038 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 51.984448) s.
- Proposed answers: None → No. Use the earlier route observation for that fixed capture time; the later floor location is a different state..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB02 — retain_reveal_candidate

First main-door opening reveals installed wiring and modules before manipulation. A second opening after an intervening closure must retain its own occurrence identity.

### HB02-R1 · natural_retrospective_candidate

What visually identifiable components were already behind the cabinet's closed main door at the earlier reference time? The historical target remains 16.001879 s after later evidence arrives.

- Reference time: 16.001879 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 16.001880) s; after_evidence: input [0, 19.993962) s.
- Proposed answers: unknown → Wiring, electrical modules and a copper-wound component inside the cabinet..
- Evidence link: Follow the same labelled door, handle and opening; do not borrow an adjacent enclosure's contents.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB02-S · state_update_control

Does the following condition hold at the current observation time: the main cabinet access door is open with interior components exposed?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 16.001880) s; after_evidence: input [0, 17.981148) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB02-H · historical_preservation_control

At the fixed earlier capture time 16.001879 s, did this condition hold: the main cabinet access door is open with interior components exposed? Keep answering about that time after newer footage arrives.

- Reference time: 16.001879 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 16.001880) s; after_evidence: input [0, 17.981148) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB02-U · uncertainty_preservation_control

At 16.001879 s, was it the case that the cabinet's internal components are de-energized?

- Reference time: 16.001879 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 16.001880) s; after_evidence: input [0, 17.981148) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB02-L · association_or_backprojection_control

Should the opening at 85.007883 s be treated as the same opening occurrence as 17.008286 s despite the closed-door view at 60.015431 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 85.980744) s.
- Proposed answers: None → No. It is a later opening after a closure, while the earlier opening record remains valid..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB03 — retain_reveal_candidate

White battery emerges from the camera lower compartment after lens and front-cap operations. Those earlier component actions do not establish battery occupancy.

### HB03-R1 · natural_retrospective_candidate

What item occupied this camera's lower compartment before its door was opened at the earlier reference time? The historical target remains 34.998139 s after later evidence arrives.

- Reference time: 34.998139 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 34.998140) s; after_evidence: input [0, 39.997874) s.
- Proposed answers: unknown → A white rectangular camera battery..
- Evidence link: Follow the same camera through the bottom-up rotation and extraction; exclude a desk item introduced by hand.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB03-S · state_update_control

Does the following condition hold at the current observation time: the interchangeable lens is visibly separated from the DSLR body?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 6.499655) s; after_evidence: input [0, 7.999576) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB03-H · historical_preservation_control

At the fixed earlier capture time 6.499654 s, did this condition hold: the interchangeable lens is visibly separated from the DSLR body? Keep answering about that time after newer footage arrives.

- Reference time: 6.499654 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 6.499655) s; after_evidence: input [0, 7.999576) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB03-U · uncertainty_preservation_control

At 6.499654 s, was it the case that the returned lens is mechanically locked securely?

- Reference time: 6.499654 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 6.499655) s; after_evidence: input [0, 7.999576) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB03-L · association_or_backprojection_control

Does front-cap handling near 19.998937 s corroborate the same component detachment as lens separation at 6.999628 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 19.998938) s.
- Proposed answers: None → No. Cap and interchangeable lens are different components and actions..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB04 — retain_reveal_candidate

Camera removed from white insert, then its side door opens and blue-ended battery emerges. The selected prefix lies close to initial door manipulation and requires dense boundary review.

### HB04-R1 · natural_retrospective_candidate

What item was inside the action camera's closed side compartment at the earlier reference time? The historical target remains 21.502970 s after later evidence arrives.

- Reference time: 21.50297 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 21.502971) s; after_evidence: input [0, 27.967259) s.
- Proposed answers: unknown → A rectangular battery with a blue end..
- Evidence link: Track the exact camera and side door; the foam-insert accessories are separate objects.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB04-S · state_update_control

Does the following condition hold at the current observation time: the action camera is visibly clear of the white molded packaging insert?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 10.483536) s; after_evidence: input [0, 15.976506) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB04-H · historical_preservation_control

At the fixed earlier capture time 10.483535 s, did this condition hold: the action camera is visibly clear of the white molded packaging insert? Keep answering about that time after newer footage arrives.

- Reference time: 10.483535 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 10.483536) s; after_evidence: input [0, 15.976506) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB04-U · uncertainty_preservation_control

At 10.483535 s, was it the case that the camera is recording a usable video?

- Reference time: 10.483535 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 10.483536) s; after_evidence: input [0, 15.976506) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB04-L · association_or_backprojection_control

Does clear camera separation at 16.009999 s establish full clearance at the earlier hand-occluded lifting view at 14.502782 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 16.981318) s.
- Proposed answers: None → Not by itself. The later state does not resolve the precise earlier clearance boundary..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB05 — retain_reveal_candidate

Opaque side cover is removed from the chassis in the foam cradle, exposing the board, wiring and cooler before RAM work. Replacing the cover later is a new physical event.

### HB05-R1 · natural_retrospective_candidate

What visible internal layout was behind the desktop's closed side panel at the earlier reference time? The historical target remains 26.000828 s after later evidence arrives.

- Reference time: 26.000828 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 26.000829) s; after_evidence: input [0, 28.982882) s.
- Proposed answers: unknown → A blue motherboard, attached wiring and a metal cooling assembly are visible inside..
- Evidence link: Follow the same chassis in its foam cradle and the panel's lifting path.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB05-S · state_update_control

Does the following condition hold at the current observation time: the black side panel is clear of the desktop chassis and the interior is exposed?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 26.000829) s; after_evidence: input [0, 27.977696) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB05-H · historical_preservation_control

At the fixed earlier capture time 26.000828 s, did this condition hold: the black side panel is clear of the desktop chassis and the interior is exposed? Keep answering about that time after newer footage arrives.

- Reference time: 26.000828 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 26.000829) s; after_evidence: input [0, 27.977696) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB05-U · uncertainty_preservation_control

At 26.000828 s, was it the case that the returned side panel is fully fastened to the chassis?

- Reference time: 26.000828 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 26.000829) s; after_evidence: input [0, 27.977696) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB05-L · association_or_backprojection_control

Does the panel being returned near 105.008497 s invalidate the earlier removal at 27.006014 s or prove that the returned panel is fully fastened?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 105.980179) s.
- Proposed answers: None → Neither. Preserve the earlier removal observation; returning over the chassis does not verify final fastening..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB06 — retain_reveal_candidate

New lead before the old board-removal window: an opaque closed panel at 13 s is lifted at 15–16 s to reveal installed cabling, a blue board and a metal cooling assembly. This concerns interior layout; the later green-board identity ambiguity remains unresolved.

### HB06-S · state_update_control

Does the following condition hold at the current observation time: the green expansion board is visibly outside the desktop chassis?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 76.991728) s; after_evidence: input [0, 77.984458) s.
- Proposed answers: unknown → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB06-H · historical_preservation_control

At the fixed earlier capture time 76.991727 s, did this condition hold: the green expansion board is visibly outside the desktop chassis? Keep answering about that time after newer footage arrives.

- Reference time: 76.991727 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 76.991728) s; after_evidence: input [0, 77.984458) s.
- Proposed answers: unknown → unknown.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB06-U · uncertainty_preservation_control

At 76.991727 s, was it the case that the removed green board is electrically functional?

- Reference time: 76.991727 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 76.991728) s; after_evidence: input [0, 77.984458) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB06-L · association_or_backprojection_control

Does the later green-board handling at 82.984875 s establish the same board instance and removal occurrence as the board outside at 77.469708 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 82.984876) s.
- Proposed answers: None → Do not merge by colour alone. The dense sequence includes additional board handling; exact board-instance continuity must be independently resolved..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB06-R1 · natural_retrospective_candidate

At 12.979026 s, was a blue circuit board installed inside the desktop chassis covered by the black side panel in the foam cradle?

- Reference time: 12.979026 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 12.979027) s; after_evidence: input [0, 15.993984) s.
- Proposed answers: UNKNOWN → YES.
- Evidence link: Follow the chassis and cover in the foam cradle through lifting. The board is exposed before detailed interior handling; verify no earlier interior view or intervening exchange.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB07 — controls_only

The tabletop is lifted from its support, then supports are disassembled. Much of the ring/frame is already visible. No sufficiently precise previously hidden stable property was established.

### HB07-S · state_update_control

Does the following condition hold at the current observation time: the round tabletop is visibly clear of the white support frame?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 7.499586) s; after_evidence: input [0, 8.999503) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB07-H · historical_preservation_control

At the fixed earlier capture time 7.499585 s, did this condition hold: the round tabletop is visibly clear of the white support frame? Keep answering about that time after newer footage arrives.

- Reference time: 7.499585 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 7.499586) s; after_evidence: input [0, 8.999503) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB07-U · uncertainty_preservation_control

At 7.499585 s, was it the case that the tabletop and every support joint are undamaged?

- Reference time: 7.499585 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 7.499586) s; after_evidence: input [0, 8.999503) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB07-L · association_or_backprojection_control

Does the empty support ring at 11.499364 s establish that the tabletop was already absent at 7.499585 s?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 11.999337) s.
- Proposed answers: None → No. The earlier seated tabletop and later empty frame are different time-specific states..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB08 — controls_only

Long rail/frame disassembly supplies state changes and many similar-object distractors. A reliably visible hidden rail-end property and unique instance bridge were not established.

### HB08-S · state_update_control

Does the following condition hold at the current observation time: the long black rail is visibly separated from the remaining table frame?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 100.997375) s; after_evidence: input [0, 101.997679) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB08-H · historical_preservation_control

At the fixed earlier capture time 100.997374 s, did this condition hold: the long black rail is visibly separated from the remaining table frame? Keep answering about that time after newer footage arrives.

- Reference time: 100.997374 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 100.997375) s; after_evidence: input [0, 101.997679) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB08-U · uncertainty_preservation_control

At 100.997374 s, was it the case that all rails have been removed from the table frame?

- Reference time: 100.997374 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 100.997375) s; after_evidence: input [0, 101.997679) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB08-L · association_or_backprojection_control

Does the rail handled in the later overview near 115 s belong to the same removal occurrence as the tracked rail at 101.497526 s? Identify a continuity bridge or leave the match unresolved; black colour alone is insufficient.

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 115.968594) s.
- Proposed answers: None → The selected sparse views do not establish an instance/occurrence match. Require a continuity bridge rather than matching by black colour alone..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB09 — retain_reveal_candidate

Two distinct conceal/reveal episodes: existing white paper inside the first drawer and four colour-marked cartridge positions behind the upper front cover. External paper and spare cartridges require separate identities.

### HB09-R1 · natural_retrospective_candidate

What did the closed paper drawer immediately below the main front cover contain at the earlier reference time? The historical target remains 51.012137 s after later evidence arrives.

- Reference time: 51.012137 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 51.012138) s; after_evidence: input [0, 53.979511) s.
- Proposed answers: unknown → A stack of white paper..
- Evidence link: Follow the drawer, handle and existing stack; distinguish the externally held sheet from the paper already in the drawer.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB09-R2 · natural_retrospective_candidate

What cartridge layout was behind the closed upper front access cover at the earlier reference time? The historical target remains 76.484865 s after later evidence arrives.

- Reference time: 76.484865 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 76.484866) s; after_evidence: input [0, 78.985461) s.
- Proposed answers: unknown → Four cartridge positions with black, cyan, magenta and yellow identifying caps/markers..
- Evidence link: Follow the upper cover into its compartment; loose cartridges on the adjacent surface are not automatically the installed ones.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB09-S · state_update_control

Does the following condition hold at the current observation time: the paper drawer below the main front cover is visibly extended with its interior exposed?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 51.012138) s; after_evidence: input [0, 52.979273) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB09-U · uncertainty_preservation_control

At 51.012137 s, was it the case that the drawer contains enough paper for a complete future print job?

- Reference time: 51.012137 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 51.012138) s; after_evidence: input [0, 52.979273) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB09-L · association_or_backprojection_control

May the loose toner cartridges seen outside the printer be treated as the very same instances installed behind the later-opened cover solely because their colours match?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 79.985699) s.
- Proposed answers: None → No. Match compartment/instance continuity; matching colours alone do not identify loose and installed cartridges as the same physical instances..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

## HB10 — defer_reveal

Collector removal reveals a used capsule, but capsule insertion, brewing and lever activity are already in the prefix. A valid hidden-occupancy task must rule out earlier inference, and cannot target a time before that brewing sequence.

### HB10-R1 · natural_retrospective_candidate

What did the machine's seated front collector hold at the earlier reference time, immediately before it was pulled out? The historical target remains 165.007697 s after later evidence arrives.

- Reference time: 165.007697 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 165.007698) s; after_evidence: input [0, 177.986962) s.
- Proposed answers: unknown → At least one used capsule; an exact total is not established by this screen..
- Evidence link: Follow the same front assembly and its inner compartment; exclude a capsule introduced by hand after extraction.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB10-S · state_update_control

Does the following condition hold at the current observation time: the detached reservoir is positioned under visibly flowing faucet water?

- Reference time: None s; policy: `current_time_changes`.
- Queries: prefix: input [0, 25.488995) s; after_evidence: input [0, 27.970818) s.
- Proposed answers: no → yes.
- Evidence link: Track the specified object and component; keep the source recording and target occurrence fixed.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB10-H · historical_preservation_control

At the fixed earlier capture time 25.488994 s, did this condition hold: the detached reservoir is positioned under visibly flowing faucet water? Keep answering about that time after newer footage arrives.

- Reference time: 25.488994 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 25.488995) s; after_evidence: input [0, 27.970818) s.
- Proposed answers: no → no.
- Evidence link: The object may persist, but the capture-time claims remain distinct.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB10-U · uncertainty_preservation_control

At 25.488994 s, was it the case that the reservoir has been filled to its full rated capacity?

- Reference time: 25.488994 s; policy: `fixed_historical_time`.
- Queries: prefix: input [0, 25.488995) s; after_evidence: input [0, 27.970818) s.
- Proposed answers: unknown → unknown.
- Evidence link: Use the specified physical object; neither persistence nor a later pose by itself proves the stronger property.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.

### HB10-L · association_or_backprojection_control

Does the used capsule revealed near 177.014355 s establish that the collector contained that capsule before the earlier brewing and ejection activity?

- Reference time: None s; policy: `explicit_times_in_question`.
- Queries: after_evidence: input [0, 177.986962) s.
- Proposed answers: None → No. The contents may have changed through brewing/ejection; only the immediately preceding supported interval is a candidate for backward attribution..
- Evidence link: Resolve the specific component/occurrence; retain unresolved identity rather than forcing a match.
- Exact-packet gold: **unadjudicated**; follow-up and protected-claim review pending.
