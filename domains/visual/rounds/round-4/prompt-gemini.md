# Rater prompt: visual taxonomy, stage 1, round 4

You are classifying 10 items for a taxonomy probe test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a private research repo on visual AI for one person's projects. Its first area is longitudinal faces: recognising, dating and ageing faces across a family photo archive (scans of prints and negatives, and digital photos), restoring damaged or small faces, and making portraits of a person at a given age, while keeping track of which details are supported by evidence. An item is either one source the repo has read (its title and one-line summary) or one finding, decision or experiment from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `faces-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- task: the task whose output would change if the item were acted on. A method used inside another task takes the task it is used for in the item (an identity score used to judge restorers is `evaluation`). An item that reports how well a method works takes the method's task; `evaluation` is for how to measure (a metric, a protocol, a test design). A dataset or a licence takes the task it serves. A review loop takes the task whose output it improves. An Open, "not stored" or correction note takes the task of the question its doc answers.
- grounding: the widest source of evidence about the subject that the item uses, widest first: `same-subject`, `same-capture`, `single-image`, `population-only`, `none`. The subject is what the output is about: the photo for a photo-level output (a date, a capture type), the person for a person-level output (identity, age, a portrait). Knowledge a model learned from other people's images, including its training data, is not evidence about the subject. `none` only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- evidence: the strongest support the item itself reports, strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`. Take the item as written: a finding that describes a method without its numbers is `account`, even if the paper has numbers; a measured number the item states makes it `benchmark` (or `real-photos`), even if the data are not named. A finding under "What we conclude", "Experiments this suggests", "Where the agenda needs correcting" or "Open", and anything from `design/`, is `proposal` unless it quotes a measured result; then it takes that result's support. `theory` only when the item itself gives or reports the proof; a conclusion that cites a theorem stays `proposal`.
- A source that could not be read takes the task and grounding of what its item says it was cited for, and `account`.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,task,grounding,evidence,note
```

## The questions and their values

- **task**: Which task is it about? Values: `estimation`, `generation`, `geometry`, `recognition`, `detection`, `restoration`, `evaluation`, `records`
- **grounding**: What subject-specific evidence does the method or output rest on? Values: `population-only`, `single-image`, `none`, `same-capture`, `same-subject`
- **evidence**: What kind of support stands behind it? Values: `proposal`, `benchmark`, `account`, `real-photos`, `theory`

## Definitions of the values

### mathematical proof (`theory`)

- **Definition**: Mathematical proof is a kind of support that derives the claim mathematically: a theorem or a derivation.
- **Scope**: Includes theorems (Deep Sets, the perception-distortion trade-off) and closed-form results. Excludes a description with no proof (`account`). Only when the item itself gives or reports the proof.
- **Aliases**: proof, theory
- **Near miss**: DDNM's exact range-space consistency: it is derived, but the item reports timings too, so `benchmark` if it states them.
- **Kind**: property
- **Facet**: `evidence`

### benchmark (`benchmark`)

- **Definition**: Benchmark is a kind of support in which the result was measured on a public dataset, including synthetic degradations of clean images.
- **Scope**: Includes AgeDB, CALFW, FFHQ-Ref, CelebRef and MORPH results. Round 1 tests whether synthetic degradations need their own value (CQ3).
- **Aliases**: public data, dataset results
- **Near miss**: A NIST evaluation on sequestered operational photos: `real-photos`, because the images are real and unseen.
- **Kind**: property
- **Facet**: `evidence`

### generation (`generation`)

- **Definition**: Generation is a task that makes an image that no capture shows.
- **Scope**: Includes identity-conditioned portraits, re-ageing, de-ageing, composites and novel views. Excludes recovering a captured image, even with a strong generative prior (`restoration`).
- **Aliases**: synthesis, editing
- **Near miss**: CodeFormer at w = 0: almost every detail is synthesised, but it restores one capture, so `restoration`.
- **Kind**: happening
- **Facet**: `task`

### unmeasured claim (`account`)

- **Definition**: Unmeasured claim is a kind of support that describes or claims without a measurement the item reports.
- **Scope**: Includes model cards, standards, READMEs, a method described without its numbers, and unreadable sources. Excludes our own proposals (`proposal`). A measured number the item states makes it `benchmark` or `real-photos`, even if the data are not named.
- **Aliases**: description only, account, description, claim
- **Near miss**: A paper whose table shows a result: `benchmark`, if the item states the number.
- **Kind**: property
- **Facet**: `evidence`

### restoration (`restoration`)

- **Definition**: Restoration is a task that recovers a better version of an existing image of a real capture.
- **Scope**: Includes denoising, deblurring, super-resolution, blind, reference-based and multi-frame restoration, and inverse-problem solvers. Excludes making an image no capture shows (`generation`).
- **Aliases**: enhancement, image restoration, face restoration
- **Near miss**: A canonical portrait built from many photos: no single capture is being recovered, so `generation`.
- **Kind**: happening
- **Facet**: `task`

### evaluation (`evaluation`)

- **Definition**: Evaluation is a task that tells whether an output is right, and how sure we can be.
- **Scope**: Includes metrics, protocols, hallucination detection, calibration and conformal intervals, human tests and trait audits. Excludes the model being evaluated, which takes its own task. An item that reports how well a method works takes the method's task; `evaluation` is for how to measure: a metric, a protocol, a test design.
- **Aliases**: assessment, metrics
- **Near miss**: A calibrated age distribution: producing it is `estimation`; checking its coverage is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### estimation (`estimation`)

- **Definition**: Estimation is a task that reads a quantity or a category from an image, such as an age, a date or a capture type.
- **Scope**: Includes age estimation, photo dating, capture-type inference, pose and expression readouts, and review loops that improve them. Excludes 3D shape (`geometry`) and identity (`recognition`).
- **Aliases**: age estimation, dating, inference
- **Near miss**: Re-ageing a face to a target age: it makes a new image, so `generation`.
- **Kind**: happening
- **Facet**: `task`

### geometry (`geometry`)

- **Definition**: Geometry is a task that recovers shape or correspondence: where each point of a face or scene is in 3D or in another image.
- **Scope**: Includes 3D face models and fitting, UV atlases, dense features for correspondence, NeRF and Gaussian scene reconstruction, and camera registration. Excludes 2D detection and alignment (`detection`).
- **Aliases**: shape recovery, correspondence
- **Near miss**: A UV atlas used only as a reference for restoration: building the atlas is `geometry`, using it is `restoration`.
- **Kind**: happening
- **Facet**: `task`

### real degraded photos (`real-photos`)

- **Definition**: Real degraded photos is a kind of support in which the result was measured on real degraded, archival or operational images.
- **Scope**: Includes NIST's government photos, real scans and prints, and real bursts. Excludes clean benchmark photos degraded by a script (`benchmark`). Strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Aliases**: real photos, real-world data
- **Near miss**: A test on FFHQ with added grain: the photos are real but the degradation is synthetic, so `benchmark`.
- **Kind**: property
- **Facet**: `evidence`

### our proposal (`proposal`)

- **Definition**: Our proposal is a kind of support that is our own decision, experiment or open question, not yet tested.
- **Scope**: Includes the design's decisions D1-D26, experiments F1-F20, corrections to the agenda and Open items. An item becomes another value once an experiment reports. A correction to the agenda or a citation is `proposal` unless it quotes a measured result, as in `recommending`. A conclusion that cites a theorem stays `proposal`.
- **Aliases**: proposal, our design
- **Near miss**: A correction to the agenda that quotes a source's number: it rests on the source, so it takes that source's value.
- **Kind**: property
- **Facet**: `evidence`

### no subject evidence (`none`)

- **Definition**: No subject evidence is a grounding for items that use no image or statistic about a subject.
- **Scope**: Includes infrastructure, licences, theorems, process rules and standards. Excludes population statistics (`population-only`). Use it only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- **Aliases**: none, not applicable
- **Near miss**: A licence that forbids training on a dataset: still `none`, because no subject evidence is used.
- **Kind**: property
- **Facet**: `grounding`

### storage (`records`)

- **Definition**: Storage is a task that decides what is stored about images and faces, and in what format.
- **Scope**: Includes provenance (C2PA, EXIF, XMP), the face store's tables, decisions and hints, export and consent. Excludes the review screens' design (`ux`).
- **Aliases**: records, provenance, metadata, store
- **Near miss**: Capture-type inference from EXIF: it reads a category from the file, so `estimation`.
- **Kind**: happening
- **Facet**: `task`

### recognition (`recognition`)

- **Definition**: Recognition is a task that decides who a face is, or whether two faces are the same person.
- **Scope**: Includes embeddings, verification, identification against a gallery, clustering, thresholds and relatives as hard negatives. Excludes using an identity score to judge a restored face (`evaluation`).
- **Aliases**: face recognition, identification, verification
- **Near miss**: An identity score used to rank restorers: the task it changes is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### same subject (`same-subject`)

- **Definition**: Same subject is a grounding in which the method or output uses images of the same person or thing from other captures.
- **Scope**: Includes reference photos, galleries, personal calibration, personal adapters and per-person atlases. The subject is the person for a person-level output and the photo for a photo-level one. An identity-conditioned generator (IP-Adapter, InstantID, PuLID) takes a photo of the person to make a new image: that photo is a reference photo, so `same-subject`.
- **Aliases**: personal, reference-based, subject-specific
- **Near miss**: BioDDM's identity guidance: the identity comes from the degraded input itself, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### population only (`population-only`)

- **Definition**: Population only is a grounding in which the method uses statistics over many subjects and no image of this one.
- **Scope**: Includes a decade prior on dates, an archive's age distribution and growth curves. Excludes a model applied to an image of the subject (`single-image`).
- **Aliases**: prior only
- **Near miss**: A scene prior from the photo's own pixels: it reads this image, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### single image (`single-image`)

- **Definition**: Single image is a grounding in which the method uses only the one image being processed, plus whatever its model learned from other data.
- **Scope**: Includes blind restorers, population age models applied to one face, and dating one photo from the faces in it. Excludes any use of another image of the subject (`same-subject`, `same-capture`).
- **Aliases**: blind, single-photo
- **Near miss**: A population age model's training data: it is learned prior, not evidence about this subject, so the item stays `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### same capture (`same-capture`)

- **Definition**: Same capture is a grounding in which the method uses several images of one capture, with no other capture of the subject.
- **Scope**: Includes bursts, repeated scans of one print or negative, and frames of one video shot. Excludes photos of the same person from other events (`same-subject`). A metric that compares an output with its ground truth is not `same-capture`: the ground truth is not an input.
- **Aliases**: multi-frame, burst
- **Near miss**: Two prints made from the same negative: both copy one capture, so `same-capture`, even though they are different objects.
- **Kind**: property
- **Facet**: `grounding`

### detection (`detection`)

- **Definition**: Detection is a task that finds where faces or objects are in an image and aligns them for later steps.
- **Scope**: Includes detectors, landmarks, alignment to a template, detector scale and minimum face size. Excludes deciding who a detected face is (`recognition`) and dense correspondence between photos (`geometry`).
- **Aliases**: face detection, alignment
- **Near miss**: Landmark-based 3D fitting: it uses landmarks but produces shape, so `geometry`.
- **Kind**: happening
- **Facet**: `task`

## Items

```csv
id,item,from
v01,"[AdaFace / Results] On low-quality surveillance video, matched against a single still, AdaFace trained on MS1MV2 ranks the right person first 65.26% of the time against ArcFace's 57.35%.",papers/adaface/
v02,"[RestoreFormer / Results] On the real web-photo set RestoreFormer scores an FID of 77.33 against GFPGAN's 87.35, and no identity measure is given for real data.",papers/restoreformer/
v03,"[NIST age evaluation / Limits] The entries are mostly commercial black boxes, with no method details and no weights we could use.",specs/nist-fate-age/
v04,"[Burst super-resolution / Results] Averaging the frames scores 35.45 dB on synthetic bursts, below using a single image.",papers/deep-burst-sr/
v05,[When was this photo taken / Bias] Shrinking face crops to 64 px costs 2.6 years of age error on AgeDB against 256 px.,faces-photo-dating.md
v06,"[AdaFace / Results] On AgeDB, AdaFace trained on MS1MV2 scores 98.05 against ArcFace's 98.28.",papers/adaface/
v07,[NIST age evaluation / Results] Most age algorithms err less on larger faces: one goes from 2.8 years at 15 to 79 px between the eyes to 2.1 at 500 to 955 px.,specs/nist-fate-age/
v08,"[NIST age evaluation / For us] Copy NIST's error-by-eye-distance table on our verified faces, with bins taken from the original scans.",specs/nist-fate-age/
v09,"[NIST age evaluation / Results] On sequestered government photos the best average age errors are 2.38 years for visa, 2.43 for application, 2.75 for border and 2.23 for mugshot pictures.",specs/nist-fate-age/
v10,"[NIST identification / Results] On border photos ten or more years apart the median developer's error is 0.261, against 0.022 for visa and border pairs.",specs/nist-frte-1n/
```
