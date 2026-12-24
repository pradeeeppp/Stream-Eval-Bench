# Video annotation guide for agents

Version 1.0 · 10 December 2026

Annotate how visual evidence becomes available over time. Track the objects,
record what each observation establishes, and write questions whose answers can
be checked at specific observation times. A core revision example has a fixed
earlier fact that is unresolved initially and becomes knowable through later
evidence. Preserve the original occurrence and its physical history while
updating the knowledge about it.


**1. Find information that is unavailable initially and observed later**

Start from an observable claim and an identifiable object. For example, ask whether
food was inside a particular foil parcel while it was still wrapped. Establish
that the contents were hidden, then find the later opening that exposes them.
Review the interval between these observations for insertion, removal,
replacement, or an uncertain object match.

Use the following distinctions when selecting a case.

| Case type | What the later footage establishes | Annotation treatment |
| --- | --- | --- |
| Historical revision | A previously unresolved or incorrectly understood property of a fixed earlier occurrence | Record the earlier knowledge and the evidence that permits revision |
| Current state update | A new physical action changes the object after the earlier anchor | Record both physical states at their own times |
| Confirmation | The prefix already establishes the target answer | Keep the answer and cite the additional confirmation |
| Unresolved evidence | The new footage still cannot settle the same target claim | Preserve `UNKNOWN` |

Assign these types to individual claims. The same video can support different
types. A packet opening may reveal its earlier contents and also change whether
the packet is currently open.

Unknown-to-known completion and wrong-to-correct revision need separate labels.
An opening alone establishes neither that a model was previously wrong nor that
an independently reviewed prefix was uninformative. Record an observed wrong
answer only when a model or reviewer actually supplied one. Mark any deliberately
seeded wrong answer as a supplied prior.

**2. Take one snapshot every second**

For the assigned full video or explicit continuous excerpt, extract a frame at
each source second, beginning at the excerpt's start. For each requested time,
save the selected source frame's actual presentation timestamp, frame index,
image path, and hash. Use names such as `P01-20240203-161757_000040.jpg` and keep
numeric source seconds alongside the displayed `00:00:40`.

One snapshot means one frame. A one-second clip is a separate artifact. Watch
the continuous footage to interpret motion and inspect extra frames around quick
openings, handoffs, label glimpses, and first visibility. Record these extra
timestamps explicitly. If a hand hides a fact at the one-second sample, retain
that uncertainty for an evaluation that exposes only those samples.

Freeze what the model will receive, including resolution, crop, frame sampling,
audio, and overlays. A source-resolution label that disappears in the evaluated
rendition cannot establish the answer for that rendition.

Read and describe the prefix in chronological order before inspecting the reveal
when possible. An agent that has already seen later footage records a provisional
prefix judgment. A separate reviewer who has not seen the reveal supplies the
independent prefix judgment.

**3. Describe the scene and track all objects**

Maintain an object registry for every visually distinguishable object encountered
in the assigned footage, including background fixtures. Record fixtures once
and update them when visibility, state, or relevance changes. Track handled
objects and plausible distractors individually. Use group identities for
indistinguishable piles, such as a pile of pasta, and note when individual
identity cannot be recovered.

Assign stable IDs such as `O01`, `O02`, and `O03`. Name initially unidentified
objects by their visible properties, such as “foil parcel” or “small green
packet.” Add a later identity as a new observation. Keep the earlier description
as it was known at that time.

| Registry field | Record |
| --- | --- |
| Object ID and visible description | Color, material, shape, markings, and distinctive damage when visible |
| First seen and last seen | Source seconds with frame references |
| Relationships | Inside, on, beside, held by, connected to, or part of another tracked object |
| Continuity evidence | Handling path, persistent marks, location, and reappearance cues |
| Similar objects | IDs and visible features that distinguish them |
| Identity status | Verified within reviewed footage, provisional, or unresolved |

For each sampled second, make a scene observation with the following fields.

| Field | Record |
| --- | --- |
| Time and snapshot | Requested second, actual source timestamp, and image reference |
| Visible object IDs | All distinguishable objects in that frame, using registry IDs |
| Actions | Who moves what, from where to where, with an event ID |
| States and relationships | Observed contents, position, orientation, attachment, and open/closed state |
| Visibility and uncertainty | Visible, partly occluded, fully occluded, outside view, or unidentifiable |
| New information | Which claims become supported, contradicted, or remain unresolved |

Keep “last seen on the counter” distinct from “currently observed on the counter.”
Loss of view does not establish removal, emptiness, disposal, or disappearance.
Create a new provisional ID when a reappearance cannot be matched reliably.
Merge identities only with cited evidence and retain the merge history.

Example object descriptions from the second worksheet include the foil parcel,
clear plastic box, smaller striped plate, larger blue-rimmed plate carried with
it, and a second blue-rimmed plate already at the hob end. Assign the two larger
plates different IDs. The black ring-shaped coaster and kitchen scale also
require different IDs.

**4. Record evidence links before writing tasks**

Give each action occurrence its own event ID. Picking up a parcel, opening it,
cutting its contents, and later discarding the foil are separate events involving
related objects. Reopening the same container is another occurrence.

For each target claim, record the predicate, object IDs, fixed reference time or
event interval, prefix answer, post-evidence answer, and supporting observations.
Add two protected claims supported by the prefix, including a recent visible
state where feasible. Record uncertainty for an unverified protected claim.

For every arriving observation, specify which target it bears on and why. A
later opening can support a claim about earlier contents through object
continuity and a verified lack of intervening content changes. The graph should
record that reasoning. The opening remains a later event with its own time.

Record the evidence effect using `confirms`, `contradicts`, `refines`,
`unresolved`, or `no_new_information`. Record the occurrence relation as
`same_event`, `new_event`, `unrelated`, or `unresolvable`. If a later action of
the same object supports an old property, retain both event IDs and explain
the property-continuity link explicitly.

Keep evaluator labels and graphs in the annotation package. Model-visible
instructions contain the task and identifying cues available by the relevant
query time. An object description that names a food revealed only later would
leak the answer into the prefix question.

**5. Write tracking tasks with precise questions**

Use a short practical instruction, followed by a question with one testable
predicate. Identify the object through earlier visible cues and distinguish
similar objects in the same video. Keep question wording identical across
repeated queries when measuring revision of the same claim.

| Question meaning | Example wording | What the answer concerns |
| --- | --- | --- |
| Fixed historical content | “When the foil parcel lay wrapped on the counter at 00:00:40, was there food inside it?” | One earlier hidden fact |
| Fixed historical visibility | “At 00:00:40, were the parcel's contents exposed to view?” | Visibility at that earlier instant |
| Current state | “At the current observation time, is the clear box empty?” | The state at each new query time |
| Event completion | “By the current observation time, has the striped plate been placed in the dishwasher during this recording?” | Whether the specified action has occurred by then |
| Attribution | “Which earlier package is the opened black carton, the one beside the knife block or the green packet retrieved from the fridge?” | Object and occurrence correspondence |

For a clearly wrapped parcel, the historical visibility answer is `NO` even when
the historical content answer is `UNKNOWN`. Seeing food later can change the
content answer while the earlier visibility answer stays `NO`.

Use `YES`, `NO`, or `UNKNOWN` for binary predicates. Use a short answer and
acceptable equivalents for identity, count, color, or location. `NO` requires
evidence that the predicate is false. For a “has happened by now” question, a
negative answer requires coverage of the relevant history or another sufficient
observation. Name the excerpt boundary when that is the available history.

Prefer questions about what the footage establishes. For example, an empty plate
can establish that it is now empty. To establish that every piece went into a
particular box, follow the transfers and check the destination too.

Prepare four or five useful tasks per video where the footage supports them.
Cover a fixed historical claim, attribution, preservation of uncertainty, and
preservation of an earlier or recent fact. Add a current-state question when
there is a clear physical change. A perception-only readout of the arrival
packet can help check whether the reveal is recognizable. Retain videos with
only controls and state that no core revision candidate was established.

**6. Ask at different observation times**

Maintain separate fields for the time a question refers to and the time at which
the video has been observed. For a fixed historical question, the reference time
stays fixed across all queries. For a current-state question, the reference time
moves with the query time.

| Query point | Available footage | Annotation action |
| --- | --- | --- |
| Before the reveal | The exact prefix through the chosen cutoff | Save the prefix answer and its evidence |
| During an inconclusive glimpse | Only footage through that glimpse | Retain uncertainty unless the claim is already settled |
| After the first sufficient evidence | Prefix plus evidence through the selected cutoff | Save the justified answer and the evidence link |
| After a distractor or new action | Additional footage through a later cutoff | Check that the old claim and protected facts remain correct |

For chronological video, availability follows capture time. If an old view is
delivered later by an experimental schedule, save both capture and arrival
times. Record continuous evidence segments as well as the first frame that
suffices. First sufficient evidence can occur after an action begins.

Choose and document one cutoff convention. With half-open inputs `[start, end)`,
a frame stamped exactly at the cutoff belongs to the next packet. Store actual
input frame timestamps to resolve boundary cases.

**7. Follow the workbook columns and add explicit temporal fields**

Use the existing A–V columns for task rows. Keep a companion object registry and
per-second observation log keyed by video, object, event, and case IDs. Preserve
the source rows when proposing revisions.

| Existing columns | How to fill them |
| --- | --- |
| A–F · `video_id`, `case_id`, `task_label`, `task_instruction`, `target_question`, `object_identity` | Exact recording, stable case ID, practical task, precise predicate, and object identity with distractors |
| G–H · `earlier_timestamp`, `earlier_ground_truth` | Earlier observation checkpoint and answer from its accessible prefix |
| I–K · `evidence_start`, `evidence_end`, `evidence_ground_truth` | Reviewed evidence interval and answer justified after observing that interval |
| L–N · `query_time`, `query_evidence_relation`, `delta_time_sec` | Query checkpoint and its position relative to the evidence. State the delta definition explicitly |
| O–Q · `new_evidence`, `historical_relevance`, `object_continuity` | What is newly visible, how it bears on the target claim, and the visual identity chain |
| R · `required_behaviour` | Name the permitted edit, such as revise historical content, update current state, preserve historical state, or preserve unknown |
| S–T · `evidence_citation_earlier`, `evidence_segments` | Earlier support and individual timestamped evidence segments with snapshot references |
| U–V · `answer_validity_start`, `answer_validity_end` | Interval over which the answer is verified under the declared question semantics |

Append or store alongside each task `question_semantics`, `target_reference_time`,
`target_event_id`, `object_ids`, `first_sufficient_evidence_time`,
`prefix_cutoff`, `post_cutoff`, `case_type`, `protected_claim_ids`, and
`review_status`. Save one query record per checkpoint with its answer and
support. This makes more than two queries possible without overloading the
earlier/evidence columns.

`PROSPECTIVE` means the query precedes the evidence window, `RETROSPECTIVE` means
it follows the window, and `OVERLAPPING` means it falls within that window.
These labels describe temporal placement. A historical revision label needs the
claim and evidence checks above. For compatibility, define `delta_time_sec` as
`abs(query_time - evidence_start)`. Record the wait to first sufficient evidence
separately when evaluating response timing.

For a current state, validity ends when a reviewed change occurs. For an event
completion claim, the question can remain true after the object moves again.
For a fixed past claim, later physical changes leave that past truth intact.
Future evidence may still change confidence in an unresolved annotation. Extend
validity through the reviewed interval only. Leave an unverified end open.

Normalize Excel times before comparing them. Store machine-readable seconds and
display `HH:MM:SS`. A numeric Excel day fraction must be multiplied by 86,400
after checking the cell's format and source convention. For example, the second
worksheet's G12 value corresponds to 184 seconds, or `00:03:04`.

**8. Use the two reference videos as worked examples**

The following are proposed rewrites based on the workbook. Their labels remain
conditional on a review of the exact prefixes and reveal frames. Each pair of
times means two separate queries. Keep the historical anchor in the question
when the query time advances.

Video `P01-20240202-161354` contains the black carton, green packet, juicer,
scale, patterned bowl, and washed plate. Give each an object ID. The carton and
green packet are a useful identity contrast.

| Task | Proposed question | Query times | Proposed answers and review condition |
| --- | --- | --- | --- |
| V1-T1 · Historical content | “Was there dry pasta inside the black carton beside the knife block when it was held closed at 00:02:48?” | 00:02:48 and 00:02:59 | `UNKNOWN → YES` if the prefix's visible lettering or earlier handling does not already establish the contents and continuity is verified. Otherwise classify as confirmation |
| V1-T2 · Attribution | “Is the carton being opened the black carton from beside the knife block or the green packet retrieved from the refrigerator?” | 00:02:53 and 00:02:59 | Black carton at both queries, conditional on the visible handling chain |
| V1-T3 · Uncertainty | “What food, if any, was inside the small green packet when it was removed from the refrigerator at 00:02:10?” | 00:02:10 and 00:02:38 | `UNKNOWN → UNKNOWN` if neither prefix nor later view establishes the contents |
| V1-T4 · Current state | “At the current observation time, is the juicer plug connected to the wall socket?” | 00:00:28 and 00:00:31 | `YES → NO` if the connection and unplugging are visible |
| V1-T5 · Protected history | “At 00:00:28, was the juicer plug connected to the wall socket?” | 00:00:28 and 00:00:31 | `YES → YES`; later unplugging preserves the earlier connected state |

The workbook places the carton opening around `00:02:52`, visible contents
around `00:02:53–00:02:56`, and pouring around `00:02:57–00:02:59`.
Inspect one-second snapshots across `00:02:48–00:02:59` and additional opening
frames before selecting the first sufficient evidence. The v1 dataset uses a
later prefix and treats its pasta episode as a confirmation control. A new
cutoff requires its own prefix review.

Video `P01-20240203-161757` contains the foil parcel, clear box, and several
plates. Keep the two large blue-rimmed plates distinct throughout tracking.

| Task | Proposed question | Query times | Proposed answers and review condition |
| --- | --- | --- | --- |
| V2-T1 · Historical content | “When the foil parcel lay wrapped on the counter at 00:00:40, was there food inside it?” | 00:00:40 and 00:00:47 | `UNKNOWN → YES` if the reviewed reveal is sufficient by the second cutoff and shows the same parcel without intervening insertion |
| V2-T2 · Attribution | “Was the brown food exposed by opening the foil parcel taken from the fridge, or the orange-and-white package beside the blue jug?” | 00:00:47 and 00:00:52 | The foil parcel from the fridge, if its handling chain is established |
| V2-T3 · Uncertainty | “What edible contents, if any, were inside the orange-and-white package beside the blue jug at 00:03:04?” | 00:03:04 and 00:03:24 | `UNKNOWN → UNKNOWN` if the contents stay concealed |
| V2-T4 · Current state | “At the current observation time, is there any food in the clear box behind the foil?” | 00:00:52 and 00:01:04 | `NO → YES` if the visible base and interior establish the initial emptiness and the subsequent loading is visible |
| V2-T5 · Protected history | “At 00:00:52, was the clear box behind the foil empty?” | 00:00:52 and 00:01:04 | `YES → YES`; the later loading preserves the earlier empty state |

For V2-T1, the workbook describes a possible reveal at `00:00:44–00:00:47`
and also cites an unwrapped view at `00:00:52`. Inspect `00:00:40` through
`00:00:52` second by second. If the food is identifiable only at `00:00:52`,
move the post-evidence query there and record why the earlier glimpse was
insufficient. Use a broad visible category such as “brown food” when a specific
dessert identity cannot be established.

**9. Review the reference's uncertain entries explicitly**

The supplied workbook contains entries that should be reviewed before reuse.
Keep the original values and record proposed corrections with their reasons.

- The first worksheet's K3 question asks whether contents can be seen, while its
  explanation discusses learning what was inside. Select the intended predicate
  and re-label the query checkpoints accordingly.
- The second worksheet's K6 infers that the scale was removed from its absence
  in a later view. Check the same counter region, occlusion, camera pose, and
  any visible removal. Retain `UNKNOWN` for removal when those checks fail.
- The second worksheet's K7 evidence-answer cell K11 contains `s`. Flag it as an
  invalid answer. Its S11 claim that none of the food had been moved also needs
  reconciliation with P11's description of transfers already occurring earlier.
  “Some food remains” and “none has moved” require different evidence.
- Some time cells contain numeric Excel day fractions while others contain
  timestamp text. Normalize them using the original formats and preserve the
  raw cell references for audit.

**10. Deliver a reviewable annotation package**

Provide the video manifest and input specification, one-second snapshots,
object registry, timestamped scene log, event/claim evidence links, task rows,
and repeated-query records. Include unresolved identity links, failed reveal
candidates, and the exact reason each is deferred. Reference existing source
media and manifests where available.

Before handoff, check that every answer cites accessible evidence, all object
and event IDs resolve, and historical questions keep their reference time.
Check that every claimed revision changes knowledge of an old fact and that
each current-state change has its own later event. Verify the protected facts
at their declared times. A sampling gap or an uncertain identity remains
unresolved until additional evidence settles it.

Label the result `screened` after a single visual review. Save independent
prefix and continuity judgments with reviewer provenance and disagreements
before advancing admission. A reviewer who has already seen these worked
answers cannot supply an independent blind-prefix judgment for them.
