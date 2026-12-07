# Visual taxonomy: glossary

**In one line**: one entry per concept in visual-research, with the word to use, the other words people use for
it, a definition, an example and a near miss.

**Status**: stage 1 in use since 2026-12-07. All 54 entries are `approved`: 18 values of facet set A
([`facets.md`](./facets.md)) and 36 kernel terms. Agents approved them under spec G1 and Jonathan can veto any.
"prior", "reference", "negative", "reconstruction" and "evidence" alone get no entry (homonyms 1-3, 9, 10):
use the labelled sense. Field rules: [`design/spec.md` §4](../../design/spec.md#4-glossarymd). Counts: `grep -oi` over
visual-research's `*.md` (agenda excluded) at `809bbd5` (uses / files; prefix counts take every sense). Examples link
to visual-research (private) at `809bbd5`.

## Label choices for Jonathan's veto (J8)

1. **`reference photo`**, not "reference": the word also means the ground truth of a full-reference metric, and
   `voice` has `reference clip`. The metric's sense is `ground-truth image`.
2. **`film negative`**, not "negative": recognition's hard negatives use the same word.
3. **`identity record`** for the face store's row and **`person`** for the human: the store's table is called
   `identities`, and a mixed cluster is one record holding two people.
4. **`generative prior`** and **`prior distribution`**, not "prior": restorers and the date engine both say "prior"
   for different things.
5. **`3D fit`** and **`composite portrait`**, not "reconstruction": the agenda uses it for a 3D fit, a restored
   photo, a composite and its whole programme B.
6. **`false detail`** (was `hallucination`, renamed after round 1's name test) for a detail known to be false; an
   unchecked generated detail is a **`synthesised detail`**. Papers use "hallucination" for both, and so did both
   readers.
7. **`re-ageing`**, British spelling, with "aging" and "ageing" as aliases.
8. **`real degraded photos`** (was `real photos`) for the strongest evidence value: both readers took "real photos"
   to include any camera photo, so it did not separate this value from `benchmark`. T3 flags the plural; the singular
   would read as one photo.
9. **`storage`** (was `records`) and **`unmeasured claim`** (was `account`, then `description only`): readers took
   "records" as documents such as birth certificates, "account" as testimony and "description only" as a verbal
   description of the person. IDs are kept.
10. **`mathematical proof`** (was `theory`, then `proof`): one reader took "theory" as a framework in both rounds,
   and both round 3 readers took "proof" as any evidence that settles a claim. `unmeasured claim` passed round 3.

## Task values (`task`)

### detection (`detection`)

- **Definition**: Detection is a task that finds where faces or objects are in an image and aligns them for later steps.
- **Scope**: Includes detectors, landmarks, alignment to a template, detector scale and minimum face size. Excludes deciding who a detected face is (`recognition`) and dense correspondence between photos (`geometry`).
- **Aliases**: face detection, alignment
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md), detection and alignment.
- **Near miss**: Landmark-based 3D fitting: it uses landmarks but produces shape, so `geometry`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: SCRFD and RetinaFace sections of faces-identity.md; det_size in D3
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### recognition (`recognition`)

- **Definition**: Recognition is a task that decides who a face is, or whether two faces are the same person.
- **Scope**: Includes embeddings, verification, identification against a gallery, clustering, thresholds and relatives as hard negatives. Excludes using an identity score to judge a restored face (`evaluation`).
- **Aliases**: face recognition, identification, verification
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md), the whole topic.
- **Near miss**: An identity score used to rank restorers: the task it changes is `evaluation`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: identit- 735 / 122; agenda I01-I09
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### estimation (`estimation`)

- **Definition**: Estimation is a task that reads a quantity or a category from an image, such as an age, a date or a capture type.
- **Scope**: Includes age estimation, photo dating, capture-type inference, pose and expression readouts, and review loops that improve them. Excludes 3D shape (`geometry`) and identity (`recognition`).
- **Aliases**: age estimation, dating, inference
- **Example**: [faces-age-estimation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-age-estimation.md) and [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md).
- **Near miss**: Re-ageing a face to a target age: it makes a new image, so `generation`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: age 1,511 (all senses); date 502; agenda A01-A11
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note on review loops (step 5, `t09`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### restoration (`restoration`)

- **Definition**: Restoration is a task that recovers a better version of an existing image of a real capture.
- **Scope**: Includes denoising, deblurring, super-resolution, blind, reference-based and multi-frame restoration, and inverse-problem solvers. Excludes making an image no capture shows (`generation`).
- **Aliases**: enhancement, image restoration, face restoration
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md) and [faces-reference-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-reference-restoration.md).
- **Near miss**: A canonical portrait built from many photos: no single capture is being recovered, so `generation`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: restor- 459 / 63; agenda R01-R13, C1-C3
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### generation (`generation`)

- **Definition**: Generation is a task that makes an image that no capture shows.
- **Scope**: Includes identity-conditioned portraits, re-ageing, de-ageing, composites and novel views. Excludes recovering a captured image, even with a strong generative prior (`restoration`).
- **Aliases**: synthesis, editing
- **Example**: [faces-generation-and-ageing.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-generation-and-ageing.md).
- **Near miss**: CodeFormer at w = 0: almost every detail is synthesised, but it restores one capture, so `restoration`.
- **Kind**: happening
- **Facet**: `task`
- **Matches**: Only the word is shared with `voice:generation`, which produces speech or text.
- **Status**: approved
- **Warrant**: generat- 249 / 72; agenda G01-G10
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### geometry (`geometry`)

- **Definition**: Geometry is a task that recovers shape or correspondence: where each point of a face or scene is in 3D or in another image.
- **Scope**: Includes 3D face models and fitting, UV atlases, dense features for correspondence, NeRF and Gaussian scene reconstruction, and camera registration. Excludes 2D detection and alignment (`detection`).
- **Aliases**: shape recovery, correspondence
- **Example**: [faces-3d-and-correspondence.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-3d-and-correspondence.md).
- **Near miss**: A UV atlas used only as a reference for restoration: building the atlas is `geometry`, using it is `restoration`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: FLAME/3DMM 412 / 30; agenda D01-D10
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### evaluation (`evaluation`)

- **Definition**: Evaluation is a task that tells whether an output is right, and how sure we can be.
- **Scope**: Includes metrics, protocols, hallucination detection, calibration and conformal intervals, human tests and trait audits. Excludes the model being evaluated, which takes its own task. An item that reports how well a method works takes the method's task; `evaluation` is for how to measure: a metric, a protocol, a test design.
- **Aliases**: assessment, metrics
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: A calibrated age distribution: producing it is `estimation`; checking its coverage is `evaluation`.
- **Kind**: happening
- **Facet**: `task`
- **Matches**: `agents:eval`, `voice:evaluation` and `recommending:evaluation` are the same activity on other outputs: related, not the same scheme.
- **Status**: approved
- **Warrant**: metric / eval / benchmark 249 / 187 / 185; agenda E01-E07
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 1: one rater took 7 method results as `evaluation`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### storage (`records`)

- **Definition**: Storage is a task that decides what is stored about images and faces, and in what format.
- **Scope**: Includes provenance (C2PA, EXIF, XMP), the face store's tables, decisions and hints, export and consent. Excludes the review screens' design (`ux`).
- **Aliases**: records, provenance, metadata, store
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md), D24 export.
- **Near miss**: Capture-type inference from EXIF: it reads a category from the file, so `estimation`.
- **Kind**: happening
- **Facet**: `task`
- **Status**: approved
- **Warrant**: provenance 44; decision / hint 25 / 7
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled after round 1's name test (both readers read it as documents such as birth certificates). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

## Grounding values (`grounding`)

### same subject (`same-subject`)

- **Definition**: Same subject is a grounding in which the method or output uses images of the same person or thing from other captures.
- **Scope**: Includes reference photos, galleries, personal calibration, personal adapters and per-person atlases. The subject is the person for a person-level output and the photo for a photo-level one. An identity-conditioned generator (IP-Adapter, InstantID, PuLID) takes a photo of the person to make a new image: that photo is a reference photo, so `same-subject`.
- **Aliases**: personal, reference-based, subject-specific
- **Example**: [faces-reference-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-reference-restoration.md).
- **Near miss**: BioDDM's identity guidance: the identity comes from the degraded input itself, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`
- **Status**: approved
- **Warrant**: reference 732 / 85; personal calibration in faces-age-estimation.md
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 2: `h01`, `h34`, `h38` split). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### same capture (`same-capture`)

- **Definition**: Same capture is a grounding in which the method uses several images of one capture, with no other capture of the subject.
- **Scope**: Includes bursts, repeated scans of one print or negative, and frames of one video shot. Excludes photos of the same person from other events (`same-subject`). A metric that compares an output with its ground truth is not `same-capture`: the ground truth is not an input.
- **Aliases**: multi-frame, burst
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md), multi-scan and burst super-resolution (P0).
- **Near miss**: Two prints made from the same negative: both copy one capture, so `same-capture`, even though they are different objects.
- **Kind**: property
- **Facet**: `grounding`
- **Status**: approved
- **Warrant**: burst and multi-scan sections of faces-restoration.md
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 2: `h02`, `h47`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### single image (`single-image`)

- **Definition**: Single image is a grounding in which the method uses only the one image being processed, plus whatever its model learned from other data.
- **Scope**: Includes blind restorers, population age models applied to one face, and dating one photo from the faces in it. Excludes any use of another image of the subject (`same-subject`, `same-capture`).
- **Aliases**: blind, single-photo
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md), blind face restorers (C1).
- **Near miss**: A population age model's training data: it is learned prior, not evidence about this subject, so the item stays `single-image`.
- **Kind**: property
- **Facet**: `grounding`
- **Status**: approved
- **Warrant**: blind 108 / 37
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### population only (`population-only`)

- **Definition**: Population only is a grounding in which the method uses statistics over many subjects and no image of this one.
- **Scope**: Includes a decade prior on dates, an archive's age distribution and growth curves. Excludes a model applied to an image of the subject (`single-image`).
- **Aliases**: prior only
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md), uniform versus archive decade prior.
- **Near miss**: A scene prior from the photo's own pixels: it reads this image, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`
- **Status**: approved
- **Warrant**: prior 387 / 118 (all senses)
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### no subject evidence (`none`)

- **Definition**: No subject evidence is a grounding for items that use no image or statistic about a subject.
- **Scope**: Includes infrastructure, licences, theorems, process rules and standards. Excludes population statistics (`population-only`). Use it only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- **Aliases**: none, not applicable
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md), the GPU and queue in What already exists.
- **Near miss**: A licence that forbids training on a dataset: still `none`, because no subject evidence is used.
- **Kind**: property
- **Facet**: `grounding`
- **Status**: approved
- **Warrant**: Step 5: 7 of 60 build items
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 1: `r15`, `r34`, `r46`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

## Evidence values (`evidence`)

### real degraded photos (`real-photos`)

- **Definition**: Real degraded photos is a kind of support in which the result was measured on real degraded, archival or operational images.
- **Scope**: Includes NIST's government photos, real scans and prints, and real bursts. Excludes clean benchmark photos degraded by a script (`benchmark`). Strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Aliases**: real photos, real-world data
- **Example**: [README.md](https://github.com/jburnhams/visual-research/blob/809bbd5/specs/nist-fate-age/README.md).
- **Near miss**: A test on FFHQ with added grain: the photos are real but the degradation is synthetic, so `benchmark`.
- **Kind**: property
- **Facet**: `evidence`
- **Matches**: Close to `voice:real-data`, which is about training data, not test images.
- **Status**: approved
- **Warrant**: real photo / scan / real-world 54 / 28
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled after round 1's name test (both readers could not tell it from a benchmark of real photos). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### benchmark (`benchmark`)

- **Definition**: Benchmark is a kind of support in which the result was measured on a public dataset, including synthetic degradations of clean images.
- **Scope**: Includes AgeDB, CALFW, FFHQ-Ref, CelebRef and MORPH results. Synthetic degradations and web or celebrity benchmarks are one value, because a paper's table usually reports both (CQ3).
- **Aliases**: public data, dataset results
- **Example**: [README.md](https://github.com/jburnhams/visual-research/blob/809bbd5/papers/age-estimation-benchmark/README.md).
- **Near miss**: A NIST evaluation on sequestered operational photos: `real-photos`, because the images are real and unseen.
- **Kind**: property
- **Facet**: `evidence`
- **Matches**: `agents:benchmark` and `voice:benchmark` name a published test set for models; here the label is the support behind a claim.
- **Status**: approved
- **Warrant**: benchmark 185; synthetic degrad- 22 / 16
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### mathematical proof (`theory`)

- **Definition**: Mathematical proof is a kind of support that derives the claim mathematically: a theorem or a derivation.
- **Scope**: Includes theorems (Deep Sets, the perception-distortion trade-off) and closed-form results. Excludes a description with no proof (`account`). Only when the item itself gives or reports the proof.
- **Aliases**: proof, theory
- **Example**: [README.md](https://github.com/jburnhams/visual-research/blob/809bbd5/papers/deep-sets/README.md).
- **Near miss**: DDNM's exact range-space consistency: it is derived, but the item reports timings too, so `benchmark` if it states them.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: Step 5: 2 of 60 build items
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 1: `r07`, `r45`). 2026-11-30 relabelled after round 2's name test (one reader read it as a framework in both rounds; not yet retested). 2026-12-07 relabelled from "proof" after round 3's name test (both readers read it as any evidence that settles a claim). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### unmeasured claim (`account`)

- **Definition**: Unmeasured claim is a kind of support that describes or claims without a measurement the item reports.
- **Scope**: Includes model cards, standards, READMEs, a method described without its numbers, and unreadable sources. Excludes our own proposals (`proposal`). A measured number the item states makes it `benchmark` or `real-photos`, even if the data are not named.
- **Aliases**: description only, account, description, claim
- **Example**: [README.md](https://github.com/jburnhams/visual-research/blob/809bbd5/repos/meintime/README.md).
- **Near miss**: A paper whose table shows a result: `benchmark`, if the item states the number.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: Step 5: 13 of 60 build items
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 "item as written" rule (step 5, `t02`). 2026-11-30 relabelled after round 1's name test (both readers read it as testimony or a provenance record). 2026-11-30 scope note (round 1: `r14`, `r22`, `r25`). 2026-11-30 relabelled after round 2's name test (both readers read "description only" as a verbal description of the person; not yet retested). 2026-12-07 retested in round 3's name test: both readers right. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### our proposal (`proposal`)

- **Definition**: Our proposal is a kind of support that is our own decision, experiment or open question, not yet tested.
- **Scope**: Includes the design's decisions D1-D26, experiments F1-F20, corrections to the agenda and Open items. An item becomes another value once an experiment reports. A correction to the agenda or a citation is `proposal` unless it quotes a measured result, as in `recommending`. A conclusion that cites a theorem stays `proposal`.
- **Aliases**: proposal, our design
- **Example**: [experiments.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/experiments.md).
- **Near miss**: A correction to the agenda that quotes a source's number: it rests on the source, so it takes that source's value.
- **Kind**: property
- **Facet**: `evidence`
- **Matches**: Same concept as `recommending:proposal`.
- **Status**: approved
- **Warrant**: D1-D26, F1-F20
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (round 1: `r02`, `r34`, `r45`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

## Kernel terms

### capture (`capture`)

- **Definition**: Capture is an event in which a camera records light at one moment.
- **Scope**: One capture can give a negative, several prints, scans and files. Excludes the objects and files that copy it.
- **Aliases**: photo (event sense), shot
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md), capture time versus digitisation time.
- **Near miss**: A scan of a print: a copy of the capture, made later.
- **Kind**: happening
- **Related**: `capture-date`, `scan`
- **Matches**: `agents:recording` has the alias "capture" for keeping context-window content: only the word is shared.
- **Status**: approved
- **Warrant**: capture 78 / 35; harvest set 5
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### film negative (`film-negative`)

- **Definition**: Film negative is a physical object: the developed film from an analogue capture.
- **Scope**: Includes colour and black-and-white negatives and slides (positive film). The label is not plain "negative" (homonym 10).
- **Aliases**: negative, slide (positive film)
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md), multi-scan of a negative.
- **Near miss**: `hard-negative`: a pair of different people that look alike, a recognition term.
- **Kind**: thing
- **Related**: `capture`, `print`
- **Status**: approved
- **Warrant**: negative 60 / 31 (both senses); harvest homonym 10
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### print (`print`)

- **Definition**: Print is a physical copy of a capture on paper.
- **Scope**: Includes photographic prints and album pages. Excludes digital files.
- **Aliases**: photograph (object sense)
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md).
- **Near miss**: A rephotographed print: a new digital capture of the print, with its own date.
- **Kind**: thing
- **Related**: `scan`
- **Status**: approved
- **Warrant**: print 213 / 88 (includes other words); harvest set 5
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### scan (`scan`)

- **Definition**: Scan is a digital file made by digitising a print or film negative.
- **Scope**: Includes flatbed and film scans and rephotographs of prints. Its file date is the scan date, not the capture date.
- **Aliases**: digitisation, rephotograph
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md), metadata section.
- **Near miss**: A born-digital photo: its file is the capture itself, not a copy.
- **Kind**: thing
- **Related**: `scan-date`
- **Status**: approved
- **Warrant**: scan 295 / 77; harvest set 5
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### derivative (`derivative`)

- **Definition**: Derivative is an image file made from another image by processing.
- **Scope**: Includes crops, restorations, composites and exports. C2PA records it with its ingredients.
- **Aliases**: edited copy
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md), D24.
- **Near miss**: A scan: made from a physical object, not from another file.
- **Kind**: thing
- **Status**: approved
- **Warrant**: derivative 2 / 2; C2PA's term; harvest set 5
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### capture date (`capture-date`)

- **Definition**: Capture date is a property of a capture: the date on which it was made.
- **Scope**: EXIF's DateTimeOriginal on a born-digital photo; unknown and inferred for a scan.
- **Aliases**: date taken, DateTimeOriginal
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md).
- **Near miss**: `scan-date`: when the file was made from a print.
- **Kind**: property
- **Related**: `scan-date`
- **Status**: approved
- **Warrant**: capture date 9 / 6; harvest set 7
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### scan date (`scan-date`)

- **Definition**: Scan date is a property of a scan: the date on which the print or film negative was digitised.
- **Scope**: Often what a scan's file metadata holds, and must not be read as the capture date.
- **Aliases**: digitisation date
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md), capture time versus digitisation time.
- **Near miss**: `capture-date`.
- **Kind**: property
- **Status**: approved
- **Warrant**: scan date / digitis- 8 / 4; harvest set 7
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### face (`face`)

- **Definition**: Face is a region of one image that a detector found and that is taken to show one person.
- **Scope**: Includes its box, landmarks and crop. In the face store it is one row. Excludes the person shown (`person`).
- **Aliases**: face crop, face region
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md).
- **Near miss**: The person's face in life: say `person`, since one person has many faces in this sense.
- **Kind**: thing
- **Related**: `person`
- **Status**: approved
- **Warrant**: face 3,930 / 157 (all senses); harvest homonym 5
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### face observation (`face-observation`)

- **Definition**: Face observation is a record of what one capture shows of one face: where it is, its crop, pose, quality and embeddings.
- **Scope**: The agenda's `Observation`. Several scans or copies of one capture count as one observation when judging how much is known about a person. Excludes the face region of a single file (`face`) and the person (`person`).
- **Aliases**: observation, identity observation
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md), conclusion 4.
- **Near miss**: Two scans of one print: two `face` regions, one face observation.
- **Kind**: thing
- **Related**: `face`, `capture`, `person`
- **Status**: approved
- **Warrant**: agenda longitudinal-facial-reconstruction.md, data model (`Observation`); competency question 10
- **History**: 2026-12-07 added (T10, competency question 10 had no entry). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### person (`person`)

- **Definition**: Person is a real human who appears in the archive.
- **Scope**: Excludes the face store's record of them (`identity-record`) and their embedding.
- **Aliases**: individual, subject
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md).
- **Near miss**: An identity record that merges two siblings: one record, two persons.
- **Kind**: thing
- **Related**: `identity-record`
- **Matches**: Only the word is shared with `agents:person` (a human who decides). `recommending:person` is the profile an engine recommends to: related.
- **Status**: approved
- **Warrant**: person 450 / 110; harvest set 3
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### identity record (`identity-record`)

- **Definition**: Identity record is a row in the face store that groups faces believed to be one person.
- **Scope**: Includes named and unnamed records and Immich clusters. It can be wrong; a person is not.
- **Aliases**: identity, cluster (Immich)
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md), What already exists.
- **Near miss**: An embedding's "identity": a direction in a vector space, not a stored record.
- **Kind**: thing
- **Related**: `person`
- **Status**: approved
- **Warrant**: identit- 735 / 122 (all senses); strata-models `identities`; harvest set 3
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### embedding (`embedding`)

- **Definition**: Embedding is a vector a model computes from an image to represent it, such as a face's identity.
- **Scope**: Includes ArcFace and AdaFace vectors, prototypes and centroids. Never committed to the repo.
- **Aliases**: feature vector, template, prototype
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md), embeddings and quality.
- **Near miss**: A recognition template: several embeddings of one person kept together.
- **Kind**: thing
- **Status**: approved
- **Warrant**: embedding 242 / 63; harvest set 11
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### hard negative (`hard-negative`)

- **Definition**: Hard negative is a pair of faces of different people that a recogniser is likely to match.
- **Scope**: Includes siblings, twins, cousins and parents at the same age.
- **Aliases**: impostor (look-alike), sibling impostor
- **Example**: [faces-identity.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-identity.md), relatives and twins.
- **Near miss**: `film-negative`.
- **Kind**: role
- **Status**: approved
- **Warrant**: hard negative 12 / 8; sibling 158 / 50; harvest set 14
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### reference photo (`reference-photo`)

- **Definition**: Reference photo is a role an image plays: another photo of the same person given to a method as input about how they look.
- **Scope**: Includes reference sets for ReF-LDM and galleries for personal calibration. The label is not plain "reference" (homonym 1).
- **Aliases**: reference, exemplar, reference image
- **Example**: [faces-reference-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-reference-restoration.md).
- **Near miss**: `ground-truth-image`: the true image a metric compares against, never an input.
- **Kind**: role
- **Matches**: Same role as `voice:reference-clip` for audio.
- **Status**: approved
- **Warrant**: reference 732 / 85 (all senses); harvest homonym 1
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### ground-truth image (`ground-truth-image`)

- **Definition**: Ground-truth image is a role an image plays: the true image an output is scored against.
- **Scope**: Includes the sharp original behind a synthetic degradation. Excludes any input to the method.
- **Aliases**: ground truth, original, full reference
- **Example**: [experiments.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/experiments.md), F13.
- **Near miss**: `reference-photo`.
- **Kind**: role
- **Matches**: Like `voice:hidden-reference` in a listening test.
- **Status**: approved
- **Warrant**: ground truth 29 / 22
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### chronological age (`chronological-age`)

- **Definition**: Chronological age is a measure of the time from a person's birth to a capture.
- **Scope**: Capture date minus birth date. The target of our age models.
- **Aliases**: real age, age
- **Example**: [faces-age-estimation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-age-estimation.md), three ages kept apart.
- **Near miss**: `apparent-age`.
- **Kind**: property
- **Status**: approved
- **Warrant**: chronological 24 / 11; harvest set 6
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### apparent age (`apparent-age`)

- **Definition**: Apparent age is a measure of how old people guess a person is from their face.
- **Scope**: The mean of raters' guesses, as in ChaLearn LAP.
- **Aliases**: perceived age
- **Example**: [faces-age-estimation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-age-estimation.md).
- **Near miss**: `chronological-age`: a fact, not a guess.
- **Kind**: property
- **Status**: approved
- **Warrant**: apparent age 19 / 9; harvest set 6
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### biological age (`biological-age`)

- **Definition**: Biological age is an age that would measure the body's ageing, not time since birth.
- **Scope**: No stored source measures it from faces: FAHR-Face and FaceAge+ regress chronological age.
- **Aliases**: health age
- **Example**: [faces-age-estimation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-age-estimation.md), where the agenda needs correcting.
- **Near miss**: A face model's age output: chronological unless it was trained on another target.
- **Kind**: property
- **Status**: approved
- **Warrant**: biological age 8 / 6; harvest set 6
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### super-resolution (`super-resolution`)

- **Definition**: Super-resolution is restoration that increases an image's pixel resolution.
- **Scope**: Includes single-image, multi-frame and reference-based super-resolution.
- **Aliases**: upscaling, SR
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md).
- **Near miss**: Plain denoising: same resolution, so `restoration` only.
- **Kind**: happening
- **Broader**: `restoration`
- **Status**: approved
- **Warrant**: super-resol- 51 / 24; harvest set 1
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### 3D fit (`3d-fit`)

- **Definition**: 3D fit is a parametric 3D model's parameters estimated from one or more images.
- **Scope**: Includes DECA, MICA and FLAME fits. Excludes a restored photo, which the agenda also calls a reconstruction (homonym 9).
- **Aliases**: 3D reconstruction, fitting
- **Example**: [faces-3d-and-correspondence.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-3d-and-correspondence.md).
- **Near miss**: A UV atlas: built on fits, but a texture, not a shape.
- **Kind**: thing
- **Status**: approved
- **Warrant**: reconstruct- 96 / 40 (all senses); fitting 41 / 14; harvest homonym 9
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### composite portrait (`composite-portrait`)

- **Definition**: Composite portrait is a new image of a person made from several photos of them.
- **Scope**: Includes canonical portraits and age-binned portraits. The agenda's programme B outputs are these.
- **Aliases**: composite, canonical portrait, reconstruction
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md).
- **Near miss**: A restored photo: one capture recovered.
- **Kind**: thing
- **Related**: `generation`
- **Status**: approved
- **Warrant**: composite / portrait 30 / 51; harvest set 4
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### re-ageing (`re-ageing`)

- **Definition**: Re-ageing is generation that shows a person at another age.
- **Scope**: Includes ageing and de-ageing.
- **Aliases**: ageing, aging, age transformation, de-ageing
- **Hidden**: reaging, re-aging
- **Example**: [faces-generation-and-ageing.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-generation-and-ageing.md).
- **Near miss**: Age estimation: reads an age, makes no image.
- **Kind**: happening
- **Broader**: `generation`
- **Status**: approved
- **Warrant**: re-ag 115 / 21; harvest set 2
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### degradation (`degradation`)

- **Definition**: Degradation is a process that made an image worse than the scene, such as blur, noise, grain, compression or damage.
- **Scope**: Known or blind. Synthetic degradations are applied to clean images for testing.
- **Aliases**: damage, corruption
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md).
- **Near miss**: Low resolution in a sharp photo of a small face: a size, not a degradation of the capture.
- **Kind**: happening
- **Status**: approved
- **Warrant**: degrad- 226 / 61; harvest set 13
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### generative prior (`generative-prior`)

- **Definition**: Generative prior is a body of knowledge in a trained image model about what images look like, used to fill in what the input lacks.
- **Scope**: Includes StyleGAN, codebooks and diffusion models inside restorers. The label is not plain "prior" (homonym 2).
- **Aliases**: learned prior
- **Example**: [faces-restoration.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-restoration.md).
- **Near miss**: `prior-distribution`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: prior 387 / 118 (all senses); harvest homonym 2
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### prior distribution (`prior-distribution`)

- **Definition**: Prior distribution is a probability distribution over a quantity before the evidence is counted.
- **Scope**: Includes a decade prior over dates and an age model's training-label distribution.
- **Aliases**: base rate
- **Example**: [faces-photo-dating.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-photo-dating.md).
- **Near miss**: `generative-prior`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: harvest homonym 2
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### observed detail (`observed-detail`)

- **Definition**: Observed detail is a detail in an output that is supported by the input image's own pixels.
- **Scope**: The agenda's first evidence level.
- **Aliases**: observed
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md), evidence levels.
- **Near miss**: A detail consistent with the input but not determined by it: `synthesised-detail`.
- **Kind**: property
- **Status**: approved
- **Warrant**: observed 27 / 16; harvest set 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### transferred detail (`transferred-detail`)

- **Definition**: Transferred detail is a detail in an output taken from a reference photo of the same person.
- **Scope**: The agenda's second evidence level.
- **Aliases**: transferred
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: A detail a model learned from many people: `synthesised-detail`.
- **Kind**: property
- **Status**: approved
- **Warrant**: transferred 7 / 6; harvest set 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### inferred detail (`inferred-detail`)

- **Definition**: Inferred detail is a detail in an output reasoned from evidence rather than seen, such as an age-adjusted trait.
- **Scope**: The agenda's third evidence level.
- **Aliases**: inferred
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: `transferred-detail`: copied, not reasoned. A detail a model fills in from what it learned about faces in general is `synthesised-detail`: an inferred detail is reasoned from evidence about this subject.
- **Kind**: property
- **Status**: approved
- **Warrant**: inferred 67 / 43 (all senses); harvest set 8
- **History**: 2026-11-30 added. 2026-11-30 near miss against learned priors (round 2 name test). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### synthesised detail (`synthesised-detail`)

- **Definition**: Synthesised detail is a detail in an output that comes from a generative prior and no evidence about this subject.
- **Scope**: It may be true or false; it is unsupported, not wrong.
- **Aliases**: unsupported detail, synthesized
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: `hallucination`: a detail known to be false.
- **Kind**: property
- **Status**: approved
- **Warrant**: synthesi[sz]ed 43 / 23; unsupported 6 / 5; harvest set 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### false detail (`hallucination`)

- **Definition**: False detail is a detail in an output that is false about the subject.
- **Scope**: Needs a ground truth or the person's other photos to show. Includes copied reference age and sibling traits.
- **Aliases**: hallucination
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md), hallucination evaluation.
- **Near miss**: `synthesised-detail`: unsupported but possibly true.
- **Kind**: property
- **Status**: approved
- **Warrant**: hallucinat- 125 / 27; harvest set 8
- **History**: 2026-11-30 added. 2026-11-30 relabelled after round 1's name test (both readers read it as any unsupported detail, which is `synthesised-detail`). 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### identity fidelity (`identity-fidelity`)

- **Definition**: Identity fidelity is a measure of how far an output is judged the same person as the truth by an untouched recogniser.
- **Scope**: Measured with AdaFace (D4). Excludes pixel agreement.
- **Aliases**: identity similarity, ID similarity
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md), metrics.
- **Near miss**: `pixel-fidelity`.
- **Kind**: property
- **Status**: approved
- **Warrant**: fidelity 92 / 40 (all senses); harvest homonym 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### pixel fidelity (`pixel-fidelity`)

- **Definition**: Pixel fidelity is a measure of how close an output is to a ground-truth image pixel by pixel or in a perceptual feature space.
- **Scope**: Includes PSNR, SSIM, LPIPS and DISTS.
- **Aliases**: distortion, PSNR
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: `identity-fidelity`.
- **Kind**: property
- **Status**: approved
- **Warrant**: harvest homonym 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### faithfulness (`faithfulness`)

- **Definition**: Faithfulness is a measure of how far every detail of an output is supported by evidence, and labelled with its level.
- **Scope**: Checked by masks of observed and synthesised regions and by the family trait audit.
- **Aliases**: evidence faithfulness
- **Example**: [system.md](https://github.com/jburnhams/visual-research/blob/809bbd5/design/faces/system.md), D15.
- **Near miss**: `pixel-fidelity`: an output can be close to the truth by luck and unfaithful.
- **Kind**: property
- **Status**: approved
- **Warrant**: faithful 6 / 4; harvest homonym 8
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### trait (`trait`)

- **Definition**: Trait is a visible distinctive feature of a person, such as a mole, scar or brow shape.
- **Scope**: Used in the family trait audit when seen in at least two independent photos.
- **Aliases**: distinctive feature
- **Example**: [faces-fidelity-and-evaluation.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-fidelity-and-evaluation.md).
- **Near miss**: A sibling's shared family resemblance: not one person's trait.
- **Kind**: property
- **Status**: approved
- **Warrant**: trait 109 / 40
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### 3D face model (`3d-face-model`)

- **Definition**: 3D face model is a parametric model of head shape and expression, such as FLAME.
- **Scope**: Includes FLAME and BFM. Methods that use one are `geometry` or use its frame; 2D methods do not (CQ12).
- **Aliases**: 3DMM, morphable model
- **Example**: [faces-3d-and-correspondence.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-3d-and-correspondence.md).
- **Near miss**: A depth map from one photo: shape without a shared parameter space.
- **Kind**: thing
- **Status**: approved
- **Warrant**: FLAME / 3DMM 412 / 30
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).

### personal adapter (`personal-adapter`)

- **Definition**: Personal adapter is a small set of weights trained on one person's photos to adapt a model to them.
- **Scope**: Includes LoRA and per-person fine-tunes.
- **Aliases**: LoRA, fine-tune, personalisation
- **Example**: [faces-generation-and-ageing.md](https://github.com/jburnhams/visual-research/blob/809bbd5/faces-generation-and-ageing.md), personal adapters.
- **Near miss**: A reference photo given at run time: no training.
- **Kind**: thing
- **Status**: approved
- **Warrant**: adapter / LoRA 348 / 33; harvest set 9
- **History**: 2026-11-30 added. 2026-12-07 approved (stage 1 adopted; subject to Jonathan's veto).
