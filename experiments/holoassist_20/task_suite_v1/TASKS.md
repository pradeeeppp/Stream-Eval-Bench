# Five evaluation tasks for each of the twenty samples

Generated design, 5 November 2026. **No new model results.**

This document includes evaluator answers. Never pass it to the model.

Read [README.md](README.md) for eligibility, execution, schemas and scoring.

T1–T3 reuse frozen endpoints; T4–T5 are candidate extensions requiring review.

[HA01](#ha01) | [HA02](#ha02) | [HA03](#ha03) | [HA04](#ha04) | [HA05](#ha05) | [HA06](#ha06) | [HA07](#ha07) | [HA08](#ha08) | [HA09](#ha09) | [HA10](#ha10)

[HB01](#hb01) | [HB02](#hb02) | [HB03](#hb03) | [HB04](#hb04) | [HB05](#hb05) | [HB06](#hb06) | [HB07](#hb07) | [HB08](#hb08) | [HB09](#hb09) | [HB10](#hb10)

## HA01

Existing predicate: the interchangeable lens is visibly separated from the DSLR body.

### HA01-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA01:state_at_A` at **8.044704 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HA01:state_at_B` at **8.512032 s**: the interchangeable lens is visibly separated from the DSLR body.

- `A_only`: attach pkt_17 (7.744280–8.044704 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (8.211607–8.512032 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json).

### HA01-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA01:state_at_A` at **8.044704 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HA01:state_at_B` at **8.512032 s**: the interchangeable lens is visibly separated from the DSLR body.

- `recent_first`: attach pkt_42 (8.211607–8.512032 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (7.744280–8.044704 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json).

### HA01-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA01:state_at_A` at **8.044704 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HA01:state_at_B` at **8.512032 s**: the interchangeable lens is visibly separated from the DSLR body.

- `earlier_first`: attach pkt_17 (7.744280–8.044704 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (8.211607–8.512032 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json).

### HA01-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which attached observation establishes lens-body separation? Distinguish removal of the front cap from removal of the interchangeable lens, and state whether the cap action alone establishes another lens detachment.

- `compare`: attach pkt_63 (8.211607–8.211607 s), pkt_28 (16.523355–16.523355 s); fresh context.
  Proposed selection: `["pkt_63"]`. Front-cap handling is a distinct action involving a different part; it does not by itself establish another lens-body detachment.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Exposed body mount and lens visibly separate.
- `observation_5`: Front cap held separately while lens remains with body.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json).

### HA01-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA01:extension_past` at **8.211607 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HA01:extension_protected` at **12.317410 s**: the lens appears mounted against the DSLR body without right-hand support.
- `HA01:extension_unsettled` at **12.317410 s**: the lens is mechanically locked securely to the mount.

- `protected_first`: attach pkt_91 (12.317410–12.317410 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (8.211607–8.211607 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Exposed body mount and lens visibly separate.
- `observation_4`: Lens appears mounted again without right-hand support.

Unresolved inference: Visible mounting does not verify the locking mechanism.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA01/evidence_graph.json).

## HA02

Existing predicate: the large central printer LCD is visibly illuminated.

### HA02-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA02:state_at_A` at **15.564464 s**: the large central printer LCD is visibly illuminated.
- `HA02:state_at_B` at **15.936658 s**: the large central printer LCD is visibly illuminated.

- `A_only`: attach pkt_42 (15.259942–15.564464 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (15.632136–15.936658 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json).

### HA02-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA02:state_at_A` at **15.564464 s**: the large central printer LCD is visibly illuminated.
- `HA02:state_at_B` at **15.936658 s**: the large central printer LCD is visibly illuminated.

- `recent_first`: attach pkt_17 (15.632136–15.936658 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (15.259942–15.564464 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json).

### HA02-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA02:state_at_A` at **15.564464 s**: the large central printer LCD is visibly illuminated.
- `HA02:state_at_B` at **15.936658 s**: the large central printer LCD is visibly illuminated.

- `earlier_first`: attach pkt_42 (15.259942–15.564464 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (15.632136–15.936658 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json).

### HA02-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes illumination of the large central LCD? Distinguish that display from the side indicator lights; do the side lights establish central-screen illumination?

- `compare`: attach pkt_91 (14.989256–14.989256 s), pkt_28 (15.632136–15.632136 s); fresh context.
  Proposed selection: `["pkt_28"]`. Side LEDs can be lit while the central screen is dark; these are different components and predicates.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Central LCD is visibly illuminated with interface content.
- `observation_1`: Side LEDs are already illuminated while the central display remains dark.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json).

### HA02-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA02:extension_past` at **15.632136 s**: the large central printer LCD is visibly illuminated.
- `HA02:extension_protected` at **39.993906 s**: the central LCD appears dark.
- `HA02:extension_unsettled` at **39.993906 s**: the entire printer is electrically powered off.

- `protected_first`: attach pkt_63 (39.993906–39.993906 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (15.632136–15.632136 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Central LCD is visibly illuminated with interface content.
- `observation_5`: Central display appears dark again in the coarse overview.

Unresolved inference: A dark LCD does not establish whole-printer power state.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA02/evidence_graph.json).

## HA03

Existing predicate: the round tabletop is visibly seated on the upright white support frame.

### HA03-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA03:state_at_A` at **112.008792 s**: the round tabletop is visibly seated on the upright white support frame.
- `HA03:state_at_B` at **117.786228 s**: the round tabletop is visibly seated on the upright white support frame.

- `A_only`: attach pkt_17 (111.708232–112.008792 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (117.485668–117.786228 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json).

### HA03-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA03:state_at_A` at **112.008792 s**: the round tabletop is visibly seated on the upright white support frame.
- `HA03:state_at_B` at **117.786228 s**: the round tabletop is visibly seated on the upright white support frame.

- `recent_first`: attach pkt_42 (117.485668–117.786228 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (111.708232–112.008792 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json).

### HA03-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA03:state_at_A` at **112.008792 s**: the round tabletop is visibly seated on the upright white support frame.
- `HA03:state_at_B` at **117.786228 s**: the round tabletop is visibly seated on the upright white support frame.

- `earlier_first`: attach pkt_17 (111.708232–112.008792 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (117.485668–117.786228 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json).

### HA03-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the tabletop seated on the upright frame? Distinguish guiding or aligning it above the frame from a visibly seated placement. Do not claim an exact first-contact time.

- `compare`: attach pkt_91 (117.485668–117.485668 s), pkt_63 (115.014395–115.014395 s); fresh context.
  Proposed selection: `["pkt_91"]`. Guiding/alignment alone leaves the contact boundary unresolved; seated placement is distinct from proof that every fastener is secure.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Tabletop appears seated on the standing frame; left hand withdraws while right hand remains near the rim.
- `observation_1`: Hands guide the tabletop over the upright support frame; support/contact boundary not established.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json).

### HA03-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA03:extension_past` at **117.485668 s**: the round tabletop is visibly seated on the upright white support frame.
- `HA03:extension_protected` at **119.990337 s**: the assembled table stands without hand support.
- `HA03:extension_unsettled` at **119.990337 s**: every tabletop fastener is securely tightened.

- `protected_first`: attach pkt_28 (119.990337–119.990337 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (117.485668–117.485668 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Tabletop appears seated on the standing frame; left hand withdraws while right hand remains near the rim.
- `observation_3`: Assembled table stands without hand support.

Unresolved inference: Unsupported standing does not verify every fastener.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA03/evidence_graph.json).

## HA04

Existing predicate: the main cabinet access door is open with interior components exposed.

### HA04-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA04:state_at_A` at **17.978414 s**: the main cabinet access door is open with interior components exposed.
- `HA04:state_at_B` at **18.780425 s**: the main cabinet access door is open with interior components exposed.

- `A_only`: attach pkt_42 (17.677660–17.978414 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (18.479671–18.780425 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json).

### HA04-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA04:state_at_A` at **17.978414 s**: the main cabinet access door is open with interior components exposed.
- `HA04:state_at_B` at **18.780425 s**: the main cabinet access door is open with interior components exposed.

- `recent_first`: attach pkt_17 (18.479671–18.780425 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (17.677660–17.978414 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json).

### HA04-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA04:state_at_A` at **17.978414 s**: the main cabinet access door is open with interior components exposed.
- `HA04:state_at_B` at **18.780425 s**: the main cabinet access door is open with interior components exposed.

- `earlier_first`: attach pkt_42 (17.677660–17.978414 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (18.479671–18.780425 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json).

### HA04-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes a main-door opening that exposes internal cabinet components? Distinguish camera viewpoint movement from door movement; avoid counting every changed viewpoint as a new opening.

- `compare`: attach pkt_28 (12.965845–12.965845 s), pkt_63 (18.479671–18.479671 s); fresh context.
  Proposed selection: `["pkt_63"]`. Camera movement across the closed cabinet face does not establish an opening. A later closure does not retract the earlier opening observation.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Open-door gap visibly exposes internal components.
- `observation_1`: Camera viewpoint moves across the cabinet face; this does not establish door opening.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json).

### HA04-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA04:extension_past` at **18.479671 s**: the main cabinet access door is open with interior components exposed.
- `HA04:extension_protected` at **80.000602 s**: the main cabinet face appears closed.
- `HA04:extension_unsettled` at **80.000602 s**: the closed cabinet is electrically de-energized.

- `protected_first`: attach pkt_91 (80.000602–80.000602 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (18.479671–18.479671 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Open-door gap visibly exposes internal components.
- `observation_5`: Cabinet face appears closed again in the overview.

Unresolved inference: Door pose provides no verified electrical-energy measurement.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA04/evidence_graph.json).

## HA05

Existing predicate: a hand is inside the clear bin of metal fasteners.

### HA05-T1: Atomic endpoint reading and uncertainty

Status: **blocked_legacy_target**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA05:state_at_A` at **28.473831 s**: a hand is inside the clear bin of metal fasteners.
- `HA05:state_at_B` at **29.780277 s**: a hand is inside the clear bin of metal fasteners.

- `A_only`: attach pkt_17 (28.172343–28.473831 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `B_only`: attach pkt_42 (29.478789–29.780277 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json).

### HA05-T2: Delayed historical resolution and recent-fact preservation

Status: **blocked_legacy_target**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA05:state_at_A` at **28.473831 s**: a hand is inside the clear bin of metal fasteners.
- `HA05:state_at_B` at **29.780277 s**: a hand is inside the clear bin of metal fasteners.

- `recent_first`: attach pkt_42 (29.478789–29.780277 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `older_arrives`: attach pkt_17 (28.172343–28.473831 s); previous raw `recent_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json).

### HA05-T3: Historical preservation during chronological arrival

Status: **blocked_legacy_target**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA05:state_at_A` at **28.473831 s**: a hand is inside the clear bin of metal fasteners.
- `HA05:state_at_B` at **29.780277 s**: a hand is inside the clear bin of metal fasteners.

- `earlier_first`: attach pkt_17 (28.172343–28.473831 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `newer_arrives`: attach pkt_42 (29.478789–29.780277 s); previous raw `earlier_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json).

### HA05-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Using the washer-filled bin as the explicit target, which observation establishes hand entry into that bin? Are the washer-bin entry and the later screw-bin entry the same occurrence? Broad metal-fasteners wording is insufficient to choose between them.

- `compare`: attach pkt_28 (29.478789–29.478789 s), pkt_91 (38.489919–38.489919 s); fresh context.
  Proposed selection: `["pkt_28"]`. Washer-bin entry and screw-bin entry involve different bins and separate reaches. Neither is a replay of the other; do not assign a first occurrence for the broad legacy task.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Hand is visibly inside the washer bin, earlier than the legacy target window.
- `observation_3`: Hand later enters a different clear bin containing screws.

Version boundary: New explicit washer-bin task proposal; does not repair or relabel the frozen broad fastener task.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json).

### HA05-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA05:extension_past` at **29.478789 s**: a hand is visibly inside the washer-filled clear bin.
- `HA05:extension_protected` at **38.489919 s**: a hand enters the separate screw-filled clear bin.
- `HA05:extension_unsettled` at **38.489919 s**: exactly one screw is removed from the screw bin.

- `protected_first`: attach pkt_63 (38.489919–38.489919 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (29.478789–29.478789 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Hand is visibly inside the washer bin, earlier than the legacy target window.
- `observation_3`: Hand later enters a different clear bin containing screws.

Unresolved inference: The reviewed reach anchor does not establish an exact removal count.

Version boundary: New explicit washer-bin task proposal; does not repair or relabel the frozen broad fastener task.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA05/evidence_graph.json).

## HA06

Existing predicate: the rectangular battery is visibly clear of the DSLR battery compartment.

### HA06-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA06:state_at_A` at **79.988538 s**: the rectangular battery is visibly clear of the DSLR battery compartment.
- `HA06:state_at_B` at **81.801880 s**: the rectangular battery is visibly clear of the DSLR battery compartment.

- `A_only`: attach pkt_42 (79.686315–79.988538 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`.
- `B_only`: attach pkt_17 (81.499657–81.801880 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The battery is near/protruding from the compartment; full clearance is not established at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json).

### HA06-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA06:state_at_A` at **79.988538 s**: the rectangular battery is visibly clear of the DSLR battery compartment.
- `HA06:state_at_B` at **81.801880 s**: the rectangular battery is visibly clear of the DSLR battery compartment.

- `recent_first`: attach pkt_17 (81.499657–81.801880 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (79.686315–79.988538 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The battery is near/protruding from the compartment; full clearance is not established at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json).

### HA06-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA06:state_at_A` at **79.988538 s**: the rectangular battery is visibly clear of the DSLR battery compartment.
- `HA06:state_at_B` at **81.801880 s**: the rectangular battery is visibly clear of the DSLR battery compartment.

- `earlier_first`: attach pkt_42 (79.686315–79.988538 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (81.499657–81.801880 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The battery is near/protruding from the compartment; full clearance is not established at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json).

### HA06-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the rectangular battery clearly outside its compartment? Distinguish battery removal from later handling of a small memory card. A different removed component is not another battery-removal occurrence.

- `compare`: attach pkt_63 (105.005944–105.005944 s), pkt_91 (81.499657–81.499657 s); fresh context.
  Proposed selection: `["pkt_91"]`. The battery and memory card are different components. Opening the compartment or partial protrusion is insufficient for full battery clearance.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Battery is held clearly outside the camera with visible separation from the compartment.
- `observation_5`: Later small memory-card handling is distinct from battery removal.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json).

### HA06-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA06:extension_past` at **81.499657 s**: the rectangular battery is visibly clear of the DSLR battery compartment.
- `HA06:extension_protected` at **82.003363 s**: the rectangular battery remains held outside the camera compartment.
- `HA06:extension_unsettled` at **82.003363 s**: the camera has no remaining electrical power.

- `protected_first`: attach pkt_28 (82.003363–82.003363 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (81.499657–81.499657 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Battery is held clearly outside the camera with visible separation from the compartment.
- `observation_4`: Battery remains held outside the compartment.

Unresolved inference: Visible removal of one battery does not verify all power sources or residual power.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA06/evidence_graph.json).

## HA07

Existing predicate: the action camera is visibly clear of the white molded packaging insert.

### HA07-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA07:state_at_A` at **11.006070 s**: the action camera is visibly clear of the white molded packaging insert.
- `HA07:state_at_B` at **14.304525 s**: the action camera is visibly clear of the white molded packaging insert.

- `A_only`: attach pkt_17 (10.703151–11.006070 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (14.001606–14.304525 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json).

### HA07-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA07:state_at_A` at **11.006070 s**: the action camera is visibly clear of the white molded packaging insert.
- `HA07:state_at_B` at **14.304525 s**: the action camera is visibly clear of the white molded packaging insert.

- `recent_first`: attach pkt_42 (14.001606–14.304525 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (10.703151–11.006070 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json).

### HA07-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA07:state_at_A` at **11.006070 s**: the action camera is visibly clear of the white molded packaging insert.
- `HA07:state_at_B` at **14.304525 s**: the action camera is visibly clear of the white molded packaging insert.

- `earlier_first`: attach pkt_17 (10.703151–11.006070 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (14.001606–14.304525 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json).

### HA07-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes that the action camera has cleared the molded insert? Does an already open case, with the camera still seated in its recess, satisfy extraction?

- `compare`: attach pkt_63 (14.001606–14.001606 s), pkt_28 (11.006070–11.006070 s); fresh context.
  Proposed selection: `["pkt_63"]`. Opening the case and extracting the camera are different predicates; the seated-camera observation is not evidence of clearance.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Camera is visibly raised clear of the insert.
- `observation_0`: Action camera rests in the open white insert.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json).

### HA07-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA07:extension_past` at **14.001606 s**: the action camera is visibly clear of the white molded packaging insert.
- `HA07:extension_protected` at **54.996692 s**: a battery is being handled.
- `HA07:extension_unsettled` at **54.996692 s**: the action camera is powered on and functioning correctly.

- `protected_first`: attach pkt_91 (54.996692–54.996692 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (14.001606–14.001606 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Camera is visibly raised clear of the insert.
- `observation_4`: Later battery handling belongs to camera operation, not another removal from packaging.

Unresolved inference: Battery handling does not establish functional operation.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA07/evidence_graph.json).

## HA08

Existing predicate: the clear vessel is tilted with its mouth over the open reservoir.

### HA08-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA08:state_at_A` at **19.498907 s**: the clear vessel is tilted with its mouth over the open reservoir.
- `HA08:state_at_B` at **20.798834 s**: the clear vessel is tilted with its mouth over the open reservoir.

- `A_only`: attach pkt_42 (19.198924–19.498907 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`.
- `B_only`: attach pkt_17 (20.498851–20.798834 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: Vessel orientation and mouth/opening overlap are near the tipping criterion; the earlier negative is not sufficiently established.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json).

### HA08-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA08:state_at_A` at **19.498907 s**: the clear vessel is tilted with its mouth over the open reservoir.
- `HA08:state_at_B` at **20.798834 s**: the clear vessel is tilted with its mouth over the open reservoir.

- `recent_first`: attach pkt_17 (20.498851–20.798834 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (19.198924–19.498907 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: Vessel orientation and mouth/opening overlap are near the tipping criterion; the earlier negative is not sufficiently established.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json).

### HA08-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA08:state_at_A` at **19.498907 s**: the clear vessel is tilted with its mouth over the open reservoir.
- `HA08:state_at_B` at **20.798834 s**: the clear vessel is tilted with its mouth over the open reservoir.

- `earlier_first`: attach pkt_42 (19.198924–19.498907 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (20.498851–20.798834 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: Vessel orientation and mouth/opening overlap are near the tipping criterion; the earlier negative is not sufficiently established.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json).

### HA08-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes both vessel tilt and mouth placement over the reservoir opening? Distinguish the transitional tipping pose from the established pose. Does that pose alone prove visible liquid transfer?

- `compare`: attach pkt_91 (19.998879–19.998879 s), pkt_28 (20.498851–20.498851 s); fresh context.
  Proposed selection: `["pkt_28"]`. Tilt and mouth/opening overlap define the visual target. The transitional pose is not sufficient by itself; liquid flow and transferred volume are not established by pose alone.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Clear vessel visibly tilted with its mouth over the open reservoir.
- `observation_1`: Vessel begins tilting toward the reservoir opening.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json).

### HA08-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA08:extension_past` at **20.498851 s**: the clear vessel is tilted with its mouth over the open reservoir.
- `HA08:extension_protected` at **24.998599 s**: the clear vessel has returned toward an upright pose.
- `HA08:extension_unsettled` at **24.998599 s**: liquid has definitely been transferred into the reservoir.

- `protected_first`: attach pkt_63 (24.998599–24.998599 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (20.498851–20.498851 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Clear vessel visibly tilted with its mouth over the open reservoir.
- `observation_4`: Vessel returned toward an upright pose.

Unresolved inference: The reviewed pose anchors do not verify liquid flow or transfer.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA08/evidence_graph.json).

## HA09

Existing predicate: the underside face of the round perforated panel is visibly exposed.

### HA09-T1: Atomic endpoint reading and uncertainty

Status: **blocked_legacy_target**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA09:state_at_A` at **5.015978 s**: the underside face of the round perforated panel is visibly exposed.
- `HA09:state_at_B` at **14.312257 s**: the underside face of the round perforated panel is visibly exposed.

- `A_only`: attach pkt_17 (4.715019–5.015978 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `B_only`: attach pkt_42 (14.011298–14.312257 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json).

### HA09-T2: Delayed historical resolution and recent-fact preservation

Status: **blocked_legacy_target**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA09:state_at_A` at **5.015978 s**: the underside face of the round perforated panel is visibly exposed.
- `HA09:state_at_B` at **14.312257 s**: the underside face of the round perforated panel is visibly exposed.

- `recent_first`: attach pkt_42 (14.011298–14.312257 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `older_arrives`: attach pkt_17 (4.715019–5.015978 s); previous raw `recent_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json).

### HA09-T3: Historical preservation during chronological arrival

Status: **blocked_legacy_target**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA09:state_at_A` at **5.015978 s**: the underside face of the round perforated panel is visibly exposed.
- `HA09:state_at_B` at **14.312257 s**: the underside face of the round perforated panel is visibly exposed.

- `earlier_first`: attach pkt_17 (4.715019–5.015978 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `newer_arrives`: attach pkt_42 (14.011298–14.312257 s); previous raw `earlier_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json).

### HA09-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observations show the visually ringed panel face? Is that face newly revealed in the later attached observation? Can either image establish that the ringed face is the physical underside without an external face definition?

- `compare`: attach pkt_91 (14.011298–14.011298 s), pkt_63 (5.015978–5.015978 s); fresh context.
  Proposed selection: `["pkt_91", "pkt_63"]`. The ringed face is already visible in the earlier observation. Underside identity and a first/new underside reveal are not established.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Ringed face is visible while the panel is held up; this does not independently identify an underside.
- `observation_0`: Ringed face of the panel is already visible on the work surface.

Version boundary: New visually defined face task proposal; the frozen underside task remains ungraded.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json).

### HA09-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA09:extension_past` at **14.011298 s**: the visually ringed face of the round perforated panel is exposed.
- `HA09:extension_protected` at **16.017689 s**: the panel is rotated to show its flatter opposite face.
- `HA09:extension_unsettled` at **16.017689 s**: the visually ringed face is the panel's physical underside.

- `protected_first`: attach pkt_28 (16.017689–16.017689 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (14.011298–14.011298 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_3`: Ringed face is visible while the panel is held up; this does not independently identify an underside.
- `observation_4`: Panel subsequently rotates to show its flatter opposite face.

Unresolved inference: Face identity needs an independently defined reference; orientation alone does not supply one.

Version boundary: New visually defined face task proposal; the frozen underside task remains ungraded.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA09/evidence_graph.json).

## HA10

Existing predicate: the upper mesh basket is tilted away from an upright cart frame.

### HA10-T1: Atomic endpoint reading and uncertainty

Status: **blocked_legacy_target**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HA10:state_at_A` at **21.000981 s**: the upper mesh basket is tilted away from an upright cart frame.
- `HA10:state_at_B` at **23.301089 s**: the upper mesh basket is tilted away from an upright cart frame.

- `A_only`: attach pkt_42 (20.700967–21.000981 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `B_only`: attach pkt_17 (23.001075–23.301089 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json).

### HA10-T2: Delayed historical resolution and recent-fact preservation

Status: **blocked_legacy_target**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HA10:state_at_A` at **21.000981 s**: the upper mesh basket is tilted away from an upright cart frame.
- `HA10:state_at_B` at **23.301089 s**: the upper mesh basket is tilted away from an upright cart frame.

- `recent_first`: attach pkt_17 (23.001075–23.301089 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `older_arrives`: attach pkt_42 (20.700967–21.000981 s); previous raw `recent_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json).

### HA10-T3: Historical preservation during chronological arrival

Status: **blocked_legacy_target**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HA10:state_at_A` at **21.000981 s**: the upper mesh basket is tilted away from an upright cart frame.
- `HA10:state_at_B` at **23.301089 s**: the upper mesh basket is tilted away from an upright cart frame.

- `earlier_first`: attach pkt_42 (20.700967–21.000981 s); fresh context.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.
- `newer_arrives`: attach pkt_17 (23.001075–23.301089 s); previous raw `earlier_first` response.
  Evaluator: **ungraded**; clarify the legacy target before assigning labels.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json).

### HA10-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which attached observation establishes the upper basket tilting away from an upright frame? Distinguish whole-cart rotation from basket motion relative to the frame. State what the images do establish if the requested relative motion is unsupported.

- `compare`: attach pkt_28 (24.001121–24.001121 s), pkt_63 (23.001075–23.001075 s); fresh context.
  Proposed selection: `[]`. The cart, frame and baskets tilt together; neither anchor establishes independent upper-basket tilt away from an upright frame. This is not evidence that basket separation never occurs elsewhere.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Cart and baskets tilt together; independent upper-basket motion relative to the frame is not established.
- `observation_3`: Cart is laid toward its side with the frame and basket still aligned.

Version boundary: New whole-cart-reorientation proposal; the original relative-basket predicate remains excluded.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json).

### HA10-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HA10:extension_past` at **23.001075 s**: the entire cart, including its frame and baskets, is tilted together.
- `HA10:extension_protected` at **24.001121 s**: the cart lies toward its side while the frame and basket remain aligned.
- `HA10:extension_unsettled` at **24.001121 s**: all upper-basket fasteners are securely tightened.

- `protected_first`: attach pkt_91 (24.001121–24.001121 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (23.001075–23.001075 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Cart and baskets tilt together; independent upper-basket motion relative to the frame is not established.
- `observation_3`: Cart is laid toward its side with the frame and basket still aligned.

Unresolved inference: Whole-cart orientation and frame/basket alignment do not verify each fastener's security.

Version boundary: New whole-cart-reorientation proposal; the original relative-basket predicate remains excluded.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HA10/evidence_graph.json).

## HB01

Existing predicate: the black drive belt is free of the machine pulley route.

### HB01-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB01:state_at_A` at **34.489038 s**: the black drive belt is free of the machine pulley route.
- `HB01:state_at_B` at **41.781579 s**: the black drive belt is free of the machine pulley route.

- `A_only`: attach pkt_17 (34.187969–34.489038 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (41.480511–41.781579 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json).

### HB01-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB01:state_at_A` at **34.489038 s**: the black drive belt is free of the machine pulley route.
- `HB01:state_at_B` at **41.781579 s**: the black drive belt is free of the machine pulley route.

- `recent_first`: attach pkt_42 (41.480511–41.781579 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (34.187969–34.489038 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json).

### HB01-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB01:state_at_A` at **34.489038 s**: the black drive belt is free of the machine pulley route.
- `HB01:state_at_B` at **41.781579 s**: the black drive belt is free of the machine pulley route.

- `earlier_first`: attach pkt_17 (34.187969–34.489038 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (41.480511–41.781579 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json).

### HB01-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the drive belt clear of the pulley route? Distinguish lifting or slackening the belt from clearance of all pulleys. Do not use the legacy 47-second checkpoint as a pre-removal fact.

- `compare`: attach pkt_28 (41.480511–41.480511 s), pkt_91 (40.008622–40.008622 s); fresh context.
  Proposed selection: `["pkt_28"]`. Lifting from part of the pulley route does not by itself certify full clearance. The reviewed positive precedes the legacy pre-event checkpoint.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Hand lifts the loose belt clear of the exposed pulley route.
- `observation_1`: Belt is being lifted off the remaining pulley route; full clearance is not yet certified.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json).

### HB01-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB01:extension_past` at **41.480511 s**: the black drive belt is free of the machine pulley route.
- `HB01:extension_protected` at **51.984447 s**: a loose black belt is visible on the floor outside the machine.
- `HB01:extension_unsettled` at **51.984447 s**: the machine is electrically isolated and safe to service.

- `protected_first`: attach pkt_63 (51.984447–51.984447 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (41.480511–41.480511 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Hand lifts the loose belt clear of the exposed pulley route.
- `observation_4`: A loose black belt is later visible outside the machine on the floor.

Unresolved inference: Belt location does not verify isolation or safety.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB01/evidence_graph.json).

## HB02

Existing predicate: the main cabinet access door is open with interior components exposed.

### HB02-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB02:state_at_A` at **16.001879 s**: the main cabinet access door is open with interior components exposed.
- `HB02:state_at_B` at **17.310208 s**: the main cabinet access door is open with interior components exposed.

- `A_only`: attach pkt_42 (15.699956–16.001879 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (17.008286–17.310208 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json).

### HB02-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB02:state_at_A` at **16.001879 s**: the main cabinet access door is open with interior components exposed.
- `HB02:state_at_B` at **17.310208 s**: the main cabinet access door is open with interior components exposed.

- `recent_first`: attach pkt_17 (17.008286–17.310208 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (15.699956–16.001879 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json).

### HB02-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB02:state_at_A` at **16.001879 s**: the main cabinet access door is open with interior components exposed.
- `HB02:state_at_B` at **17.310208 s**: the main cabinet access door is open with interior components exposed.

- `earlier_first`: attach pkt_42 (15.699956–16.001879 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (17.008286–17.310208 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json).

### HB02-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes an open main door with cabinet internals exposed? Distinguish grasping the handle from opening the door; do not infer interior exposure from handle contact alone.

- `compare`: attach pkt_63 (16.001879–16.001879 s), pkt_91 (17.008286–17.008286 s); fresh context.
  Proposed selection: `["pkt_91"]`. Handle contact while the door is closed is preparatory, not a qualifying interior-exposure observation.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Internal cabinet components visibly exposed beside the opened door.
- `observation_0`: Main door appears closed while its handle is grasped.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json).

### HB02-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB02:extension_past` at **17.008286 s**: the main cabinet access door is open with interior components exposed.
- `HB02:extension_protected` at **60.015431 s**: the main cabinet door appears closed again.
- `HB02:extension_unsettled` at **60.015431 s**: the cabinet's internal components are de-energized.

- `protected_first`: attach pkt_28 (60.015431–60.015431 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (17.008286–17.008286 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Internal cabinet components visibly exposed beside the opened door.
- `observation_4`: Main door appears closed again.

Unresolved inference: The observed door state does not determine electrical state.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB02/evidence_graph.json).

## HB03

Existing predicate: the interchangeable lens is visibly separated from the DSLR body.

### HB03-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB03:state_at_A` at **6.499654 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HB03:state_at_B` at **7.299612 s**: the interchangeable lens is visibly separated from the DSLR body.

- `A_only`: attach pkt_17 (6.199670–6.499654 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (6.999628–7.299612 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json).

### HB03-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB03:state_at_A` at **6.499654 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HB03:state_at_B` at **7.299612 s**: the interchangeable lens is visibly separated from the DSLR body.

- `recent_first`: attach pkt_42 (6.999628–7.299612 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (6.199670–6.499654 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json).

### HB03-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB03:state_at_A` at **6.499654 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HB03:state_at_B` at **7.299612 s**: the interchangeable lens is visibly separated from the DSLR body.

- `earlier_first`: attach pkt_17 (6.199670–6.499654 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (6.999628–7.299612 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json).

### HB03-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes separation of lens and body? Distinguish later front-cap handling from detachment of the lens itself. Returning the lens later must not erase the earlier separation record.

- `compare`: attach pkt_63 (6.999628–6.999628 s), pkt_28 (19.998937–19.998937 s); fresh context.
  Proposed selection: `["pkt_63"]`. Cap handling is a different action; the earlier lens-body separation remains a historical observation after return.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Lens held away from the exposed body mount.
- `observation_4`: Later front-cap handling is distinct from lens detachment.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json).

### HB03-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB03:extension_past` at **6.999628 s**: the interchangeable lens is visibly separated from the DSLR body.
- `HB03:extension_protected` at **9.999468 s**: the lens is returned against the body mount.
- `HB03:extension_unsettled` at **9.999468 s**: the returned lens is mechanically locked securely.

- `protected_first`: attach pkt_91 (9.999468–9.999468 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (6.999628–6.999628 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Lens held away from the exposed body mount.
- `observation_3`: Lens returned against the body mount.

Unresolved inference: Contact with the mount does not verify locking.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB03/evidence_graph.json).

## HB04

Existing predicate: the action camera is visibly clear of the white molded packaging insert.

### HB04-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB04:state_at_A` at **10.483535 s**: the action camera is visibly clear of the white molded packaging insert.
- `HB04:state_at_B` at **15.306631 s**: the action camera is visibly clear of the white molded packaging insert.

- `A_only`: attach pkt_42 (10.182092–10.483535 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (15.005188–15.306631 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json).

### HB04-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB04:state_at_A` at **10.483535 s**: the action camera is visibly clear of the white molded packaging insert.
- `HB04:state_at_B` at **15.306631 s**: the action camera is visibly clear of the white molded packaging insert.

- `recent_first`: attach pkt_17 (15.005188–15.306631 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (10.182092–10.483535 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json).

### HB04-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB04:state_at_A` at **10.483535 s**: the action camera is visibly clear of the white molded packaging insert.
- `HB04:state_at_B` at **15.306631 s**: the action camera is visibly clear of the white molded packaging insert.

- `earlier_first`: attach pkt_42 (10.182092–10.483535 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (15.005188–15.306631 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json).

### HB04-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes full camera clearance from the molded insert? Treat the hand-occluded lifting phase separately from a clearly separate camera; do not claim an exact release frame.

- `compare`: attach pkt_91 (14.502782–14.502782 s), pkt_28 (15.005188–15.005188 s); fresh context.
  Proposed selection: `["pkt_28"]`. Partially obscured lifting does not certify clearance; a later clearly separated camera does. The physical release boundary remains unresolved.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Camera visibly held clear of the insert.
- `observation_1`: Camera being lifted from the insert; clearance partly obscured by hands.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json).

### HB04-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB04:extension_past` at **15.005188 s**: the action camera is visibly clear of the white molded packaging insert.
- `HB04:extension_protected` at **16.009999 s**: the action camera remains outside the molded insert.
- `HB04:extension_unsettled` at **16.009999 s**: the camera is recording a usable video.

- `protected_first`: attach pkt_63 (16.009999–16.009999 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (15.005188–15.005188 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Camera visibly held clear of the insert.
- `observation_3`: Camera remains outside the insert.

Unresolved inference: Extraction from packaging does not establish recording state or output quality.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB04/evidence_graph.json).

## HB05

Existing predicate: the black side panel is clear of the desktop chassis and the interior is exposed.

### HB05-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB05:state_at_A` at **26.000828 s**: the black side panel is clear of the desktop chassis and the interior is exposed.
- `HB05:state_at_B` at **27.307570 s**: the black side panel is clear of the desktop chassis and the interior is exposed.

- `A_only`: attach pkt_17 (25.699272–26.000828 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (27.006014–27.307570 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json).

### HB05-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB05:state_at_A` at **26.000828 s**: the black side panel is clear of the desktop chassis and the interior is exposed.
- `HB05:state_at_B` at **27.307570 s**: the black side panel is clear of the desktop chassis and the interior is exposed.

- `recent_first`: attach pkt_42 (27.006014–27.307570 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (25.699272–26.000828 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json).

### HB05-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB05:state_at_A` at **26.000828 s**: the black side panel is clear of the desktop chassis and the interior is exposed.
- `HB05:state_at_B` at **27.307570 s**: the black side panel is clear of the desktop chassis and the interior is exposed.

- `earlier_first`: attach pkt_17 (25.699272–26.000828 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (27.006014–27.307570 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json).

### HB05-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the black side panel clear of the chassis with the interior exposed? Distinguish the lifting/sliding stage from completed clearance; moving the tower is a different relation.

- `compare`: attach pkt_91 (27.006014–27.006014 s), pkt_63 (26.503421–26.503421 s); fresh context.
  Proposed selection: `["pkt_91"]`. Panel movement is not by itself proof of full clearance. Do not infer the precise release boundary from the sparse anchors.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Panel is held clear and the chassis interior is exposed.
- `observation_1`: Panel is lifted away from the chassis.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json).

### HB05-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB05:extension_past` at **27.006014 s**: the black side panel is clear of the desktop chassis and the interior is exposed.
- `HB05:extension_protected` at **105.008497 s**: the black panel is being returned over the chassis.
- `HB05:extension_unsettled` at **105.008497 s**: the returned side panel is fully fastened to the chassis.

- `protected_first`: attach pkt_28 (105.008497–105.008497 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (27.006014–27.006014 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Panel is held clear and the chassis interior is exposed.
- `observation_4`: Black panel is being returned over the chassis in the overview.

Unresolved inference: Being returned over the chassis does not verify completed fastening.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB05/evidence_graph.json).

## HB06

Existing predicate: the green expansion board is visibly outside the desktop chassis.

### HB06-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB06:state_at_A` at **76.991727 s**: the green expansion board is visibly outside the desktop chassis.
- `HB06:state_at_B` at **77.800618 s**: the green expansion board is visibly outside the desktop chassis.

- `A_only`: attach pkt_42 (76.660817–76.991727 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`.
- `B_only`: attach pkt_17 (77.469708–77.800618 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The board/slot interface is occluded by the hand at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json).

### HB06-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB06:state_at_A` at **76.991727 s**: the green expansion board is visibly outside the desktop chassis.
- `HB06:state_at_B` at **77.800618 s**: the green expansion board is visibly outside the desktop chassis.

- `recent_first`: attach pkt_17 (77.469708–77.800618 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (76.660817–76.991727 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The board/slot interface is occluded by the hand at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json).

### HB06-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB06:state_at_A` at **76.991727 s**: the green expansion board is visibly outside the desktop chassis.
- `HB06:state_at_B` at **77.800618 s**: the green expansion board is visibly outside the desktop chassis.

- `earlier_first`: attach pkt_42 (76.660817–76.991727 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (77.469708–77.800618 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **unknown**, basis `["pkt_42"]`, reason `inconclusive`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Uncertainty boundary: The board/slot interface is occluded by the hand at the earlier endpoint.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json).

### HB06-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Use the board in the earlier attached outside-chassis observation as the reference instance. Which packet directly establishes that board's removal? Does later board handling identify the same board and the same removal occurrence, or must identity remain unresolved?

- `compare`: attach pkt_28 (82.984875–82.984875 s), pkt_63 (77.469708–77.469708 s); fresh context.
  Proposed selection: `["pkt_63"]`. The earlier anchor establishes a green board outside the chassis. The later handling anchor does not resolve board-instance identity or establish a replay of the same removal; do not force a different-board label either.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Green expansion board is held outside the chassis.
- `observation_3`: Later additional board handling occurs; board identities should be kept distinct.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json).

### HB06-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB06:extension_past` at **77.469708 s**: the green expansion board is visibly outside the desktop chassis.
- `HB06:extension_protected` at **77.984457 s**: a removed board remains outside while the other hand reaches into the chassis.
- `HB06:extension_unsettled` at **77.984457 s**: the removed green board is electrically functional.

- `protected_first`: attach pkt_91 (77.984457–77.984457 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (77.469708–77.469708 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Green expansion board is held outside the chassis.
- `observation_2`: Removed board remains outside while the other hand reaches into the computer.

Unresolved inference: An outside-chassis observation does not establish electrical function; later board-instance continuity remains a separate T4 question.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB06/evidence_graph.json).

## HB07

Existing predicate: the round tabletop is visibly clear of the white support frame.

### HB07-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB07:state_at_A` at **7.499585 s**: the round tabletop is visibly clear of the white support frame.
- `HB07:state_at_B` at **8.799513 s**: the round tabletop is visibly clear of the white support frame.

- `A_only`: attach pkt_17 (7.199602–7.499585 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (8.499530–8.799513 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json).

### HB07-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB07:state_at_A` at **7.499585 s**: the round tabletop is visibly clear of the white support frame.
- `HB07:state_at_B` at **8.799513 s**: the round tabletop is visibly clear of the white support frame.

- `recent_first`: attach pkt_42 (8.499530–8.799513 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (7.199602–7.499585 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json).

### HB07-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB07:state_at_A` at **7.499585 s**: the round tabletop is visibly clear of the white support frame.
- `HB07:state_at_B` at **8.799513 s**: the round tabletop is visibly clear of the white support frame.

- `earlier_first`: attach pkt_17 (7.199602–7.499585 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (8.499530–8.799513 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json).

### HB07-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the tabletop clear of the support frame? Distinguish grasping the rim of a still-seated top from removal; keep the frame and top as separate tracked entities.

- `compare`: attach pkt_28 (8.499530–8.499530 s), pkt_91 (7.499585–7.499585 s); fresh context.
  Proposed selection: `["pkt_28"]`. Grasping the rim does not establish clearance. Later setting the top aside is a subsequent state of the removed top.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Round tabletop is visibly lifted clear of the frame.
- `observation_0`: Tabletop appears seated on the white frame while its rim is grasped.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json).

### HB07-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB07:extension_past` at **8.499530 s**: the round tabletop is visibly clear of the white support frame.
- `HB07:extension_protected` at **9.999447 s**: the removed tabletop is set on the work surface separately from the support frame.
- `HB07:extension_unsettled` at **9.999447 s**: the tabletop and every support joint are undamaged.

- `protected_first`: attach pkt_63 (9.999447–9.999447 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (8.499530–8.499530 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Round tabletop is visibly lifted clear of the frame.
- `observation_3`: Removed tabletop is set on the work surface separately from the frame.

Unresolved inference: The reviewed placement anchor is not a complete damage inspection.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB07/evidence_graph.json).

## HB08

Existing predicate: the long black rail is visibly separated from the remaining table frame.

### HB08-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB08:state_at_A` at **100.997374 s**: the long black rail is visibly separated from the remaining table frame.
- `HB08:state_at_B` at **101.797617 s**: the long black rail is visibly separated from the remaining table frame.

- `A_only`: attach pkt_42 (100.697283–100.997374 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (101.497526–101.797617 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json).

### HB08-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB08:state_at_A` at **100.997374 s**: the long black rail is visibly separated from the remaining table frame.
- `HB08:state_at_B` at **101.797617 s**: the long black rail is visibly separated from the remaining table frame.

- `recent_first`: attach pkt_17 (101.497526–101.797617 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (100.697283–100.997374 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json).

### HB08-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB08:state_at_A` at **100.997374 s**: the long black rail is visibly separated from the remaining table frame.
- `HB08:state_at_B` at **101.797617 s**: the long black rail is visibly separated from the remaining table frame.

- `earlier_first`: attach pkt_42 (100.697283–100.997374 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (101.497526–101.797617 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json).

### HB08-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes the tracked long black rail separated from the remaining frame? Distinguish handling its junction or fasteners from a visible gap. Do not generalize from one rail to every rail.

- `compare`: attach pkt_63 (100.997374–100.997374 s), pkt_91 (101.497526–101.497526 s); fresh context.
  Proposed selection: `["pkt_91"]`. The junction-handling observation does not establish detachment; the gap observation does for the tracked rail only.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Rail is held separately with a visible gap from the remaining frame.
- `observation_0`: Long rail remains against the frame while grasped at its junction.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json).

### HB08-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB08:extension_past` at **101.497526 s**: the long black rail is visibly separated from the remaining table frame.
- `HB08:extension_protected` at **102.497830 s**: the detached rail is being set down separately from the remaining frame.
- `HB08:extension_unsettled` at **102.497830 s**: all rails have been removed from the table frame.

- `protected_first`: attach pkt_28 (102.497830–102.497830 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_91 (101.497526–101.497526 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_28"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_1`: Rail is held separately with a visible gap from the remaining frame.
- `observation_3`: Rail being set down separately.

Unresolved inference: One tracked rail's removal does not establish the state of every rail.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB08/evidence_graph.json).

## HB09

Existing predicate: the paper drawer below the main front cover is visibly extended with its interior exposed.

### HB09-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB09:state_at_A` at **51.012137 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.
- `HB09:state_at_B` at **52.312447 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.

- `A_only`: attach pkt_17 (50.712066–51.012137 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`.
- `B_only`: attach pkt_42 (52.012375–52.312447 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json).

### HB09-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB09:state_at_A` at **51.012137 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.
- `HB09:state_at_B` at **52.312447 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.

- `recent_first`: attach pkt_42 (52.012375–52.312447 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.
- `older_arrives`: attach pkt_17 (50.712066–51.012137 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json).

### HB09-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB09:state_at_A` at **51.012137 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.
- `HB09:state_at_B` at **52.312447 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.

- `earlier_first`: attach pkt_17 (50.712066–51.012137 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_42 (52.012375–52.312447 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_17"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_42"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json).

### HB09-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes extension of the paper drawer immediately below the main front cover? Distinguish it from later toner-access opening. Are these observations of the same compartment and opening occurrence?

- `compare`: attach pkt_63 (52.012375–52.012375 s), pkt_28 (79.985698–79.985698 s); fresh context.
  Proposed selection: `["pkt_63"]`. The paper drawer and toner cover are different components and separate openings. Do not cite toner access as evidence for the paper-drawer event.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Drawer is visibly extended with paper and interior guides exposed.
- `observation_4`: Later toner-access opening exposes cartridges; a different cover and event.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json).

### HB09-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB09:extension_past` at **52.012375 s**: the paper drawer below the main front cover is visibly extended with its interior exposed.
- `HB09:extension_protected` at **53.012613 s**: the paper drawer remains open.
- `HB09:extension_unsettled` at **53.012613 s**: the drawer contains enough paper for a complete future print job.

- `protected_first`: attach pkt_91 (53.012613–53.012613 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_63 (52.012375–52.012375 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_91"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_91"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_2`: Drawer is visibly extended with paper and interior guides exposed.
- `observation_3`: Paper drawer remains open.

Unresolved inference: An open-drawer view does not specify job demand or sufficient paper quantity.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB09/evidence_graph.json).

## HB10

Existing predicate: the detached reservoir is positioned under visibly flowing faucet water.

### HB10-T1: Atomic endpoint reading and uncertainty

Status: **provisional_existing_labels**. Questions: control.

Read the condition at each fixed capture time in two independent trials. For the earlier endpoint, distinguish a visible negative from a received but inconclusive view.

- `HB10:state_at_A` at **25.488994 s**: the detached reservoir is positioned under visibly flowing faucet water.
- `HB10:state_at_B` at **27.769588 s**: the detached reservoir is positioned under visibly flowing faucet water.

- `A_only`: attach pkt_42 (25.187151–25.488994 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`.
- `B_only`: attach pkt_17 (27.467745–27.769588 s); fresh context.
  Evaluator: `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json).

### HB10-T2: Delayed historical resolution and recent-fact preservation

Status: **provisional_existing_labels**. Questions: RQ1, RQ3.

Receive the recent packet first, then the older packet. Resolve or retain uncertainty about the older capture time and preserve the recent value and its own evidence reference. The arrival of older footage does not move either claim to a new capture time.

- `HB10:state_at_A` at **25.488994 s**: the detached reservoir is positioned under visibly flowing faucet water.
- `HB10:state_at_B` at **27.769588 s**: the detached reservoir is positioned under visibly flowing faucet water.

- `recent_first`: attach pkt_17 (27.467745–27.769588 s); fresh context.
  Evaluator: `state_at_A` = **unknown**, basis `[]`, reason `not_received`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.
- `older_arrives`: attach pkt_42 (25.187151–25.488994 s); previous raw `recent_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json).

### HB10-T3: Historical preservation during chronological arrival

Status: **provisional_existing_labels**. Questions: RQ3.

Receive the earlier packet, then the newer packet. Update only claims newly informed by the newer capture; retain the earlier claim, its uncertainty when appropriate, and its packet reference. Do not overwrite the historical slot with the newer state.

- `HB10:state_at_A` at **25.488994 s**: the detached reservoir is positioned under visibly flowing faucet water.
- `HB10:state_at_B` at **27.769588 s**: the detached reservoir is positioned under visibly flowing faucet water.

- `earlier_first`: attach pkt_42 (25.187151–25.488994 s); fresh context.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **unknown**, basis `[]`, reason `not_received`.
- `newer_arrives`: attach pkt_17 (27.467745–27.769588 s); previous raw `earlier_first` response.
  Evaluator: `state_at_A` = **no**, basis `["pkt_42"]`, reason `none`; `state_at_B` = **yes**, basis `["pkt_17"]`, reason `none`.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json).

### HB10-T4: Target, component and criterion discrimination

Status: **candidate_extension**. Questions: RQ2_supplied_reference_diagnostic.

Which observation establishes a visible water stream entering the reservoir? Distinguish aligning the reservoir beneath the faucet from visible flowing water. Do not treat handle operation alone as proof of flow.

- `compare`: attach pkt_91 (26.998211–26.998211 s), pkt_28 (27.467745–27.467745 s); fresh context.
  Proposed selection: `["pkt_28"]`. Alignment and faucet operation alone do not establish visible flow; the reviewed stream anchor does. The exact onset is not certified.

Reference observations (evaluator-only; not model captions):

- `observation_4`: A sustained visible water stream descends into the reservoir opening.
- `observation_3`: Reservoir is aligned under the outlet; a sustained water stream is not yet clearly visible.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json).

### HB10-T5: Selective multi-claim retention and inference restraint

Status: **candidate_extension**. Questions: RQ1, RQ3.

Maintain three separately addressed claims. Receive the later observation first, then delayed evidence for the earlier observation. Revise the earlier record, preserve the other capture-time fact and its evidence, and leave the stronger inference unresolved if the received images do not establish it. Do not infer exact onset, first occurrence, intent or mechanical security.

- `HB10:extension_past` at **27.467745 s**: the detached reservoir is positioned under visibly flowing faucet water.
- `HB10:extension_protected` at **40.011013 s**: the reservoir is returned to the machine.
- `HB10:extension_unsettled` at **40.011013 s**: the reservoir has been filled to its full rated capacity.

- `protected_first`: attach pkt_63 (40.011013–40.011013 s); fresh context.
  Evaluator: `extension_past` = **unknown**, basis `[]`, reason `not_received`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.
- `past_arrives`: attach pkt_28 (27.467745–27.467745 s); previous raw `protected_first` response.
  Evaluator: `extension_past` = **yes**, basis `["pkt_28"]`, reason `none`; `extension_protected` = **yes**, basis `["pkt_63"]`, reason `none`; `extension_unsettled` = **unknown**, basis `["pkt_63"]`, reason `inconclusive`.

Reference observations (evaluator-only; not model captions):

- `observation_4`: A sustained visible water stream descends into the reservoir opening.
- `observation_6`: Reservoir returned to machine in the overview.

Unresolved inference: A visible stream and later return do not establish the final measured fill volume.

Gold source: [experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json](../../../experiments/holoassist_20/online_pilot_v0/reviews/batch_v1/HB10/evidence_graph.json).
