# Rater prompt: visual taxonomy, stage 1, round 1

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a private research repo on visual AI for one person's projects. Its first area is longitudinal faces: recognising, dating and ageing faces across a family photo archive (scans of prints and negatives, and digital photos), restoring damaged or small faces, and making portraits of a person at a given age, while keeping track of which details are supported by evidence. An item is either one source the repo has read (its title and one-line summary) or one finding, decision or experiment from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `faces-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- task: the task whose output would change if the item were acted on. A method used inside another task takes the task it is used for in the item (an identity score used to judge restorers is `evaluation`). A review loop takes the task whose output it improves. An Open or "not stored" note takes the task of the question its doc answers.
- grounding: the widest source of evidence about the subject that the item uses, widest first: `same-subject`, `same-capture`, `single-image`, `population-only`, `none`. The subject is what the output is about: the photo for a photo-level output (a date, a capture type), the person for a person-level output (identity, age, a portrait). Knowledge a model learned from other people's images is not evidence about the subject.
- evidence: the strongest support the item itself reports, strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`. Take the item as written: a finding that describes a method without its numbers is `account`, even if the paper has numbers. A finding under "What we conclude", "Experiments this suggests", "Where the agenda needs correcting" or "Open", and anything from `design/`, is `proposal`, unless it states a result read in a source; then it takes that result's support.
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

### records (`records`)

- **Definition**: Records is a task that decides what is stored about images and faces, and in what format.
- **Scope**: Includes provenance (C2PA, EXIF, XMP), the face store's tables, decisions and hints, export and consent. Excludes the review screens' design (`ux`).
- **Aliases**: provenance, metadata, store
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
- **Scope**: Includes metrics, protocols, hallucination detection, calibration and conformal intervals, human tests and trait audits. Excludes the model being evaluated, which takes its own task.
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
- **Scope**: Includes the design's decisions D1-D26, experiments F1-F20, corrections to the agenda and Open items. An item becomes another value once an experiment reports.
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

### real photos (`real-photos`)

- **Definition**: Real photos is a kind of support in which the result was measured on real degraded, archival or operational images.
- **Scope**: Includes NIST's government photos, real scans and prints, and real bursts. Excludes clean benchmark photos degraded by a script (`benchmark`). Strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Aliases**: real-world data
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

### account (`account`)

- **Definition**: Account is a kind of support that describes or claims without a measurement the item reports.
- **Scope**: Includes model cards, standards, READMEs, a method described without its numbers, and unreadable sources. Excludes our own proposals (`proposal`).
- **Aliases**: description, claim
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
- **Scope**: Includes infrastructure, licences, theorems, process rules and standards. Excludes population statistics (`population-only`).
- **Aliases**: none, not applicable
- **Near miss**: A licence that forbids training on a dataset: still `none`, because no subject evidence is used.
- **Kind**: property
- **Facet**: `grounding`

### theory (`theory`)

- **Definition**: Theory is a kind of support that is a proof or a derivation.
- **Scope**: Includes theorems (Deep Sets, the perception-distortion trade-off) and closed-form results. Excludes a description with no proof (`account`).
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
r01,"[How do we tell a faithful reconstruction from a plausible one? / Evidence levels as something we can compute] DDNM satisfies Ax̂ = y exactly at plain sampling cost (11.9 s, 5.7 GB at 256 px, 100 DDIM steps, 2080 Ti, T3) and handles composite operators such as greyscale × downscale × scratch mask, which is a damaged monochrome print (ddnm).",faces-fidelity-and-evaluation.md
r02,"[Longitudinal faces: what we build / Changes this asks of the agenda] §9: the ""UTKFace"" paper (CAAE) never mentions UTKFace; CALFW's age gaps are DEX estimates; NoW scales shapes before scoring, which hides size errors.",design/faces/system.md
r03,"[How old is this face, and how much should we trust the number? / Output form: softmax, ordinal or distribution] CORAL / CORN: rank-consistent P(age > k).",faces-age-estimation.md
r04,"[How far can other photos of the same person restore one photo? / Where the agenda needs correcting] BioDDM is not ""independent identity guidance"": the target identity comes from the degraded input.",faces-reference-restoration.md
r05,"RetinaFace: Single-stage Dense Face Localisation in the Wild: Agenda I06: a single-stage detector (ResNet-152 FPN P2-P6, context modules, deformable convolutions) that predicts for each anchor a face score, box, five landmarks and a self-supervised dense 3D mesh; it reached WIDER FACE hard test AP 91.4% with multi-scale ...",papers/retinaface/
r06,"[What can one damaged photo give back, and when do more copies add signal? / What we conclude] C1 outputs are synthesised throughout (evidence hierarchy §1), at every w or s. They are comparators that bound drift, never inputs to the evidence bundle or to Programme A (identity, age, date).",faces-restoration.md
r07,"[What can one damaged photo give back, and when do more copies add signal? / Where the agenda needs correcting] ""A burst or multiple scans of the same negative may support this"": conditional on aliasing and sub-pixel registration, capped near 1.5-2×; two frames can be worse than one; averaging without alignment is worse than one frame.",faces-restoration.md
r08,"[Longitudinal faces: what we build / Archive: ingest, identity, age, date (agenda programme A; WP0-WP2)] D5: Per-person age-band prototypes. Each person keeps prototypes per band (1-2 years under 16, 5 years to 25, then decades) beside the all-faces centre; retrieval and review score a face against the band nearest its estimated age.",design/faces/system.md
r09,"[When was this photo taken: dating from faces, metadata and scene / What we conclude] WP2 date engine = A01's structure with three changes: divide out (or recalibrate) the age model's training prior, temper the per-photo product, report coverage. These are Gate 2 conditions, not refinements.",faces-photo-dating.md
r10,"Denoising Diffusion Restoration Models (DDRM): DDRM samples the posterior of a known linear inverse problem y = Hx + z (Gaussian noise of known σ_y) with a pre-trained unconditional diffusion model by working in the SVD basis of H: components with zero singular value are generated freely, components with ...",papers/ddrm/
r11,"[When was this photo taken: dating from faces, metadata and scene / 5. Bias and failure modes] Wrong identity: one consistent wrong identity is worse than a mix (OpenPAE Table 3: 3.00 vs 2.75 on CSFD), the sibling case (openpae). Immich assigns a face to the person of its most similar neighbour, which can chain a sibling in (immich-facial-recognition).",faces-photo-dating.md
r12,"[Longitudinal faces: what we build / Evaluation, provenance and running it] D23: Every reconstruction table has the same rows and axes. Rows include the degraded input itself (the floor) and the nearest original photo. Identity is three numbers from the untouched recogniser (D4): to held-out truth, to the references (copy-paste), and the margin over the nearest same-sex relative.",design/faces/system.md
r13,"[How far can other photos of the same person restore one photo? / What we conclude] C2/C3 anchor is ReF-LDM (released, about 3 GB with 5 references, 4.5 s on a 3090); FaceMe is the embedding-only contrast for the §7.4 ""embeddings vs richer tokens"" ablation; InstantRestore joins if its code exists.",faces-reference-restoration.md
r14,"LoRA: Low-Rank Adaptation of Large Language Models: Freeze the pre-trained weight W₀ and learn the update as a product of two thin matrices, W₀ + (α/r)·BA with rank r ≪ d (B initialised to zero), applied to attention projections; on GPT-3 175B this cuts trainable parameters about 10,000× (checkpoint 350 GB → ...",papers/lora/
r15,"[How old is this face, and how much should we trust the number? / Open] Children in snapshots across infancy: no stored source measures it; FG-NET is tiny, and no stored model is trained for growth.",faces-age-estimation.md
r16,"[How old is this face, and how much should we trust the number? / Where the agenda needs correcting] §5 vs A01: A01 does not divide by the age model's training prior and multiplies faces as independent, the two things §5 warns against; it reports no calibration (photo-dating-facial-age).",faces-age-estimation.md
r17,"[Longitudinal faces: what we build / Reconstruction (agenda programme B; WP3-WP7)] D17: Apply the §6.1 weight as selection first. No released model accepts per-reference age or region weights, so w(i,r,f\ a) first chooses the best ~5 references (compared with ReF-LDM's farthest-point rule and with nearest date); inside a model it enters only as log w on reference attention (F15).",design/faces/system.md
r18,"[How old is this face, and how much should we trust the number? / Experiments this suggests] Population baseline on our archive (baseline: DEX real-age model): verified people with known birth dates and EXIF-dated digital photos; FaRL + CE head (public training), FAHR-FaceAge zero-shot, DEX; person-disjoint; MAE, bias and MAE-U (spread across K = 5 test-time augmentations) by age band ...",faces-age-estimation.md
r19,Few-Shot Personalized Age Estimation (OpenPAE): Benchmark and baselines for predicting a person's age from a target face plus N reference faces of the same person at known ages.,papers/openpae/
r20,"[Who is this face, and how sure can we be across a lifetime? / What we conclude] Siblings are the main false-merge risk: a hard-negative suite of same-sex siblings at matched ages is required before any auto-labelling (P7, §11); cannot-links come from co-occurrence and from people, and they are hard constraints in clustering.",faces-identity.md
r21,"[How old is this face, and how much should we trust the number? / Open] The global-context ViT age paper (2026) is identified only (gc-vit-age).",faces-age-estimation.md
r22,"[What can one damaged photo give back, and when do more copies add signal? / 1. Blind face restorers (C1)] Fidelity knobs are thin: CodeFormer's w was trained only at 1, with two published points (0.58, 0.60); DiffBIR's s pulls flat regions toward the cleaned image, not toward the original measurement; GFPGAN's balance is fixed at training.",faces-restoration.md
r23,"FaceMe: Robust Blind Face Restoration with Personal Identification: Agenda R09: an SDXL ControlNet restorer whose prompt token ""face"" is replaced by identity features (ArcFace + CLIP image encoder, fused by MLPs) from any number of references; trained on FFHQ with 615,480 synthetic Arc2Face references in 9 pose/expression ...",papers/faceme/
r24,"[How can many photos of one person share one face coordinate frame? / What we conclude] Licences: all fits are for private use on omarchy; no fitted mesh or atlas leaves it (DECA/MICA terms, plus §11 biometric control).",faces-3d-and-correspondence.md
r25,"[How do we tell a faithful reconstruction from a plausible one? / Hallucination evaluation] Limits for us: no faces (brain MRI, ImageNet, MVTec); extrinsic errors push away from truth, not towards a wrong source such as a sibling; homogeneous regions (skin) defeat it (Fig. 8).",faces-fidelity-and-evaluation.md
r26,"[How can many photos of one person share one face coordinate frame? / Experiments this suggests] E3D-3 Degradation drift: 30 sharp modern photos of 3 adults degraded to 80, 40, 24, 16 px inter-ocular, grain, JPEG q30, greyscale; measure vertex displacement against the clean fit, texel coverage and identity drift for RealDenseFace and Pixel3DMM.",faces-3d-and-correspondence.md
r27,"[How do we tell a faithful reconstruction from a plausible one? / What we conclude] Contamination is a test, not an assumption (P7): inject 1/5/20% intruders including siblings; report truth identity and trait audit change; train a small set model as the detector against the τ = 0.5 centre-rejection baseline.",faces-fidelity-and-evaluation.md
r28,"IConFace: Fine-Grained Identity Conditioning for Reference-Aware Face Restoration: FLUX.2-klein-base-4B restorer (rank-16 LoRA, 139.8 M trainable) that concatenates the degraded image and 0 to 3 references as dense VAE token sequences, adds an AdaFace identity vector weighted by each reference's embedding norm (a quality proxy), and a ...",papers/iconface/
r29,"[Longitudinal faces: experiments / Reconstruction (WP3-WP7), oracle labels first] F19: Can hallucinations in faces be detected, and does the trait audit work? (EF-4, EF-6) HalluGen adapted: plants in iris, brow, mole, ear lobe, lip line, teeth, plus a sibling-pulled type, on public FFHQ-Ref faces only; SHAFE-DINOv3 vs LPIPS vs DISTS vs AdaFace",design/faces/experiments.md
r30,"[How far can other photos of the same person restore one photo? / Where the agenda needs correcting] R05: AlbumVSR's own ablation shows the UV texture atlas adds +0.001 ID-GT; it is a design precedent, not evidence that the atlas helps.",faces-reference-restoration.md
r31,"[What can one damaged photo give back, and when do more copies add signal? / 1. Blind face restorers (C1)] Age shifts too: on TimeWeaver's cross-age AgeDB test, DEX age error is 11.39 for CodeFormer and 12.25 for DiffBIR against 8.25 for TimeWeaver; DEX is also the metric, so this mixes estimator error (timeweaver, T1).",faces-restoration.md
r32,"[Who is this face, and how sure can we be across a lifetime? / Where the agenda needs correcting] I07 ""synthetic identities and generated age transitions"": the paper uses unconditional StyleGAN2-ADA samples with no age conditioning; it does not say how they were labelled; one dataset, ages about 4-14, controlled capture; its Table 1 (8-year collection) contradicts the text (about 3 years) (child-fr-synthetic).",faces-identity.md
r33,"C2PA Technical Specification (Coalition for Content Provenance and Authenticity): C2PA records provenance as a signed manifest of assertions bound to the file by hashes: an actions assertion lists what was done (c2pa.created, c2pa.opened, c2pa.placed, c2pa.edited, ...) with a digitalSourceType per action (IPTC terms such as ...",specs/c2pa/
r34,"[Can we generate a new portrait of a person, and show them at another age? / Where the agenda needs correcting] G09 FRAN: arXiv:2211.09037 is another paper; FRAN is ACM TOG 41(6) Art. 237 (SIGGRAPH Asia 2022), with no released code.",faces-generation-and-ageing.md
r35,"[Can we generate a new portrait of a person, and show them at another age? / Open] Leads to fetch: the counterfactual personalised-ageing paper (ESWA 2026) and RigFace (Pattern Recognition 2026), both Cloudflare-blocked (to-fetch); FADING (arXiv:2309.11321); LIFE/LATS for young ages; PhotoMaker V2 notes (README_pmv2.md); WithAnyone code and a quantised inference path; Face Time Traveller and Aging Multiverse code.",faces-generation-and-ageing.md
r36,"[Longitudinal faces: experiments / Gates (agenda §7.5), restated with these experiments] Gate 2 (personal age advances): F9 beats Global on held-out events with F10 coverage in band.",design/faces/experiments.md
r37,"DINOv2: Learning Robust Visual Features without Supervision: Self-supervised ViTs (up to ViT-g/14, 1.1B parameters, distilled into S/B/L) trained with combined DINO image-level and iBOT patch-level objectives on a curated 142M-image set (LVD-142M) give frozen features that rival weakly supervised CLIP models on ...",papers/dinov2/
r38,"[Who is this face, and how sure can we be across a lifetime? / Experiments this suggests] Quality signal (baseline: SCRFD score): does MagFace magnitude or AdaFace norm predict faces reviewers rejected or reassigned better than the detector score?",faces-identity.md
r39,"[Can we generate a new portrait of a person, and show them at another age? / The copy-paste problem and the metric for it] WithAnyone scores a candidate against the reference r and against a different real photo of the person (GT): M_CP = (θ_gt − θ_gr) / θ_tr on embedding angles, from −1 to 1 (withanyone Eq. 2). It needs only stored embeddings.",faces-generation-and-ageing.md
r40,"[How far can other photos of the same person restore one photo? / Age gap between references and target] Skin carries age, organs carry identity. Masking CLIP tokens towards eyes, nose, mouth, brows and ears costs 0.010 IDS and gains 2.2 years of age accuracy (TimeWeaver T5). This is the only measured support for a feature-specific kernel K(r,f,·) in our sources.",faces-reference-restoration.md
r41,"[How far can other photos of the same person restore one photo? / What we conclude] C4 is a selection problem first. Since about five references saturate and no released model takes age weights, apply w(i,r,f/a) as retrieval: choose the five references by P(identity) × Q × K(age) × diversity, then compare with ReF-LDM's farthest-point rule and with nearest-date.",faces-reference-restoration.md
r42,"FP-Age: Leveraging Face Parsing Attention for Facial Age Estimation in the Wild (and the IMDB-Clean dataset): Two contributions. IMDB-Clean (287,683 images, 7,046 people, ages 0–97, subject-disjoint splits) re-labels IMDB-WIKI's IMDB part with a modern detector, recognition embeddings and constrained clustering.",papers/imdb-clean-fpage/
r43,"[How far can other photos of the same person restore one photo? / Wrong references] A wrong-identity album costs −0.088 ID-GT but only −0.03 dB PSNR (albumvsr): identity is imported at no pixel cost, so pixel metrics cannot detect contamination.",faces-reference-restoration.md
r44,"[Longitudinal faces: what we build / Evaluation, provenance and running it] D25: Run it as strata-models roles.",design/faces/system.md
r45,"[What can one damaged photo give back, and when do more copies add signal? / What we conclude] C0 is a real contender: Lanczos and classical denoise, plus DiffBIR's stage-1 SwinIR output, are the evidence-first mode (§6.6); perception-distortion says this mode is admissible, not inferior.",faces-restoration.md
r46,"[How do we tell a faithful reconstruction from a plausible one? / Open] Spectral ""resolvable detail"" measures for §7.3 (cross-spectrum coherence): no stored source defines one for faces.",faces-fidelity-and-evaluation.md
r47,"PuLID: Pure and Lightning ID Customization via Contrastive Alignment: PuLID trains an ID adapter for SDXL with an extra 4-step SDXL-Lightning branch that generates from pure noise during training, so it can (a) apply an ArcFace ID loss on a clean image and (b) align UNet features with and without the ID so the ID changes only the face; on DivID-120 Face Sim.",papers/pulid/
r48,"[How can many photos of one person share one face coordinate frame? / Experiments this suggests] E3D-2 Child growth check: 4 family members with verified photos at about 1, 3, 6, 10, 14, 18 and adult; plot MICA and RealDenseFace inter-ocular distance, face height, nose length in mm against age. Flat curves mean no child support (mica).",faces-3d-and-correspondence.md
r49,"[How can many photos of one person share one face coordinate frame? / What we conclude] Every geometry result reports the FLAME mean face and a sibling margin (P2, P7): shared benchmarks say nothing about family scans.",faces-3d-and-correspondence.md
r50,"[Can we generate a new portrait of a person, and show them at another age? / Age inside generators] InstantID's authors say the embedding couples gender and age, which makes editing hard (instantid §5): adult references push an ""age 8"" prompt towards an adult face.",faces-generation-and-ageing.md
```
