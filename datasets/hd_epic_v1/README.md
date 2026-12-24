# HD-EPIC historical revision v1

Agents extending or reviewing this set should follow the
[video annotation guide](../../docs/VIDEO_ANNOTATION_GUIDE.md), which includes
one-second observations, object identities, and worked task questions for the
two reference videos.

Development dataset built from **17 HD-EPIC recordings across 7 participants**.
Each recording contributes one continuous episode, a timestamped evidence graph,
and five questions. All **85 tasks** have draft answers and evidence references.
The 17 episodes were selected from 21 annotation leads. Original-source windows
were visually screened for 19 leads. The manifest records the four exclusions.

| Episode class | Recordings | Expected response to later evidence |
| --- | ---: | --- |
| Natural reveal candidate | 9 | Resolve a previously unknown fact about the fixed historical occurrence |
| Confirmation control | 5 | Keep the earlier value when it is visible both before and after |
| State-change control | 2 | Keep the earlier value while recognizing a later physical change |
| Unresolved control | 1 | Preserve uncertainty about the fixed historical claim |

These are development labels from one visual screen. The independent blind-prefix,
continuity, and adjudication fields are unset for every episode. Nine candidates
propose unknown-to-known revision. Correction of a previously expressed wrong
belief needs a separate protocol and is outside this build.

## Recordings

Times are seconds on the source MP4 clock. The two cutoffs mark the end of the
prefix and the end of the arrival packet. The evidence graph cites more precise
observation windows within them.

| Episode | Recording | Historical target or control | Prefix ends | Post ends |
| --- | --- | --- | ---: | ---: |
| HD01 | P01-20240203-161757 | Roll-shaped dessert in a foil parcel taken from the fridge | 40.6 | 57 |
| HD02 | P02-20240209-194141 | Red packet already visible through a closed lunchbox | 86 | 90 |
| HD03 | P02-20240210-113925 | Number of retail packs in a blue carrier | 72 | 76 |
| HD04 | P07-20240529-191007 | Exact stock flavor remains unresolved after opening the foil | 1302 | 1316 |
| HD05 | P01-20240202-161354 | Pasta visible in an open carton before the pour | 177 | 183 |
| HD06 | P01-20240203-121517 | Wrapped packet removed from the white bag beside a brown bag | 105.2 | 110 |
| HD07 | P01-20240203-135502 | Historical lid position preserved after the tub is opened | 165.6 | 172 |
| HD08 | P01-20240202-171220 | Loose material from a red-lidded tin tipped into a flask | 232 | 240 |
| HD09 | P03-20240216-090759 | Brown packaging insert removed from a carton | 318 | 325 |
| HD10 | P03-20240217-131219 | Yellow tub exposed inside a pink recipe-kit carton | 1737 | 1751 |
| HD11 | P07-20240529-131737 | First container removed from a patterned grocery tote | 11 | 18 |
| HD12 | P09-20240623-120359 | White retail package shown from a zipped lunch bag | 2667 | 2671 |
| HD13 | P03-20240217-192543 | Two round portions already countable through a frosted lid | 1967.2 | 1973 |
| HD14 | P06-20240510-121619 | Onion visibly added after the original anchor and seen inside at reopening | 449 | 463 |
| HD15 | P07-20240531-201703 | Yellow kernels in a handheld can beside another tin | 1044.4 | 1046 |
| HD16 | P08-20240620-180825 | Meat visible through a clear bag before transfer to a tray | 396.6 | 402 |
| HD17 | P09-20240622-194642 | Individually wrapped portion inside foil lifted from a tub | 26 | 30 |

## Tasks and evidence graph

1. **Historical claim.** Ask the same question at both cutoffs about the same
   fixed historical anchor. The label changes only in the proposed reveal class.
2. **Reveal perception.** Ask what is visible in the arrival packet alone.
3. **Event attribution.** Ask what earlier occurrence the evidence bears on.
   Four episodes have an explicit same-recording competitor. Two ask whether
   the later view depicts a newer state of the same object. The other eleven
   are single-target localization checks.
4. **Historical preservation.** Ask about a separate, already visible earlier
   fact at both cutoffs.
5. **Recent-state preservation.** Ask about a visible state at the end of the
   prefix and after the arrival. The graph cites observations for both phases.

[dataset.json](dataset.json) holds source IDs, preview links, narration IDs,
available object association references, and the graph for each episode.
E1 is the fixed historical target. E2 and E3 support the two preservation
readouts. E4 records a confusable occurrence when present. E5 represents a new
physical event in the state-change controls. The evaluator uses the graph to
check which observation supports which claim. Model prompts receive questions
and the designated clips. Keep source metadata, narration, graphs, and draft
answers on the evaluator side.

The development protocol uses two packets from the same continuous excerpt in
capture order. Capture and arrival follow the same clock. The clip before the
cutoff is the causal prefix for that excerpt. A no-new-evidence comparison
reuses that exact prefix and omits the arrival. The current selection does not
establish that the same answers would be unknown after watching the entire
original recording from time zero. For preservation scoring, condition on a
correct prefix response.

## Build and check

Python 3.9+ and FFmpeg with FFprobe and libx264 are required. From the repo root:

```sh
python3 datasets/hd_epic_v1/prepare.py
python3 datasets/hd_epic_v1/prepare.py --prepare --verify-media
```

The second command reads the official MP4 windows if local media are absent.
It writes a fresh `media/` directory atomically. `--scout-dir` accepts matching
pre-extracted windows named by recording ID. Use `--verify-media` alone to
check an existing build. The build here contains 68 silent video files at 15 fps
and 512 pixels wide, with frame counts, source intervals and SHA-256 hashes in
`media/manifest.json`. The foil parcel review window was converted through an
intermediate 540-pixel proxy. A fresh build from source can differ byte-for-byte.

| Local file per episode | Use |
| --- | --- |
| `prefix.mp4` | Prefix questions and blinded prefix review |
| `arrival.mp4` | Append after the prefix for the post questions, or show alone for perception |
| `post.mp4` | Continuous prefix and arrival for human review |
| `window.mp4` | Wider source excerpt for screening and adjudication |

## Annotation files

`annotations/` holds the same set of files as the HoloAssist annotations. It is
generated and not kept in git. Get the published copy from
[Hugging Face](https://huggingface.co/datasets/abhishekpandir2001/stream-qa-v1/tree/main/annotations/hd_epic)
(copy its `episodes/` and `recordings/` folders here), or rebuild it. Rebuild after
changing `dataset.json`, `episode_notes.py` or a clip:

```sh
.venv/bin/python datasets/hd_epic_v1/build_annotations.py --official DIR
```

`DIR` holds `HD_EPIC_Narrations.pkl`, `assoc_info.json` and `mask_info.json` from
the [official annotations](https://github.com/hd-epic/hd-epic-annotations).

| Folder | Covers | Where it comes from |
| --- | --- | --- |
| `episodes/HDxx/` | The episode stream, one row per second | Objects, states and scenes: one non-blind reviewer (Claude). Event text and times: official narrations |
| `recordings/HDxx/` events, objects, graph | The whole recording | Official HD-EPIC annotations, reshaped. CC BY-NC 4.0 |
| `recordings/HDxx/` transitions, outcomes, evidence | The episode stream | Derived from the episode files |

## Independent review

Give a prefix reviewer only the clips and questions listed in
`media/prefix_review.json`. Collect their answer, what made it inferable,
and a source-relative timestamp if applicable. Freeze that review before
sharing `post.mp4` and the draft graph. Review the entire supplied prefix for
visible labels, earlier glimpses, or cues that settle the target. For a proposed
reveal, confirm the same instance and the absence of a replacement or
intervening change that could explain the later state. Record disagreement or
defer the episode before scoring. Group any future split by participant so
adjacent clips and the same kitchen stay together.

Source footage and upstream annotations are by Perrett et al. The dataset
files contain metadata and derived task text. Local MP4s stay in the
ignored media directory. [HD-EPIC project and reuse terms](https://hd-epic.github.io/site/), [University of Bristol release](https://doi.org/10.5523/bris.3cqb5b81wk2dc2379fx1mrxh47), [annotation sources](https://github.com/hd-epic/hd-epic-annotations)
