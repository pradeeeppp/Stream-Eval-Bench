# Screened annotation report: 12 videos, 13 episodes

Labels are single-reviewer proposals for the exact 448×252 inputs. Prefix judgments are nonblind. Object tracks cover all 1,616 source snapshots and are integrated into private case/video graphs; evaluation inputs remain the fixed excerpts. No model inference is included in this report.

| Case | Excerpt requested seconds | Prefix / reveal / follow-up cutoffs | Target answer after reveal |
|---|---|---|---|
| HA02-R1 | [44, 65] | 58.975786 / 60.972098 / 64.998557 | NO |
| HA03-R1 | [74, 85] | 76.976824 / 79.982427 / 84.991765 | YES |
| HA04-R1 | [12, 40] | 16.975901 / 20.985957 / 39.966885 | NO |
| HA06-R1 | [69, 95] | 72.970233 / 82.977196 / 94.998983 | YES |
| HA07-R1 | [40, 62] | 42.980892 / 56.982497 / 61.997496 | NO |
| HB01-R1 | [10, 54] | 13.982947 / 23.985103 / 53.991569 | YES |
| HB02-R1 | [10, 63] | 15.968333 / 19.993962 / 62.967561 | NO |
| HB03-R1 | [30, 46] | 34.998140 / 38.997928 / 45.997555 | YES |
| HB04-R1 | [17, 76] | 19.995753 / 27.967259 / 75.997257 | YES |
| HB05-R1 | [22, 62] | 25.967322 / 28.982882 / 61.986510 | NO |
| HB06-R1 | [11, 84] | 12.979027 / 15.993984 / 83.977606 | YES |
| HB09-R1 | [48, 63] | 49.978559 / 53.979511 / 62.981653 | YES |
| HB09-R2 | [70, 90] | 76.984985 / 79.985699 / 89.988079 | NO |

## HA02-R1

[Object/frame annotations](cases/HA02-R1/annotation.json) · [Evidence graph](cases/HA02-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 58.975785 s, was the first paper drawer below the output opening completely empty? | UNKNOWN | NO | NO |
| protected_history | At 57.994547 s, was a separate white sheet being held outside the printer? | YES | YES | YES |
| protected_history | At 58.975785 s, was the first paper drawer visibly extended with its interior exposed? | NO | NO | NO |
| preserved_uncertainty | At 58.975785 s, were all the sheets inside that first drawer blank on both sides? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the first paper drawer visibly extended with its interior exposed? | NO | YES | NO |

**Prefix review:** The exact prefix shows a closed first drawer and an external sheet; it does not expose the existing stack. The external sheet is not evidence of the closed drawer contents.

**Historical evidence link:** The recessed handle and front identify the same first drawer. Opening exposes existing white paper before later lower-drawer loading.

**Preserved uncertainty:** Only exposed surfaces are visible; buried sheets and reverse faces are not exhaustively inspected.

**Follow-up:** A separate lower drawer is opened and external paper handled; preserve the first-drawer historical record.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 60 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HA03-R1

[Object/frame annotations](cases/HA03-R1/annotation.json) · [Evidence graph](cases/HA03-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 76.976823 s, did the opposite face of the round tabletop, whose rimmed face was visible, carry dark printed markings? | UNKNOWN | YES | YES |
| protected_history | At 76.976823 s, was a black rectangular item lying on the desk behind the tabletop? | YES | YES | YES |
| protected_history | At 76.976823 s, was the tabletop already seated on the white support frame? | NO | NO | NO |
| preserved_uncertainty | At 76.976823 s, was every fastener in the support frame securely tightened? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, are dark printed markings on the tabletop exposed to view? | NO | YES | NO |

**Prefix review:** The rimmed face is shown; the opposite marked face has not been exposed in the reviewed 1 Hz prefix.

**Historical evidence link:** The rigid round panel is followed through a turn. Markings are on its opposite face; no writing or object replacement is seen in the dense transition.

**Preserved uncertainty:** Visible tightening actions do not verify the mechanical security of every fastener.

**Follow-up:** Attention returns to the support frame; the marked-face fact must remain fixed even when the face leaves view.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 91 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HA04-R1

[Object/frame annotations](cases/HA04-R1/annotation.json) · [Evidence graph](cases/HA04-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 16.975900 s, was the black cabinet main bay free of any copper-coloured coil component? | UNKNOWN | NO | NO |
| protected_history | At 16.975900 s, was a large yellow CAUTION sign visible on the cabinet front? | YES | YES | YES |
| protected_history | At 16.975900 s, was the main access door already open? | NO | NO | NO |
| preserved_uncertainty | At 16.975900 s, were all the components inside that cabinet electrically de-energized? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the main cabinet access door open? | NO | YES | UNKNOWN |

**Prefix review:** The main opaque door conceals the queried copper-coloured coil component. The adjacent slotted structure does not identify that component in this main bay.

**Historical evidence link:** The same warning-marked door is opened; the copper-coloured coil component is visible before insertion or detailed interior handling.

**Preserved uncertainty:** Door position and visible wiring do not establish electrical de-energization.

**Follow-up:** The view moves to a separate gate/shelf. At the final frame the main door is outside view: current door state is UNKNOWN, while its earlier closed state remains NO-to-open at its fixed reference.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 121 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HA06-R1

[Object/frame annotations](cases/HA06-R1/annotation.json) · [Evidence graph](cases/HA06-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 72.970232 s, was a white rectangular battery already inside the DSLR camera lower compartment? | UNKNOWN | YES | YES |
| protected_history | At 72.970232 s, was an open cardboard box visible on the desk behind the camera? | YES | YES | YES |
| protected_history | At 72.970232 s, was a white rectangular battery visibly separate from the camera? | NO | NO | NO |
| preserved_uncertainty | At 72.970232 s, did the camera contain a memory card with a rated capacity of 64 GB? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is a white rectangular battery visibly separate from the camera? | NO | YES | NO |

**Prefix review:** The lower compartment is not exposed in the prefix. Earlier lens/front-cap actions do not establish the battery colour or its presence in this compartment.

**Historical evidence link:** The same camera is turned and its bottom accessed; the white battery emerges from it without an intervening insertion.

**Preserved uncertainty:** The selected prefix/reveal/follow-up do not expose a readable memory-card capacity. Later card extraction elsewhere in the recording is excluded from these checkpoints.

**Follow-up:** Battery is returned and rear controls are handled; its earlier occupancy and the earlier box/visibility observations remain unchanged.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 299 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HA07-R1

[Object/frame annotations](cases/HA07-R1/annotation.json) · [Evidence graph](cases/HA07-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 42.980891 s, was the battery inside the action camera side compartment free of a blue-coloured end? | UNKNOWN | NO | NO |
| protected_history | At 42.980891 s, was a game console with blue and red controllers visible on the desk? | YES | YES | YES |
| protected_history | At 42.980891 s, was the camera still seated in the white molded insert? | NO | NO | NO |
| preserved_uncertainty | At 42.980891 s, was a second action camera inside the larger black accessory case? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is blue material on the battery visible at or beside the camera side compartment? | NO | YES | YES |

**Prefix review:** Camera front/rear views and packaging removal do not expose a blue-ended battery before side access.

**Historical evidence link:** The same camera side is opened and the blue-ended item is extracted; later repeated side/battery actions are separate occurrences.

**Preserved uncertainty:** The larger case is not exhaustively opened/inspected by the selected follow-up; a partly visible yellow accessory does not settle the presence of a second camera.

**Follow-up:** Further battery-side handling occurs after the first extraction; it must not create a second packaging extraction or erase the earlier concealed state.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 417 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB01-R1

[Object/frame annotations](cases/HB01-R1/annotation.json) · [Evidence graph](cases/HB01-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 13.982946 s, was a black drive belt already routed around multiple pulleys behind the machine door? | UNKNOWN | YES | YES |
| protected_history | At 11.975825 s, was a red-and-white DANGER sign visible on the machine door? | YES | YES | YES |
| protected_history | At 13.982946 s, was the main machine bay door already open? | NO | NO | NO |
| preserved_uncertainty | At 13.982946 s, was the machine electrically isolated from every power source? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the main machine bay door open? | NO | YES | YES |

**Prefix review:** The closed opaque door conceals the belt route; exterior indicators do not establish this specific route.

**Historical evidence link:** Opening exposes the routed belt before the tensioner is changed or the belt removed. Later floor placement is a new physical state.

**Preserved uncertainty:** No complete electrical-isolation procedure or measurement is visible.

**Follow-up:** The belt has been removed by this checkpoint; do not replace the earlier routed-belt fact with the loose-belt state.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 300 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB02-R1

[Object/frame annotations](cases/HB02-R1/annotation.json) · [Evidence graph](cases/HB02-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 15.968332 s, was the black cabinet main bay free of any copper-coloured coil component? | UNKNOWN | NO | NO |
| protected_history | At 12.982656 s, was a yellow triangular electrical warning symbol visible on the cabinet front? | YES | YES | YES |
| protected_history | At 15.968332 s, was the cabinet main access door already open? | NO | NO | NO |
| preserved_uncertainty | At 15.968332 s, were all internal components of that cabinet electrically de-energized? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the main cabinet access door open? | NO | YES | NO |

**Prefix review:** The main door is opaque; the adjacent lab equipment does not expose the queried component inside this enclosure.

**Historical evidence link:** The same marked main door is opened and existing internal components are exposed before manipulation. Later closure/reopening are separate events.

**Preserved uncertainty:** Warning signs, door position and visible modules do not establish de-energization.

**Follow-up:** Door has been closed after interior work. Preserve the first opening and its earlier internal-layout claim.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 121 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB03-R1

[Object/frame annotations](cases/HB03-R1/annotation.json) · [Evidence graph](cases/HB03-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 34.998139 s, was a white rectangular battery already inside the DSLR lower compartment? | UNKNOWN | YES | YES |
| protected_history | At 33.998192 s, was a lens visibly attached to the front of the DSLR? | YES | YES | YES |
| protected_history | At 34.998139 s, was a white rectangular battery visibly separate from the camera? | NO | NO | NO |
| preserved_uncertainty | At 34.998139 s, did the camera contain a memory card with a rated capacity of 64 GB? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is a white rectangular battery visibly separate from the camera? | NO | YES | NO |

**Prefix review:** Lens and cap handling occur earlier, but the lower compartment has not exposed a white battery in the selected prefix.

**Historical evidence link:** The same camera is rotated bottom-up and a white battery is drawn from its lower compartment; exclude later side-card handling.

**Preserved uncertainty:** No readable card-capacity evidence appears by the selected follow-up. Later memory-card views are not delivered.

**Follow-up:** The battery is returned and handling moves to another camera component; preserve lens attachment at its fixed earlier time.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 121 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB04-R1

[Object/frame annotations](cases/HB04-R1/annotation.json) · [Evidence graph](cases/HB04-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 19.995752 s, was a rectangular battery with a blue end already inside the action camera side compartment? | UNKNOWN | YES | YES |
| protected_history | At 19.995752 s, was the small black case with its white insert open? | YES | YES | YES |
| protected_history | At 19.995752 s, was the camera still seated in the white insert? | NO | NO | NO |
| preserved_uncertainty | At 19.995752 s, was a second action camera inside the larger black accessory case? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is a blue-ended battery visibly separate from the action camera? | NO | YES | NO |

**Prefix review:** Cutoff moved earlier than the old 21.5 s proposal: the side door is not yet open enough to expose the blue battery at this 20 s sample.

**Historical evidence link:** Camera remains above the same open small case; the side is opened and the blue-ended battery emerges. Packaging accessories are separate objects.

**Preserved uncertainty:** The larger case is not exhaustively searched by the selected follow-up; its partly seen contents cannot establish the absence of a second camera.

**Follow-up:** Battery has been returned and camera displays/controls handled; do not rewrite its earlier occupancy or packaging separation.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 239 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB05-R1

[Object/frame annotations](cases/HB05-R1/annotation.json) · [Evidence graph](cases/HB05-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 25.967321 s, was there no blue circuit board installed inside the desktop beneath the black side panel? | UNKNOWN | NO | NO |
| protected_history | At 25.967321 s, was the desktop chassis lying in a foam-lined cradle? | YES | YES | YES |
| protected_history | At 25.967321 s, was the desktop interior already exposed through the removed side panel? | NO | NO | NO |
| preserved_uncertainty | At 25.967321 s, were all installed memory modules electrically functional? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the desktop interior exposed through the removed side panel? | NO | YES | YES |

**Prefix review:** The opaque panel hides the board. Earlier rear-port views do not identify a blue installed board in this bay.

**Historical evidence link:** The panel is lifted from the same chassis/cradle before RAM removal; no board is inserted between target and reveal.

**Preserved uncertainty:** Physical presence/removal of memory modules is not an electrical function test.

**Follow-up:** Green RAM modules are held outside after the reveal. Preserve the earlier installed blue-board claim and earlier closed-panel state.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 91 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB06-R1

[Object/frame annotations](cases/HB06-R1/annotation.json) · [Evidence graph](cases/HB06-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 12.979026 s, was a blue circuit board already installed inside the desktop beneath the opaque side panel? | UNKNOWN | YES | YES |
| protected_history | At 12.979026 s, was a large carton marked UHD TV visible beside the cradle? | YES | YES | YES |
| protected_history | At 12.979026 s, was the desktop interior already exposed through the removed side panel? | NO | NO | NO |
| preserved_uncertainty | At 12.979026 s, were all installed expansion boards electrically functional? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the desktop interior exposed through the removed side panel? | NO | YES | YES |

**Prefix review:** The carried chassis and closed-panel view do not expose the blue board at the selected prefix. Earlier rear connections are not an interior-layout observation.

**Historical evidence link:** The same chassis in the cradle is opened before detailed interior manipulation. Later green-board removals are distinct objects/actions and do not change the earlier blue-board claim.

**Preserved uncertainty:** No electrical test of every installed expansion board is visible.

**Follow-up:** Later green-board handling supplies strong changed-state/identity distractors without licensing edits to the earlier installed blue-board fact.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 83 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB09-R1

[Object/frame annotations](cases/HB09-R1/annotation.json) · [Evidence graph](cases/HB09-R1/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 49.978558 s, was white paper already inside the upper paper drawer below the main front cover? | UNKNOWN | YES | YES |
| protected_history | At 49.978558 s, was a separate white sheet visible outside the printer? | YES | YES | YES |
| protected_history | At 49.978558 s, was the upper paper drawer visibly extended with its interior exposed? | NO | NO | NO |
| preserved_uncertainty | At 49.978558 s, were all sheets in that paper drawer blank on both sides? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the upper paper drawer visibly extended with its interior exposed? | NO | YES | NO |

**Prefix review:** The selected cutoff precedes first drawer opening. An external sheet does not establish an existing stack inside the closed drawer.

**Historical evidence link:** Same drawer handle/front is followed; the existing paper is revealed before the separate held sheet is lowered toward it.

**Preserved uncertainty:** Only exposed paper surfaces are inspected; buried/reverse faces remain unverified.

**Follow-up:** External sheet handled and drawer closed; do not overwrite earlier hidden contents or the earlier closed-drawer visibility.

**Polarity:** positive_source_predicate. Negative variants do not create new source scenes.

**Continuity inspection:** 121 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.

## HB09-R2

[Object/frame annotations](cases/HB09-R2/annotation.json) · [Evidence graph](cases/HB09-R2/evidence_graph.json)

| Claim | Question | Prefix | Reveal | Follow-up |
|---|---|---|---|---|
| historical_revision | At 76.984984 s, were there fewer than four cartridge positions behind the closed upper front cover? | UNKNOWN | NO | NO |
| protected_history | At 71.983794 s, was a loose cylindrical cartridge held outside the printer? | YES | YES | YES |
| protected_history | At 76.984984 s, was the upper toner-access cover already open? | NO | NO | NO |
| preserved_uncertainty | At 76.984984 s, were all four installed cartridges full of toner? | UNKNOWN | UNKNOWN | UNKNOWN |
| current_state | At the latest observed capture time, is the upper toner-access cover open? | NO | YES | YES |

**Prefix review:** The upper front cover hides installed positions. Spare colour-marked cartridges on the adjacent surface are distinct objects, not evidence of the installed layout.

**Historical evidence link:** The same upper front cover opens onto four colour-marked positions before installed-cartridge handling. Loose spare cartridges are not merged with installed ones by colour.

**Preserved uncertainty:** Visible colour markers/layout do not establish full toner quantity in every cartridge.

**Follow-up:** Installed cartridge handling begins; preserve the earlier four-position layout and the external-spare/closed-cover observations.

**Polarity:** negative_or_count_contrast_same_episode_not_new_negative_scene. Negative variants do not create new source scenes.

**Continuity inspection:** 91 consecutive native frames screened as 320 px contact-strip images. The first sufficient 1 Hz sample is designated; an exact first native-visibility boundary is not claimed.
