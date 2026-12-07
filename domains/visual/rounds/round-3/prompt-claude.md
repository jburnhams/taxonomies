# Rater prompt: visual taxonomy, stage 1, round 3

You are classifying 60 items for a taxonomy probe test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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

- **task**: Which task is it about? Values: `recognition`, `restoration`, `records`, `estimation`, `detection`, `evaluation`, `generation`, `geometry`
- **grounding**: What subject-specific evidence does the method or output rest on? Values: `same-capture`, `none`, `population-only`, `same-subject`, `single-image`
- **evidence**: What kind of support stands behind it? Values: `account`, `real-photos`, `theory`, `benchmark`, `proposal`

## Definitions of the values

### our proposal (`proposal`)

- **Definition**: Our proposal is a kind of support that is our own decision, experiment or open question, not yet tested.
- **Scope**: Includes the design's decisions D1-D26, experiments F1-F20, corrections to the agenda and Open items. An item becomes another value once an experiment reports. A correction to the agenda or a citation is `proposal` unless it quotes a measured result, as in `recommending`. A conclusion that cites a theorem stays `proposal`.
- **Aliases**: proposal, our design
- **Near miss**: A correction to the agenda that quotes a source's number: it rests on the source, so it takes that source's value.
- **Kind**: property
- **Facet**: `evidence`

### generation (`generation`)

- **Definition**: Generation is a task that makes an image that no capture shows.
- **Scope**: Includes identity-conditioned portraits, re-ageing, de-ageing, composites and novel views. Excludes recovering a captured image, even with a strong generative prior (`restoration`).
- **Aliases**: synthesis, editing
- **Near miss**: CodeFormer at w = 0: almost every detail is synthesised, but it restores one capture, so `restoration`.
- **Kind**: happening
- **Facet**: `task`

### geometry (`geometry`)

- **Definition**: Geometry is a task that recovers shape or correspondence: where each point of a face or scene is in 3D or in another image.
- **Scope**: Includes 3D face models and fitting, UV atlases, dense features for correspondence, NeRF and Gaussian scene reconstruction, and camera registration. Excludes 2D detection and alignment (`detection`).
- **Aliases**: shape recovery, correspondence
- **Near miss**: A UV atlas used only as a reference for restoration: building the atlas is `geometry`, using it is `restoration`.
- **Kind**: happening
- **Facet**: `task`

### restoration (`restoration`)

- **Definition**: Restoration is a task that recovers a better version of an existing image of a real capture.
- **Scope**: Includes denoising, deblurring, super-resolution, blind, reference-based and multi-frame restoration, and inverse-problem solvers. Excludes making an image no capture shows (`generation`).
- **Aliases**: enhancement, image restoration, face restoration
- **Near miss**: A canonical portrait built from many photos: no single capture is being recovered, so `generation`.
- **Kind**: happening
- **Facet**: `task`

### detection (`detection`)

- **Definition**: Detection is a task that finds where faces or objects are in an image and aligns them for later steps.
- **Scope**: Includes detectors, landmarks, alignment to a template, detector scale and minimum face size. Excludes deciding who a detected face is (`recognition`) and dense correspondence between photos (`geometry`).
- **Aliases**: face detection, alignment
- **Near miss**: Landmark-based 3D fitting: it uses landmarks but produces shape, so `geometry`.
- **Kind**: happening
- **Facet**: `task`

### same capture (`same-capture`)

- **Definition**: Same capture is a grounding in which the method uses several images of one capture, with no other capture of the subject.
- **Scope**: Includes bursts, repeated scans of one print or negative, and frames of one video shot. Excludes photos of the same person from other events (`same-subject`). A metric that compares an output with its ground truth is not `same-capture`: the ground truth is not an input.
- **Aliases**: multi-frame, burst
- **Near miss**: Two prints made from the same negative: both copy one capture, so `same-capture`, even though they are different objects.
- **Kind**: property
- **Facet**: `grounding`

### estimation (`estimation`)

- **Definition**: Estimation is a task that reads a quantity or a category from an image, such as an age, a date or a capture type.
- **Scope**: Includes age estimation, photo dating, capture-type inference, pose and expression readouts, and review loops that improve them. Excludes 3D shape (`geometry`) and identity (`recognition`).
- **Aliases**: age estimation, dating, inference
- **Near miss**: Re-ageing a face to a target age: it makes a new image, so `generation`.
- **Kind**: happening
- **Facet**: `task`

### no subject evidence (`none`)

- **Definition**: No subject evidence is a grounding for items that use no image or statistic about a subject.
- **Scope**: Includes infrastructure, licences, theorems, process rules and standards. Excludes population statistics (`population-only`). Use it only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- **Aliases**: none, not applicable
- **Near miss**: A licence that forbids training on a dataset: still `none`, because no subject evidence is used.
- **Kind**: property
- **Facet**: `grounding`

### mathematical proof (`theory`)

- **Definition**: Mathematical proof is a kind of support that derives the claim mathematically: a theorem or a derivation.
- **Scope**: Includes theorems (Deep Sets, the perception-distortion trade-off) and closed-form results. Excludes a description with no proof (`account`). Only when the item itself gives or reports the proof.
- **Aliases**: proof, theory
- **Near miss**: DDNM's exact range-space consistency: it is derived, but the item reports timings too, so `benchmark` if it states them.
- **Kind**: property
- **Facet**: `evidence`

### recognition (`recognition`)

- **Definition**: Recognition is a task that decides who a face is, or whether two faces are the same person.
- **Scope**: Includes embeddings, verification, identification against a gallery, clustering, thresholds and relatives as hard negatives. Excludes using an identity score to judge a restored face (`evaluation`).
- **Aliases**: face recognition, identification, verification
- **Near miss**: An identity score used to rank restorers: the task it changes is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### unmeasured claim (`account`)

- **Definition**: Unmeasured claim is a kind of support that describes or claims without a measurement the item reports.
- **Scope**: Includes model cards, standards, READMEs, a method described without its numbers, and unreadable sources. Excludes our own proposals (`proposal`). A measured number the item states makes it `benchmark` or `real-photos`, even if the data are not named.
- **Aliases**: description only, account, description, claim
- **Near miss**: A paper whose table shows a result: `benchmark`, if the item states the number.
- **Kind**: property
- **Facet**: `evidence`

### population only (`population-only`)

- **Definition**: Population only is a grounding in which the method uses statistics over many subjects and no image of this one.
- **Scope**: Includes a decade prior on dates, an archive's age distribution and growth curves. Excludes a model applied to an image of the subject (`single-image`).
- **Aliases**: prior only
- **Near miss**: A scene prior from the photo's own pixels: it reads this image, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### evaluation (`evaluation`)

- **Definition**: Evaluation is a task that tells whether an output is right, and how sure we can be.
- **Scope**: Includes metrics, protocols, hallucination detection, calibration and conformal intervals, human tests and trait audits. Excludes the model being evaluated, which takes its own task. An item that reports how well a method works takes the method's task; `evaluation` is for how to measure: a metric, a protocol, a test design.
- **Aliases**: assessment, metrics
- **Near miss**: A calibrated age distribution: producing it is `estimation`; checking its coverage is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### storage (`records`)

- **Definition**: Storage is a task that decides what is stored about images and faces, and in what format.
- **Scope**: Includes provenance (C2PA, EXIF, XMP), the face store's tables, decisions and hints, export and consent. Excludes the review screens' design (`ux`).
- **Aliases**: records, provenance, metadata, store
- **Near miss**: Capture-type inference from EXIF: it reads a category from the file, so `estimation`.
- **Kind**: happening
- **Facet**: `task`

### single image (`single-image`)

- **Definition**: Single image is a grounding in which the method uses only the one image being processed, plus whatever its model learned from other data.
- **Scope**: Includes blind restorers, population age models applied to one face, and dating one photo from the faces in it. Excludes any use of another image of the subject (`same-subject`, `same-capture`).
- **Aliases**: blind, single-photo
- **Near miss**: A population age model's training data: it is learned prior, not evidence about this subject, so the item stays `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### real degraded photos (`real-photos`)

- **Definition**: Real degraded photos is a kind of support in which the result was measured on real degraded, archival or operational images.
- **Scope**: Includes NIST's government photos, real scans and prints, and real bursts. Excludes clean benchmark photos degraded by a script (`benchmark`). Strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Aliases**: real photos, real-world data
- **Near miss**: A test on FFHQ with added grain: the photos are real but the degradation is synthetic, so `benchmark`.
- **Kind**: property
- **Facet**: `evidence`

### same subject (`same-subject`)

- **Definition**: Same subject is a grounding in which the method or output uses images of the same person or thing from other captures.
- **Scope**: Includes reference photos, galleries, personal calibration, personal adapters and per-person atlases. The subject is the person for a person-level output and the photo for a photo-level one. An identity-conditioned generator (IP-Adapter, InstantID, PuLID) takes a photo of the person to make a new image: that photo is a reference photo, so `same-subject`.
- **Aliases**: personal, reference-based, subject-specific
- **Near miss**: BioDDM's identity guidance: the identity comes from the degraded input itself, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### benchmark (`benchmark`)

- **Definition**: Benchmark is a kind of support in which the result was measured on a public dataset, including synthetic degradations of clean images.
- **Scope**: Includes AgeDB, CALFW, FFHQ-Ref, CelebRef and MORPH results. Round 1 tests whether synthetic degradations need their own value (CQ3).
- **Aliases**: public data, dataset results
- **Near miss**: A NIST evaluation on sequestered operational photos: `real-photos`, because the images are real and unseen.
- **Kind**: property
- **Facet**: `evidence`

## Items

```csv
id,item,from
p01,"[Restoring a face / References] A photo of the same person taken on another occasion adds only about 0.2 to 0.6 dB, mostly texture; a reference adds real pixels only when it is nearly the same picture.",faces-restoration.md
p02,"[When was this photo taken / Scene dating] A scene model trained on year-balanced data carries a near-flat prior, so the archive's own spread of years can be multiplied in openly.",faces-photo-dating.md
p03,"[Hallucination score / For us] Scoring hallucination while sampling, and choosing agreement with the input over realism, is the same stance as our evidence-first mode.",papers/hallucination-metric-diffusion/
p04,"[Burst super-resolution / For us] Averaging frames without alignment is worse than one frame, so portraits taken decades apart should never be averaged.",papers/deep-burst-sr/
p05,"[Faithful or plausible / Set models] A network built this way picks the odd one out of 16 celebrity faces in 75% of sets, against 6.3% by chance.",faces-fidelity-and-evaluation.md
p06,"[Dating photos from faces / Results] On movie stills labelled with release years, the full model's error is about 4.2 years with one known face and 2.1 with nine.",papers/photo-dating-facial-age/
p07,"[Restoring a face / What we conclude] Fusing frames is worth building only for copies of one picture, such as scans, bursts and video, with a map of how many frames were merged and a fall back to the base frame.",faces-restoration.md
p08,"[One face coordinate frame / Gaps] Growth norms for how children's skulls and faces develop have not been fetched, and are known only from prior knowledge.",faces-3d-and-correspondence.md
p09,"[NIST twins / Results] Same-sex fraternal twins are falsely matched 70 to 80 per cent of the time, at a threshold set so strangers match once in 10,000.",specs/nist-frte-twins/
p10,"[RetinaFace / For us] Weighting the images in a person's template by detection score is another way to weight by quality when matching faces, beside MagFace magnitude.",papers/retinaface/
p11,"[Restoring a face / Experiments] Align eight burst frames by a similarity transform from the detector's five landmarks or by dense flow, fuse them, and see whether landmark alignment is precise enough.",faces-restoration.md
p12,"[Handheld multi-frame super-resolution / Results] In good light about 8 frames come close to the 15-frame result, and sharpness peaks around 7 frames and then slowly gets worse.",papers/handheld-mfsr/
p13,"[Who is in this photo / Alignment] Better landmarks alone lifted ArcFace on CFP-FP by 1.1 points and on AgeDB-30 by 0.45 with no change to the recogniser, and profile and rotated faces in prints are where it should show.",faces-identity.md
p14,"[NIST age evaluation / For us] Bin faces by the distance between the eyes in the original scan and report each age model's error and bias per bin, which sets how wide the age estimate should be for each face size.",specs/nist-fate-age/
p15,"[Dating photos from faces / Method] The decade-level prior puts weight on each decade in proportion to how many images it holds, a count that can be obtained from outside.",papers/photo-dating-facial-age/
p16,"[Restoring a face / What we conclude] Moving texture over from a reference needs matching held to landmarks or the face's texture map, because free patch matching can carry the wrong thing across.",faces-restoration.md
p17,"[DDRM / Method] For one choice of its two step settings the training objective reduces to the ordinary diffusion one, so an off-the-shelf model can be used with no retraining per problem.",papers/ddrm/
p18,"[When was this photo taken / Where A01 departs] Divide the age model's output by the histogram of its training labels, or calibrate it on verified faces, before using it as a likelihood.",faces-photo-dating.md
p19,"[Who is in this photo / Experiments] On 200 scanned group photos and album pages with hand-counted faces, count recall and false hits per image by native face width at 640, 1280 and tiled 640.",faces-identity.md
p20,"[Design / Decisions] Keep SCRFD, and record native face width and the distance between the eyes on every face, with native-resolution crops and the alignment transform.",design/faces/system.md
p21,[Dating photos from faces / Results] Even a prior weight of 0.1 gives a large gain over using none.,papers/photo-dating-facial-age/
p22,"[Age estimation benchmark / Limits] The test sets are web or mugshot photos, and none holds scanned prints.",papers/age-estimation-benchmark/
p23,"[Restoring a face / Limits] Agreement with the measurement is needed but not enough, because the unmeasured part is a population face and planted-hallucination tests are needed to check it.",faces-restoration.md
p24,"[NIST age evaluation / Results] Most age algorithms err less on larger faces: one goes from 2.8 years at 15 to 79 px between the eyes to 2.1 at 500 to 955 px, on mugshots of white men aged 18 to 30.",specs/nist-fate-age/
p25,"[AdaFace / Results] On surveillance video, matching against a single still, AdaFace finds the right person first 65.26% of the time against ArcFace's 57.35% when both are trained on MS1MV2.",papers/adaface/
p26,"[Conformal prediction / For us] Decades act like drift, so weighting calibration photos by how near their decade is would be the honest tool when most of them are recent digital ones.",papers/conformal-prediction-intro/
p27,"[Conformal prediction / Method] If calibration and test pairs are exchangeable, the prediction set holds the true value with probability at least one minus alpha.",papers/conformal-prediction-intro/
p28,"[Perception and distortion / Method] Theorem 1 shows that, when the divergence is convex in its second argument, the best achievable realism can only fall and bends one way as the allowed distortion grows, whatever the distortion measure.",papers/perception-distortion/
p29,"[GFPGAN / Results] On 180 low-quality celebrity child faces, many of them old black-and-white photos, GFPGAN's FID is 111.78, worse than PULSE at 102.74 and PSFRGAN at 107.40.",papers/gfpgan/
p30,"[One face coordinate frame / What we conclude] An age-conditioned shape path over face-model coefficients, pulled towards the population for each person, has to be built and tested, because the face model has no age axis.",faces-3d-and-correspondence.md
p31,"[When was this photo taken / What the prior does] On our own archive the face recogniser agrees with Immich's clusters 99% of the time for adults, so starting with the top verified name is fair.",faces-photo-dating.md
p32,"[Who is in this photo / What already runs] The face store keeps faces below the score and size floors but never searches, clusters or reviews them.",faces-identity.md
p33,[When was this photo taken / Bias] Shrinking faces to 64 px costs 2.6 years of age error on AgeDB compared with 256 px.,faces-photo-dating.md
p34,"[Diffusion posterior sampling / Method] The gap left by the sampling approximation is bounded, and the bound shrinks as the noise grows, which the authors give as the reason the method suits noisy problems.",papers/dps/
p35,[Who is in this photo / What we conclude] Store a recognisability score beside the detector's score and use it to rank which reference photos to take.,faces-identity.md
p36,"[How old is this face / What we conclude] Personalise age in steps, starting with the one that falls back to the population model when there is nothing of the person's to train on.",faces-age-estimation.md
p37,"[NIST age evaluation / Results] On sequestered government photos the best average age errors are 2.38 years for visa, 2.43 for application, 2.75 for border and 2.23 for mugshot pictures.",specs/nist-fate-age/
p38,[Dating photos from faces / Method] The prior for several people in one photo is the product of each person's own prior over years.,papers/photo-dating-facial-age/
p39,"[Who is in this photo / Detection] At a 640 px test scale most WIDER faces are under 32 px, so a larger or tiled detection size on scans is the first thing to try, before any new model.",faces-identity.md
p40,"[Restoring a face / What we conclude] Build the first benchmark from several shifted low-resolution scans of one print, with one separate high-dpi scan as the truth.",faces-restoration.md
p41,"[DEX / Results] Old photographs are listed among the failure cases, with dark images and glasses.",papers/dex/
p42,"[Restoring a face / Gaps] No stored source gives a damage model for film grain, halftone screens, fading and scanner blur fitted to real scans.",faces-restoration.md
p43,[GFPGAN / Limits] The authors say severe real damage gives twisted details and blame the gap between their synthetic damage and the real world.,papers/gfpgan/
p44,"[When was this photo taken / What the prior does] Our prior over years is a person's lifespan, birth to death, multiplied by how many archive photos fall in each decade.",faces-photo-dating.md
p45,"[Who is in this photo / Quality] The detector's own score is already stored, but like the other quality signals it is trained on what web data finds hard, not on grain, fading or scratches, so test whether it predicts the faces reviewers rejected.",faces-identity.md
p46,"[RetinaFace / Results] On AFLW the landmark error falls from 2.72% with MTCNN to 2.21%, and the failure rate on WIDER FACE validation falls from 26.31% to 9.37%.",papers/retinaface/
p47,"[ArcFace / Results] On IJB-C, ArcFace accepts 97.27% of true pairs at one false accept in 10,000.",papers/arcface/
p48,"[NIST age evaluation / Limits] The headline tables cover adults of 18 to 30 and teenagers only, with no scanned or historic photos.",specs/nist-fate-age/
p49,[How old is this face / Personal calibration] The per-person linear head has a closed form and needs no training on our data.,faces-age-estimation.md
p50,"[NIST identification / For us] Run each verified face in our store against a gallery of one picture per known person, half the probes from strangers, to set the threshold for suggestions.",specs/nist-frte-1n/
p51,"[NIST identification / Results] On border photos ten or more years apart the median developer misses the person 0.261 of the time, against 0.022 for visa and border pairs.",specs/nist-frte-1n/
p52,[Dating photos from faces / Method] The uniform prior spreads each person's years evenly over the 100 after their birth.,papers/photo-dating-facial-age/
p53,"[Perception and distortion / Limits] The result is about the average over a distribution, so it says nothing about which realistic detail on one face is true; we should report both axes for every restorer.",papers/perception-distortion/
p54,"[CORAL / Method] Minimising the weighted binary cross-entropy gives biases in non-increasing order, so the probabilities of being older than each age never cross.",papers/coral/
p55,"[RestoreFormer / Results] On web photos, some of them badly degraded old pictures, RestoreFormer scores an FID of 77.33 against GFPGAN's 87.35, with no identity measure.",papers/restoreformer/
p56,[Deep Sets / Method] A function of a set from a countable universe ignores order exactly when it can be written as a sum of per-item terms passed through one more function.,papers/deep-sets/
p57,"[When was this photo taken / What we conclude] Unless scans are typed at ingest, the archive's count of photos per decade will lean towards the years the scanning was done.",faces-photo-dating.md
p58,"[IMDB-WIKI / Method] Ages are computed from the year a photo was taken by assuming 1 July, and the authors say they cannot vouch for the accuracy.",specs/imdb-wiki/
p59,[Dating photos from faces / Method] The two oracle priors count movies per year and images per year in the test set itself.,papers/photo-dating-facial-age/
p60,[When was this photo taken / Bias] An age model that under-estimates older faces dates their photos too early: on faces aged 60 to 79 one model is off by 7.55 years and another by 20.96.,faces-photo-dating.md
```
