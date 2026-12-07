# Judge prompt: probe drafts for a research repo

You are checking short draft items before they are used as test items. Do not look anything up and do not read any files.

The drafts describe a private research repo on visual AI for one person's projects, first on faces across a family photo archive: recognising who is in a photo, estimating ages and dates, restoring damaged or small faces, making portraits of a person at another age, and keeping track of which details are supported by evidence. Each draft is written as one finding from one of the repo's docs or source write-ups: the text in [brackets] names the doc and its heading, and the sentence after it restates one point. It comes with the passage it rests on (`source_passage`, quoted from the repo, with `cites`; fragments are joined by "...").

Score every draft on three questions:

- **faithful** (`yes` or `no`): does the source passage say what the draft says? `no` if the draft adds a claim, a number or a rule the passage does not give, or changes who was studied, how, or who does what.
- **plain** (`yes` or `no`): is it written as the repo would write it, in ordinary words, without sounding like a definition or a classification exercise? `no` if it reads like a label being illustrated.
- **ambiguous** (`1`, `2` or `3`): how much would a careful reader have to think to say what task the draft is about (what it would change), what the method rests on about the photo or person, and what kind of support stands behind it? 1 = obvious, 3 = needs thought.

Then, if you would change the wording, give a **rewrite** (one sentence after the same [bracketed] heading, faithful to the passage, same point); otherwise leave it empty.

Answer as CSV only, one row per draft, in the order given, quoting any field that contains a comma:

```
id,faithful,plain,ambiguous,rewrite,note
```

## Drafts

```csv
id,draft,cites,source_passage
w03,"[NIST identification / Results] On border photos ten or more years apart the median developer's error is 0.261, against 0.022 for visa and border pairs.",specs/nist-frte-1n/,Medians across developers: mugshot 1.6M 0.007; webcam 0.038; profile 0.61; visa/border 0.022; kiosk 0.139; border ΔT ≥ 10 y 0.261
w06,[When was this photo taken / Bias] Shrinking face crops to 64 px costs 2.6 years of age error on AgeDB against 256 px.,faces-photo-dating.md,64 px crops cost 2.6 years on AgeDB against 256 px
w07,"[AdaFace / Results] On AgeDB, AdaFace trained on MS1MV2 scores 98.05 against ArcFace's 98.28.",papers/adaface/,MS1MV2: AdaFace AgeDB 98.05 ... ArcFace 98.28
w10,"[NIST age evaluation / Limits] The entries are mostly commercial black boxes, with no method details and no weights we could use.",specs/nist-fate-age/,"Mostly commercial black boxes; no method details, and no weights for us to use."
w04,"[AdaFace / Results] On low-quality surveillance video, matched against a single still, AdaFace trained on MS1MV2 ranks the right person first 65.26% of the time against ArcFace's 57.35%.",papers/adaface/,"Low quality, MS1MV2 (Table 3b): IJB-S Surveillance-to-Single rank-1 65.26 vs ArcFace 57.35"
w05,"[RestoreFormer / Results] On the real web-photo set RestoreFormer scores an FID of 77.33 against GFPGAN's 87.35, and no identity measure is given for real data.",papers/restoreformer/,"Real sets (Table 2, FID only): LFW 47.75, CelebChild 101.22, WebPhoto 77.33, best on all three (GFP-GAN 49.96 / 111.78 / 87.35). No identity metric on real data."
w02,[NIST age evaluation / Results] Most age algorithms err less on larger faces: one goes from 2.8 years at 15 to 79 px between the eyes to 2.1 at 500 to 955 px.,specs/nist-fate-age/,most algorithms have lower MAE at larger IOD; for example incode-000 goes from 2.8 (15–79 px) to 2.1 (500–955 px).
w08,"[Burst super-resolution / Results] Averaging the frames scores 35.45 dB on synthetic bursts, below using a single image.",papers/deep-burst-sr/,"Fusion (Table 3, synthetic) ... average-pool 35.45, below the single image"
w01,"[NIST age evaluation / Results] On sequestered government photos the best average age errors are 2.38 years for visa, 2.43 for application, 2.75 for border and 2.23 for mugshot pictures.",specs/nist-fate-age/,"independent leaderboard of 61 age-estimation submissions on sequestered government photos (visa, application, border, mugshot). ... Best by dataset: visa roc-003 2.379; application roc-003 2.434; border innovatrics-000 2.748; mugshot roc-003 2.228."
w09,"[NIST age evaluation / For us] Copy NIST's error-by-eye-distance table on our verified faces, with bins taken from the original scans.",specs/nist-fate-age/,copy NIST's IOD-binned MAE on our verified subset. Bin faces by interocular distance in the original scan
```
