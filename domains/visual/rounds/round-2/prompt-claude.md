# Rater prompt: visual taxonomy, stage 1, round 2

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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

- **task**: Which task is it about? Values: `detection`, `restoration`, `geometry`, `estimation`, `evaluation`, `generation`, `recognition`, `records`
- **grounding**: What subject-specific evidence does the method or output rest on? Values: `none`, `single-image`, `same-capture`, `population-only`, `same-subject`
- **evidence**: What kind of support stands behind it? Values: `proposal`, `theory`, `benchmark`, `account`, `real-photos`

## Definitions of the values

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

### evaluation (`evaluation`)

- **Definition**: Evaluation is a task that tells whether an output is right, and how sure we can be.
- **Scope**: Includes metrics, protocols, hallucination detection, calibration and conformal intervals, human tests and trait audits. Excludes the model being evaluated, which takes its own task. An item that reports how well a method works takes the method's task; `evaluation` is for how to measure: a metric, a protocol, a test design.
- **Aliases**: assessment, metrics
- **Near miss**: A calibrated age distribution: producing it is `estimation`; checking its coverage is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### recognition (`recognition`)

- **Definition**: Recognition is a task that decides who a face is, or whether two faces are the same person.
- **Scope**: Includes embeddings, verification, identification against a gallery, clustering, thresholds and relatives as hard negatives. Excludes using an identity score to judge a restored face (`evaluation`).
- **Aliases**: face recognition, identification, verification
- **Near miss**: An identity score used to rank restorers: the task it changes is `evaluation`.
- **Kind**: happening
- **Facet**: `task`

### our proposal (`proposal`)

- **Definition**: Our proposal is a kind of support that is our own decision, experiment or open question, not yet tested.
- **Scope**: Includes the design's decisions D1-D26, experiments F1-F20, corrections to the agenda and Open items. An item becomes another value once an experiment reports. A correction to the agenda or a citation is `proposal` unless it quotes a measured result, as in `recommending`. A conclusion that cites a theorem stays `proposal`.
- **Aliases**: proposal, our design
- **Near miss**: A correction to the agenda that quotes a source's number: it rests on the source, so it takes that source's value.
- **Kind**: property
- **Facet**: `evidence`

### same subject (`same-subject`)

- **Definition**: Same subject is a grounding in which the method or output uses images of the same person or thing from other captures.
- **Scope**: Includes reference photos, galleries, personal calibration, personal adapters and per-person atlases. The subject is the person for a person-level output and the photo for a photo-level one.
- **Aliases**: personal, reference-based, subject-specific
- **Near miss**: BioDDM's identity guidance: the identity comes from the degraded input itself, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### estimation (`estimation`)

- **Definition**: Estimation is a task that reads a quantity or a category from an image, such as an age, a date or a capture type.
- **Scope**: Includes age estimation, photo dating, capture-type inference, pose and expression readouts, and review loops that improve them. Excludes 3D shape (`geometry`) and identity (`recognition`).
- **Aliases**: age estimation, dating, inference
- **Near miss**: Re-ageing a face to a target age: it makes a new image, so `generation`.
- **Kind**: happening
- **Facet**: `task`

### benchmark (`benchmark`)

- **Definition**: Benchmark is a kind of support in which the result was measured on a public dataset, including synthetic degradations of clean images.
- **Scope**: Includes AgeDB, CALFW, FFHQ-Ref, CelebRef and MORPH results. Round 1 tests whether synthetic degradations need their own value (CQ3).
- **Aliases**: public data, dataset results
- **Near miss**: A NIST evaluation on sequestered operational photos: `real-photos`, because the images are real and unseen.
- **Kind**: property
- **Facet**: `evidence`

### real degraded photos (`real-photos`)

- **Definition**: Real degraded photos is a kind of support in which the result was measured on real degraded, archival or operational images.
- **Scope**: Includes NIST's government photos, real scans and prints, and real bursts. Excludes clean benchmark photos degraded by a script (`benchmark`). Strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Aliases**: real photos, real-world data
- **Near miss**: A test on FFHQ with added grain: the photos are real but the degradation is synthetic, so `benchmark`.
- **Kind**: property
- **Facet**: `evidence`

### geometry (`geometry`)

- **Definition**: Geometry is a task that recovers shape or correspondence: where each point of a face or scene is in 3D or in another image.
- **Scope**: Includes 3D face models and fitting, UV atlases, dense features for correspondence, NeRF and Gaussian scene reconstruction, and camera registration. Excludes 2D detection and alignment (`detection`).
- **Aliases**: shape recovery, correspondence
- **Near miss**: A UV atlas used only as a reference for restoration: building the atlas is `geometry`, using it is `restoration`.
- **Kind**: happening
- **Facet**: `task`

### description only (`account`)

- **Definition**: Description only is a kind of support that describes or claims without a measurement the item reports.
- **Scope**: Includes model cards, standards, READMEs, a method described without its numbers, and unreadable sources. Excludes our own proposals (`proposal`). A measured number the item states makes it `benchmark` or `real-photos`, even if the data are not named.
- **Aliases**: account, description, claim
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

### population only (`population-only`)

- **Definition**: Population only is a grounding in which the method uses statistics over many subjects and no image of this one.
- **Scope**: Includes a decade prior on dates, an archive's age distribution and growth curves. Excludes a model applied to an image of the subject (`single-image`).
- **Aliases**: prior only
- **Near miss**: A scene prior from the photo's own pixels: it reads this image, so `single-image`.
- **Kind**: property
- **Facet**: `grounding`

### no subject evidence (`none`)

- **Definition**: No subject evidence is a grounding for items that use no image or statistic about a subject.
- **Scope**: Includes infrastructure, licences, theorems, process rules and standards. Excludes population statistics (`population-only`). Use it only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- **Aliases**: none, not applicable
- **Near miss**: A licence that forbids training on a dataset: still `none`, because no subject evidence is used.
- **Kind**: property
- **Facet**: `grounding`

### theory (`theory`)

- **Definition**: Theory is a kind of support that is a proof or a derivation.
- **Scope**: Includes theorems (Deep Sets, the perception-distortion trade-off) and closed-form results. Excludes a description with no proof (`account`). Only when the item itself gives or reports the proof.
- **Aliases**: proof
- **Near miss**: DDNM's exact range-space consistency: it is derived, but the item reports timings too, so `benchmark` if it states them.
- **Kind**: property
- **Facet**: `evidence`

### detection (`detection`)

- **Definition**: Detection is a task that finds where faces or objects are in an image and aligns them for later steps.
- **Scope**: Includes detectors, landmarks, alignment to a template, detector scale and minimum face size. Excludes deciding who a detected face is (`recognition`) and dense correspondence between photos (`geometry`).
- **Aliases**: face detection, alignment
- **Near miss**: Landmark-based 3D fitting: it uses landmarks but produces shape, so `geometry`.
- **Kind**: happening
- **Facet**: `task`

### same capture (`same-capture`)

- **Definition**: Same capture is a grounding in which the method uses several images of one capture, with no other capture of the subject.
- **Scope**: Includes bursts, repeated scans of one print or negative, and frames of one video shot. Excludes photos of the same person from other events (`same-subject`).
- **Aliases**: multi-frame, burst
- **Near miss**: Two prints made from the same negative: both copy one capture, so `same-capture`, even though they are different objects.
- **Kind**: property
- **Facet**: `grounding`

### generation (`generation`)

- **Definition**: Generation is a task that makes an image that no capture shows.
- **Scope**: Includes identity-conditioned portraits, re-ageing, de-ageing, composites and novel views. Excludes recovering a captured image, even with a strong generative prior (`restoration`).
- **Aliases**: synthesis, editing
- **Near miss**: CodeFormer at w = 0: almost every detail is synthesised, but it restores one capture, so `restoration`.
- **Kind**: happening
- **Facet**: `task`

## Items

```csv
id,item,from
h01,"PuLID: tuning-free ID customisation with contrastive alignment (SDXL and FLUX): Agenda G05: an ID adapter trained with a contrastive alignment and ID loss so that inserting a face changes as little else as possible (""pure""), released for SDXL (v1.1) and FLUX (v0.9.1, ""about 5 percentage points"" better ID similarity than v0.9.0); the ...",repos/pulid/
h02,"[What can one damaged photo give back, and when do more copies add signal? / What we conclude] Store range and null-space layers with every R0/R1 output (DDNM/DDRM on a 3060 is affordable), together with the assumed A and its sensitivity; render the null-space part as the ""synthesised"" overlay.",faces-restoration.md
h03,"[What can one damaged photo give back, and when do more copies add signal? / Experiments this suggests] Burst faces: 10 phone bursts or videos with a still face; 8 frames aligned by SCRFD-landmark similarity vs dense flow; fuse by median vs robust kernel regression; truth = a simultaneous higher-resolution still where available. Tests whether landmark alignment is precise enough.",faces-restoration.md
h04,"[When was this photo taken: dating from faces, metadata and scene / 4. Scene dating as a separate prior] A scene model and a face model look at the same pixels (clothes, hair, print colour, grain), so their errors are correlated; tempering applies here too (inference from §5).",faces-photo-dating.md
h05,"[How can many photos of one person share one face coordinate frame? / Open] SwinFaceNet and ""Quantification and Visualization of 3D Facial Aging"" full texts (publisher bot checks); developmental craniofacial growth norms (Farkas, prior knowledge, unchecked).",faces-3d-and-correspondence.md
h06,"DEX: Deep EXpectation of apparent age from a single image: Age regression posed as 101-way classification (ages 0–100) with the softmax expected value as the estimate: a VGG-16 pretrained on ImageNet, then on 260k age-balanced IMDB-WIKI faces, then on ChaLearn LAP.",papers/dex/
h07,"[Can we generate a new portrait of a person, and show them at another age? / Experiments this suggests] G-E1 Generator bake-off (P3, C8): 10 verified adults, one held-out photo each; 4 references chosen (a) at random, (b) within ±3 years of the held-out photo; neutral frontal prompt, 4 seeds.",faces-generation-and-ageing.md
h08,"[How far can other photos of the same person restore one photo? / Age gap between references and target] Identity barely falls with gap; age does. References binned ≤10 to >40 years: IDS 0.683 to 0.670, AGE 5.66 to 6.70; a mixed-age set is no better than one band (TimeWeaver T4, 30 identities). MeInTime's version is flat (T2).",faces-reference-restoration.md
h09,"[Longitudinal faces: what we build / Open] Sources still to fetch: 23 rows in to-fetch.md, chiefly the C2PA 2.5 spec, the A01/A02 code and data, EXIF/Immich date semantics, and the Elsevier/Springer papers behind bot checks.",design/faces/system.md
h10,"A Hallucination Metric and Correction Scheme for Diffusion-Based Image Restoration: Agenda E05: a per-timestep hallucination score built from a deep perceptual similarity and ArcFace identity, used inside DPS (and INDigo) to adapt the guidance scale and sampling when hallucination is predicted; the abstract reports a ""significant reduction"" ...",papers/hallucination-metric-diffusion/
h11,"[Can we generate a new portrait of a person, and show them at another age? / Age inside generators] Mixing references mixes identities (PhotoMaker Fig. 10): a sibling's photo in the set is blended in, not rejected.",faces-generation-and-ageing.md
h12,"[What can one damaged photo give back, and when do more copies add signal? / 1. Blind face restorers (C1)] The ablations say it directly: GFPGAN without spatial modulation collapses to angle 74.76 ""even with identity-preserving loss""; RestoreFormer's prior-only path has the best realism and the worst identity (gfpgan T4, restoreformer T4).",faces-restoration.md
h13,"[How do we tell a faithful reconstruction from a plausible one? / Experiments this suggests] EF-3 Variance predicts error? DPS and DDRM, 8-16 samples per face; correlation of per-pixel sample spread with per-pixel error; then conformal risk control on a person-grouped split (dps).",faces-fidelity-and-evaluation.md
h14,"[What can one damaged photo give back, and when do more copies add signal? / 1. Blind face restorers (C1)] Circular scoring: GFPGAN and RestoreFormer train with an ArcFace loss and report ArcFace identity; our buffalo_l is ArcFace. Their identity numbers flatter them on our own recogniser (gfpgan Limits).",faces-restoration.md
h15,"AdaFace: Quality Adaptive Margin for Face Recognition: Agenda I03: a margin that slides between ArcFace-like and CosFace-like behaviour according to the batch-normalised feature norm (a quality proxy), so hard samples are emphasised only when the image is good enough; on low-quality surveillance sets (IJB-S, ...",papers/adaface/
h16,"[How can many photos of one person share one face coordinate frame? / Where the agenda needs correcting] §9 ""NoW / Pixel3DMM benchmarks: geometry accuracy"": NoW forgives scale and is adult iPhone photos; the mean face equals RingNet on it (now-ringnet, mica).",faces-3d-and-correspondence.md
h17,"[Longitudinal faces: experiments / Archive (WP0-WP2)] F7: Which population age model? (faces-age-estimation.md exp. 1, 5) FaRL + CE head; FAHR-FaceAge zero-shot; DEX; at 32/64/128/256 px",design/faces/experiments.md
h18,"[How old is this face, and how much should we trust the number? / Three ages, kept apart] Biological: both agenda sources labelled ""biological"" are trained on chronological labels. FAHR-FaceAge is a lifespan chronological regressor whose residual is used as a survival biomarker (fahr-face); FaceAge+ regresses UTKFace and IMDB-WIKI real-age labels (faceage-plus).",faces-age-estimation.md
h19,"[Longitudinal faces: experiments / Archive (WP0-WP2)] F4: How fast does identity decay with age gap, and how close are siblings? (identity exp. 2; faces-fidelity-and-evaluation.md EF-7) buffalo_l vs AdaFace; gaps 0-2, 2-5, 5-10, 10-20, >20 years; children by age at first photo; same-sex sibling and cousin impostors at matched ages",design/faces/experiments.md
h20,"Towards Metrical Reconstruction of Human Faces (MICA): Agenda D06: a Glint360K-pretrained ArcFace ResNet-100 (last 3 blocks fine-tuned) plus a small mapping network predicts a neutral, metrically scaled FLAME identity shape from one image, trained on 2,315 scanned subjects unified to FLAME; NoW median / mean 0.90 ...",papers/mica/
h21,"[How do we tell a faithful reconstruction from a plausible one? / The agenda's protocols, checked against sources] Human study: LPIPS's human ceiling is 73.9% agreement on 2AFC (lpips); expert hallucination labels κ 0.30 (hallugen); in CAAE's survey only 48.38% of votes called a generated face the same person as a real photo 20+ years away, 22.04% unsure (utkface-caae).",faces-fidelity-and-evaluation.md
h22,"[How far can other photos of the same person restore one photo? / Experiments this suggests] E1 Reference selection (C2 vs C3 vs C4, P1): 50 archive targets with a sharp original; degrade with our scan model; ReF-LDM with 1, 3, 5, 8 references chosen by (a) farthest-point, (b) nearest date, (c) age × quality × diversity.",faces-reference-restoration.md
h23,[How do we tell a faithful reconstruction from a plausible one? / Why plausible and faithful diverge] Blind priors cap identity: CodeFormer with perfect code prediction is only ArcFace 0.89 to the truth (T1); its only fidelity-weight evidence is IDS 0.58 at w = 0 and 0.60 at w = 1 (codeformer). GFPGAN's PSNR (25.08) is below the input's (25.35) (gfpgan).,faces-fidelity-and-evaluation.md
h24,"Linkage Based Face Clustering via Graph Convolution Network (L-GCN): Face clustering as link prediction: around each face, build a small k-NN subgraph (Instance Pivot Subgraph), let a GCN classify which neighbours share the pivot's identity, then merge links with an iteratively rising threshold; on IJB-B-1845 with ArcFace ...",papers/face-clustering-gcn-linkage/
h25,"[Who is this face, and how sure can we be across a lifetime? / Where the agenda needs correcting] ""Graph clustering with learned edge probabilities"" had no §13 citation; L-GCN and the affinity-graph paper are now stored.",faces-identity.md
h26,"[When was this photo taken: dating from faces, metadata and scene / Where the agenda needs correcting] A09 (DEW) is cited as a ""historical"" benchmark; its photos are 1930-1999 Flickr images, and the chapter itself was not readable. A11 is a demography research note whose dating step reports ""4 years"" with no protocol; it is a recipe, not a benchmark.",faces-photo-dating.md
h27,"[How can many photos of one person share one face coordinate frame? / Single-photo fitters compared] Many photos, one shape: RealDenseFace's offline mode shares one identity over frames (sequence CD 1.69 vs Pixel3DMM 1.76 vs MICA averaged 1.85, T3), shown on continuous video, not unordered stills (realdenseface). It is the candidate mechanism for ""one shape per person per age band"".",faces-3d-and-correspondence.md
h28,"[Who is this face, and how sure can we be across a lifetime? / Where the agenda needs correcting] CALFW age gaps are DEX estimates, not recorded ages (calfw); AgeDB's image count differs between table and text (16,516 vs 16,488) (agedb).",faces-identity.md
h29,"Zero-Shot Image Restoration Using Denoising Diffusion Null-Space Model (DDNM): For a known linear degradation y = Ax, any image splits exactly into a range-space part A†Ax (fixed by the measurement) and a null-space part (I − A†A)x (invisible to it); DDNM replaces the range part of each step's clean estimate x₀/t with A†y and lets an ...",papers/ddnm/
h30,"[Longitudinal faces: experiments / Reconstruction (WP3-WP7), oracle labels first] F14: Which references, how many, and what age gap? (reference E1, E2) ReF-LDM with 1, 3, 5, 8 references by farthest-point, nearest date, D17's weight; one gap band at a time (0-2 to >20 years, children separately)",design/faces/experiments.md
h31,"[When was this photo taken: dating from faces, metadata and scene / 5. Bias and failure modes] Old photographs are a named DEX failure case (dex, Fig. 4).",faces-photo-dating.md
h32,"[How far can other photos of the same person restore one photo? / Open] Leads to fetch: ID-PreFeR paper PDF (method, conflicting FaceMe numbers); TimeWeaver appendices B, D, E, H; IDFSR appendix; RGFormer, GenR (Cloudflare-blocked, see to-fetch); RestorerID (arXiv:2411.14125); AuthFace (arXiv:2410.09864); DMDNet (no folder yet); MeInTime code when released.",faces-reference-restoration.md
h33,"[Longitudinal faces: experiments / Archive (WP0-WP2)] F8: Does our scanner undersample? (faces-restoration.md exp. 2, 3) one print scanned 8 times shifted at 600 dpi and once at 2400 dpi; tile registration and robust merge on a 2x grid vs one scan + Lanczos, + Real-ESRGAN; phone bursts with a still face",design/faces/experiments.md
h34,"InstantID: Zero-shot Identity-Preserving Generation in Seconds: InstantID adds two frozen-backbone modules to SDXL, an IP-Adapter-style cross-attention fed with an insightface (antelopev2) ArcFace embedding and an ""IdentityNet"" ControlNet conditioned on that embedding plus 5 facial keypoints, so one photo gives high ...",papers/instantid/
h35,"[When was this photo taken: dating from faces, metadata and scene / What we conclude] Typed timestamps at ingest (born-digital, scan, rephotograph) are a WP0 deliverable; without them every scan contributes a confidently wrong date and an archive decade prior skewed to the scan years.",faces-photo-dating.md
h36,[How do we tell a faithful reconstruction from a plausible one? / Where the agenda needs correcting] §10.1 C2PA: the link now redirects to spec 2.5 while c2pa-rs implements part of 2.4; C2PA has no per-region evidence class (c2pa).,faces-fidelity-and-evaluation.md
h37,"[Can we generate a new portrait of a person, and show them at another age? / Where the agenda needs correcting] G10 Aging Multiverse: trajectories are lifestyle prompts, not uncertainty; it calls GPT-4o, which our local-first and consent rules exclude.",faces-generation-and-ageing.md
h38,"IP-Adapter: Text Compatible Image Prompt Adapter for Text-to-Image Diffusion Models: IP-Adapter adds a second, image-only cross-attention (about 22M trainable parameters) beside each text cross-attention of a frozen SD 1.5, fed with a CLIP image embedding, so an image works as a prompt alongside text and ControlNets; on COCO it matches fully fine-tuned image-variation models (CLIP-I 0.828).",papers/ip-adapter/
h39,"[How can many photos of one person share one face coordinate frame? / Experiments this suggests] E3D-1 Family ring test (path 2, no scans needed): 10 verified adults with 10+ photos from one decade, plus same-sex siblings; fit mean face, DECA, MICA, Pixel3DMM, RealDenseFace; ratio of within-person to between-sibling shape distance after rigid alignment without scale.",faces-3d-and-correspondence.md
h40,"[Who is this face, and how sure can we be across a lifetime? / Where the agenda needs correcting] I01 is cited as CVPR 2019; the stored file is the 2022 journal version (v4) with sub-centre ArcFace and inversion; numbers differ (arcface).",faces-identity.md
h41,"[What can one damaged photo give back, and when do more copies add signal? / Open] A degradation model for film grain, halftone screens, fading and scanner MTF fitted to real scans: no stored source; DPS/DDNM need one.",faces-restoration.md
h42,"[Who is this face, and how sure can we be across a lifetime? / Cross-age and childhood identity] Consequence: one centroid per person cannot hold a child and the adult they became. ArcFace's sub-centres (arcface §3) and the child drift both point to several prototypes per person, by age band, linked by verified chains.",faces-identity.md
h43,"DiffBIR: blind image and face restoration with a Stable Diffusion prior: Agenda B05: a two-stage pipeline (stage 1 removes degradation with an off-the-shelf restorer; stage 2 ""IRControlNet"" on Stable Diffusion 2.1 regenerates detail) that handles super-resolution, aligned and unaligned face restoration and denoising with one ...",repos/diffbir/
h44,"[What can one damaged photo give back, and when do more copies add signal? / 1. Blind face restorers (C1)] Local traits are unmeasured: no paper in this batch scores moles, scars, tooth gaps, freckles or asymmetry.",faces-restoration.md
h45,"[How do we tell a faithful reconstruction from a plausible one? / Provenance export: C2PA] From the c2pa-rs implementation (spec 2.5 text unread, implementation targets a subset of 2.4): an actions assertion (c2pa.created, c2pa.placed, c2pa.edited, ...) with digitalSourceType per action and changes regions of interest; ingredients with relationship parentOf, componentOf or inputTo; ...",faces-fidelity-and-evaluation.md
h46,"[What can one damaged photo give back, and when do more copies add signal? / Open] No face-specific diffusion prior at 512 px or above for DDNM/DDRM is in the stored sources; latent-diffusion versions need A composed with the VAE decoder.",faces-restoration.md
h47,"The Unreasonable Effectiveness of Deep Features as a Perceptual Metric (LPIPS): Distances between unit-normalised, channel-weighted activations of ImageNet-trained (or even self-supervised) CNNs agree with human patch-similarity judgments far better than L2, SSIM or FSIM; LPIPS calibrates those weights on 484k human two-alternative ...",papers/lpips/
h48,"[Longitudinal faces: what we build / First steps (proposed order)] WP1 and WP3 in parallel: F1-F6 (detection scale, age-gap curve, sibling suite, clustering, thresholds) on the face store; F13-F14 (blind drift curves, reference selection with ReF-LDM) on a miniature oracle-labelled set.",design/faces/system.md
h49,"[What can one damaged photo give back, and when do more copies add signal? / Experiments this suggests] Drift curves (C1, P1 floor): 50 verified family faces with a sharp original, degraded with Real-ESRGAN's chain plus grain (×4, ×8, ×16); restore with GFPGAN v1.4, CodeFormer w ∈ {0, 0.25, 0.5, 0.75, 1}, RestoreFormer, DiffBIR s ∈ {0, 0.5, 1} × 4 seeds.",faces-restoration.md
h50,"[Longitudinal faces: what we build / Archive: ingest, identity, age, date (agenda programme A; WP0-WP2)] D2: Typed captures at ingest. Every asset gets a capture type (born-digital, scan of print, scan of negative, rephotographed print, derivative, generated) and separate capture, print, scan and ingest timestamps, each with a source and precision (second / day / month / year / circa, as Flico does).",design/faces/system.md
```
