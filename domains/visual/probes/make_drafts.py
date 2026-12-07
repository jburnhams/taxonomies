#!/usr/bin/env python3
"""Write drafts.csv (M9 step 2) and check every source passage is verbatim in visual-research.

Usage, from this folder: python3 make_drafts.py ../../../../visual-research
Each draft is: kind (target or near), the thin value it targets or sits next to, the doc it
cites, the heading it is written under, the sentence, and the passage fragments it rests on
(joined with " ... "; each fragment must occur in the cited file once links and markup are cut).
"""
import csv, re, sys
from pathlib import Path

RS, PD, ID = "faces-restoration.md", "faces-photo-dating.md", "faces-identity.md"
FE, AG = "faces-fidelity-and-evaluation.md", "faces-age-estimation.md"
DATE = "When was this photo taken"
WHO = "Who is in this photo"
REST = "Restoring a face"
EVAL = "Faithful or plausible"
AGE = "How old is this face"


def P(name):
    return f"papers/{name}/README.md"


def S(name):
    return f"specs/{name}/README.md"


D = [
# detection (task)
("target","detection",ID,f"{WHO} / Detection","At a 640 px test scale most WIDER faces are under 32 px, so a larger or tiled detection size on scans is the first thing to try, before any new model.",["at 640 px 78.93% of WIDER faces are under 32 px","Tiling or a larger detection size on scans is the first thing to test, before any new detector."]),
("target","detection",ID,f"{WHO} / Alignment","Better landmarks alone lifted ArcFace on CFP-FP by 1.1 points and on AgeDB-30 by 0.45 with no change to the recogniser, and profile and rotated faces in prints are where it should show.",["RetinaFace's landmark gain (+1.1 on CFP-FP, +0.45 on AgeDB-30) came with no change to the recogniser","Profile and rotated faces in prints are where it should show."]),
("target","detection",P("retinaface"),"RetinaFace / Results","On AFLW the landmark error falls from 2.72% with MTCNN to 2.21%, and the failure rate on WIDER FACE validation falls from 26.31% to 9.37%.",["AFLW NME 2.72% (MTCNN) → 2.21%; WIDER FACE val failure rate at NME 10%: 26.31% → 9.37%."]),
("target","detection",ID,f"{WHO} / Experiments","On 200 scanned group photos and album pages with hand-counted faces, count recall and false hits per image by native face width at 640, 1280 and tiled 640.",["on 200 scanned group photos and album pages with hand-counted faces, recall and false detections per image for SCRFD-10GF at 640, 1280 and tiled 640","by native face width."]),
("target","detection","design/faces/system.md","Design / Decisions","Keep SCRFD, and record native face width and the distance between the eyes on every face, with native-resolution crops and the alignment transform.",["Keep SCRFD; test tiled and larger `det_size` on scans and album pages","Record native face width and inter-ocular distance on every face; keep native-resolution crops and the alignment transform"]),
("near","detection",ID,f"{WHO} / Quality","The detector's own score is already stored, but like the other quality signals it is trained on what web data finds hard, not on grain, fading or scratches, so test whether it predicts the faces reviewers rejected.",["SCRFD detection score (already stored)","All are trained on what web data finds hard, not on grain, fading or scratches."]),
("near","detection",P("retinaface"),"RetinaFace / For us","Weighting the images in a person's template by detection score is another way to weight by quality when matching faces, beside MagFace magnitude.",["**Detection score as template weight** (§4.7) is another quality-weighting option alongside MagFace magnitude."]),
("near","detection",S("nist-fate-age"),"NIST age evaluation / For us","Bin faces by the distance between the eyes in the original scan and report each age model's error and bias per bin, which sets how wide the age estimate should be for each face size.",["Bin faces by interocular distance in the original scan (< 20, 20–40, 40–80, > 80 px) and report each candidate age model's MAE and bias per bin and per age band. This sets the age-likelihood width per face size"]),
("near","detection",RS,f"{REST} / Experiments","Align eight burst frames by a similarity transform from the detector's five landmarks or by dense flow, fuse them, and see whether landmark alignment is precise enough.",["8 frames aligned by SCRFD-landmark similarity vs dense flow","Tests whether landmark alignment is precise enough."]),
("near","detection",ID,f"{WHO} / What already runs","The face store keeps faces below the score and size floors but never searches, clusters or reviews them.",["faces below `faces_min_score` 0.7 or `faces_min_px` 40 are stored but never searched, clustered or reviewed"]),
("near","detection",ID,f"{WHO} / What we conclude","Store a recognisability score beside the detector's score and use it to rank which reference photos to take.",["store a recognisability score (MagFace magnitude or AdaFace norm) beside the detector score for C2-C4 reference ranking"]),
# same-capture (grounding)
("target","same-capture",RS,f"{REST} / What we conclude","Fusing frames is worth building only for copies of one picture, such as scans, bursts and video, with a map of how many frames were merged and a fall back to the base frame.",["multi-frame fusion is worth building only for same-image copies** (scans, bursts, video), with a per-pixel robustness mask, a frames-merged map and fallback to the base frame"]),
("target","same-capture",P("handheld-mfsr"),"Handheld multi-frame super-resolution / Results","In good light about 8 frames come close to the 15-frame result, and sharpness peaks around 7 frames and then slowly gets worse.",["in good light the merge is within 40 dB of the 15-frame result at ~8 frames and **sharpness peaks around 7 frames, then degrades slowly**"]),
("target","same-capture",RS,f"{REST} / What we conclude","Build the first benchmark from several shifted low-resolution scans of one print, with one separate high-dpi scan as the truth.",["several shifted low-resolution scans of a print, one independent high-dpi scan as truth"]),
("near","same-capture",RS,f"{REST} / References","A photo of the same person taken on another occasion adds only about 0.2 to 0.6 dB, mostly texture; a reference adds real pixels only when it is nearly the same picture.",["a reference adds pixels only when it is nearly the same image; a genuinely different photo adds ~0.2-0.6 dB and mostly perceptual texture."]),
("near","same-capture",P("deep-burst-sr"),"Burst super-resolution / For us","Averaging frames without alignment is worse than one frame, so portraits taken decades apart should never be averaged.",["averaging frames without alignment is worse than one frame","do not average decades-apart portraits"]),
("near","same-capture",RS,f"{REST} / Gaps","No stored source gives a damage model for film grain, halftone screens, fading and scanner blur fitted to real scans.",["A degradation model for film grain, halftone screens, fading and scanner MTF fitted to real scans: no stored source"]),
("near","same-capture",RS,f"{REST} / What we conclude","Moving texture over from a reference needs matching held to landmarks or the face's texture map, because free patch matching can carry the wrong thing across.",["**Reference texture transfer needs landmark- or UV-constrained matching**; free patch matching (SRNTT, TTSR) is a contamination risk"]),
# population-only (grounding)
("target","population-only",PD,f"{DATE} / What the prior does","Our prior over years is a person's lifespan, birth to death, multiplied by how many archive photos fall in each decade.",["Ours is a lifespan prior (birth to death) times an archive decade histogram."]),
("target","population-only",P("photo-dating-facial-age"),"Dating photos from faces / Method","The decade-level prior puts weight on each decade in proportion to how many images it holds, a count that can be obtained from outside.",["pD decade-level, mass proportional to image counts (obtainable externally)"]),
("target","population-only",PD,f"{DATE} / What we conclude","Unless scans are typed at ingest, the archive's count of photos per decade will lean towards the years the scanning was done.",["**Typed timestamps at ingest**","an archive decade prior skewed to the scan years."]),
("target","population-only",P("photo-dating-facial-age"),"Dating photos from faces / Method","The uniform prior spreads each person's years evenly over the 100 after their birth.",["pU uniform over 100 years after birth"]),
("target","population-only",P("photo-dating-facial-age"),"Dating photos from faces / Method","The two oracle priors count movies per year and images per year in the test set itself.",["pM movies per year and pI images per year (oracles from the test set)"]),
("target","population-only",PD,f"{DATE} / Scene dating","A scene model trained on year-balanced data carries a near-flat prior, so the archive's own spread of years can be multiplied in openly.",["Year-balanced training (DEW-B) gives a near-uniform implicit prior, which is what lets us multiply in the archive's own prior explicitly"]),
("target","population-only",P("photo-dating-facial-age"),"Dating photos from faces / Method","The prior for several people in one photo is the product of each person's own prior over years.",["Joint prior is the product over people."]),
("target","population-only","faces-3d-and-correspondence.md","One face coordinate frame / Gaps","Growth norms for how children's skulls and faces develop have not been fetched, and are known only from prior knowledge.",["developmental craniofacial growth norms (Farkas, prior knowledge, unchecked)."]),
("near","population-only",PD,f"{DATE} / Where A01 departs","Divide the age model's output by the histogram of its training labels, or calibrate it on verified faces, before using it as a likelihood.",["Divide by the age model's training-label histogram, or calibrate likelihoods directly on verified faces; check by coverage"]),
("near","population-only",AG,f"{AGE} / What we conclude","Personalise age in steps, starting with the one that falls back to the population model when there is nothing of the person's to train on.",["BLR first because it shrinks to the population model with no training."]),
("near","population-only",P("photo-dating-facial-age"),"Dating photos from faces / Results","Even a prior weight of 0.1 gives a large gain over using none.",["λ = 0.1 already gives a large gain over λ = 0"]),
("near","population-only","faces-3d-and-correspondence.md","One face coordinate frame / What we conclude","An age-conditioned shape path over face-model coefficients, pulled towards the population for each person, has to be built and tested, because the face model has no age axis.",["FLAME has no age axis; an age-conditioned shape trajectory over FLAME coefficients per person (shrunk to a population prior) must be built and tested."]),
("near","population-only",S("imdb-wiki"),"IMDB-WIKI / Method","Ages are computed from the year a photo was taken by assuming 1 July, and the authors say they cannot vouch for the accuracy.",["1 July","can not vouch for the accuracy"]),
("near","population-only",PD,f"{DATE} / Bias","An age model that under-estimates older faces dates their photos too early: on faces aged 60 to 79 one model is off by 7.55 years and another by 20.96.",["an age model that under-estimates older faces dates their photos too early. DEX's bias on faces aged 60-79 is −7.55 years and DeepFace's −20.96"]),
# real-photos (evidence)
("target","real-photos",S("nist-fate-age"),"NIST age evaluation / Results","On sequestered government photos the best average age errors are 2.38 years for visa, 2.43 for application, 2.75 for border and 2.23 for mugshot pictures.",["visa roc-003 2.379; application roc-003 2.434; border innovatrics-000 2.748; mugshot roc-003 2.228."]),
("target","real-photos",S("nist-fate-age"),"NIST age evaluation / Results","Most age algorithms err less on larger faces: one goes from 2.8 years at 15 to 79 px between the eyes to 2.1 at 500 to 955 px, on mugshots of white men aged 18 to 30.",["MAE by interocular distance (white males 18–30, mugshots","incode-000 goes from 2.8 (15–79 px) to 2.1 (500–955 px)."]),
("target","real-photos",S("nist-frte-1n"),"NIST identification / Results","On border photos ten or more years apart the median developer misses the person 0.261 of the time, against 0.022 for visa and border pairs.",["visa/border 0.022","**border ΔT ≥ 10 y 0.261"]),
("target","real-photos",S("nist-frte-twins"),"NIST twins / Results","Same-sex fraternal twins are falsely matched 70 to 80 per cent of the time, at a threshold set so strangers match once in 10,000.",["Same-sex fraternal twins (genetically ordinary siblings born together) are falsely matched 70-80% of the time.","set to FMR = 0.0001 on mugshots"]),
("target","real-photos",P("adaface"),"AdaFace / Results","On surveillance video, matching against a single still, AdaFace finds the right person first 65.26% of the time against ArcFace's 57.35% when both are trained on MS1MV2.",["IJB-S Surveillance-to-Single rank-1 65.26 vs ArcFace 57.35"]),
("target","real-photos",P("gfpgan"),"GFPGAN / Results","On 180 low-quality celebrity child faces, many of them old black-and-white photos, GFPGAN's FID is 111.78, worse than PULSE at 102.74 and PSFRGAN at 107.40.",["**CelebChild-Test** (180 low-quality celebrity child faces, \"many of them are black-and-white old photos\")","CelebChild 111.78 / 4.349, where PULSE (102.74) and PSFRGAN (107.40) beat it on FID"]),
("target","real-photos",PD,f"{DATE} / What the prior does","On our own archive the face recogniser agrees with Immich's clusters 99% of the time for adults, so starting with the top verified name is fair.",["On our archive the identity posterior is sharp for adults (buffalo_l agrees with Immich clusters 99%), so Top-1 with human-verified names is a fair first implementation"]),
("target","real-photos",P("restoreformer"),"RestoreFormer / Results","On web photos, some of them badly degraded old pictures, RestoreFormer scores an FID of 77.33 against GFPGAN's 87.35, with no identity measure.",["WebPhoto 77.33","(GFP-GAN 49.96 / 111.78 / 87.35). No identity metric on real data."]),
("near","real-photos",PD,f"{DATE} / Bias","Shrinking faces to 64 px costs 2.6 years of age error on AgeDB compared with 256 px.",["64 px crops cost 2.6 years on AgeDB against 256 px"]),
("near","real-photos",P("photo-dating-facial-age"),"Dating photos from faces / Results","On movie stills labelled with release years, the full model's error is about 4.2 years with one known face and 2.1 with nine.",["stills scraped from the Czecho-Slovak Movie Database, label = release year","Full is about 4.2 with 1 face","and 2.1 with 9."]),
("near","real-photos",P("gfpgan"),"GFPGAN / Limits","The authors say severe real damage gives twisted details and blame the gap between their synthetic damage and the real world.",["severe real degradation gives \"twisted\" details with artefacts","blamed on synthetic degradation differing from the real world"]),
("near","real-photos",P("dex"),"DEX / Results","Old photographs are listed among the failure cases, with dark images and glasses.",["\"extreme conditions and/or corruptions, such as dark images, glasses, old photographs\""]),
("near","real-photos",S("nist-frte-1n"),"NIST identification / For us","Run each verified face in our store against a gallery of one picture per known person, half the probes from strangers, to set the threshold for suggestions.",["on the face store, run each verified face as a probe against a gallery of one image per known person (as NIST does), with half the probes from people not in the gallery","to set the auto-suggest threshold."]),
("near","real-photos",P("arcface"),"ArcFace / Results","On IJB-C, ArcFace accepts 97.27% of true pairs at one false accept in 10,000.",["IJB-C (§4.4, Table 7): TPR 97.27% at FPR 1e-4"]),
("near","real-photos",P("age-estimation-benchmark"),"Age estimation benchmark / Limits","The test sets are web or mugshot photos, and none holds scanned prints.",["the test sets are web or mugshot photos","No scanned prints"]),
("near","real-photos",S("nist-fate-age"),"NIST age evaluation / Limits","The headline tables cover adults of 18 to 30 and teenagers only, with no scanned or historic photos.",["Adults 18–30 and teenagers 13–16 only in the headline tables: no elderly, no infants, no scanned or historic photos"]),
# theory (evidence)
("target","theory",P("perception-distortion"),"Perception and distortion / Method","Theorem 1 shows that, when the divergence is convex in its second argument, the best achievable realism can only fall and bends one way as the allowed distortion grows, whatever the distortion measure.",["if d is convex in its second argument","P(D) is monotonically non-increasing and convex. No assumption on Δ."]),
("target","theory",P("deep-sets"),"Deep Sets / Method","A function of a set from a countable universe ignores order exactly when it can be written as a sum of per-item terms passed through one more function.",["f(X) on sets from a countable universe is permutation-invariant iff f(X) = ρ(Σ_{x∈X} φ(x))."]),
("target","theory",P("conformal-prediction-intro"),"Conformal prediction / Method","If calibration and test pairs are exchangeable, the prediction set holds the true value with probability at least one minus alpha.",["if calibration and test pairs are i.i.d. (exchangeable suffices, §6), P(Y_test ∈ C(X_test)) ≥ 1 − α"]),
("target","theory",P("coral"),"CORAL / Method","Minimising the weighted binary cross-entropy gives biases in non-increasing order, so the probabilities of being older than each age never cross.",["minimising the weighted binary cross-entropy gives b_1 ≥ b_2 ≥ …, so the probabilities are monotone."]),
("target","theory",P("dps"),"Diffusion posterior sampling / Method","The gap left by the sampling approximation is bounded, and the bound shrinks as the noise grows, which the authors give as the reason the method suits noisy problems.",["the Jensen gap of this approximation is bounded by","shrinks as noise σ grows (Remark 2), which the authors offer as why DPS suits noisy problems."]),
("target","theory",P("ddrm"),"DDRM / Method","For one choice of its two step settings the training objective reduces to the ordinary diffusion one, so an off-the-shelf model can be used with no retraining per problem.",["the DDRM ELBO reduces to the DDPM/DDIM objective, so an off-the-shelf DDPM is a valid (approximately optimal) DDRM model; no retraining per problem."]),
("near","theory",AG,f"{AGE} / Personal calibration","The per-person linear head has a closed form and needs no training on our data.",["Closed form, no training on our data"]),
("near","theory",P("perception-distortion"),"Perception and distortion / Limits","The result is about the average over a distribution, so it says nothing about which realistic detail on one face is true; we should report both axes for every restorer.",["the theorem is about average performance over a distribution, not about one face; it says nothing about which particular realistic detail is true."]),
("near","theory",P("conformal-prediction-intro"),"Conformal prediction / For us","Decades act like drift, so weighting calibration photos by how near their decade is would be the honest tool when most of them are recent digital ones.",["**Date drift**: decades act like drift; weighted conformal with decade proximity weights (Theorem 4) is the honest tool when calibration photos are mostly recent digital ones."]),
("near","theory",FE,f"{EVAL} / Set models","A network built this way picks the odd one out of 16 celebrity faces in 75% of sets, against 6.3% by chance.",["Deep Sets finds the odd one of 16 CelebA faces in 75% of sets vs 6.3% chance"]),
("near","theory",P("hallucination-metric-diffusion"),"Hallucination score / For us","Scoring hallucination while sampling, and choosing agreement with the input over realism, is the same stance as our evidence-first mode.",["a hallucination score used at sampling time, with the explicit policy \"favour input consistency over realism\", is the same stance as the agenda's evidence-first mode"]),
("near","theory",RS,f"{REST} / Limits","Agreement with the measurement is needed but not enough, because the unmeasured part is a population face and planted-hallucination tests are needed to check it.",["Measurement consistency is necessary, not sufficient (§3.6): the null-space part is a population face, and HalluGen-type planted-hallucination tests are needed to check it"]),
]


# Round 4: the real-photos targets the judges rejected, with passages that hold every claim, and near misses.
REVISED = [
("target","real-photos",S("nist-fate-age"),"NIST age evaluation / Results","On sequestered government photos the best average age errors are 2.38 years for visa, 2.43 for application, 2.75 for border and 2.23 for mugshot pictures.",["independent leaderboard of 61 age-estimation submissions on sequestered government photos (visa, application, border, mugshot).","Best by dataset**: visa roc-003 2.379; application roc-003 2.434; border innovatrics-000 2.748; mugshot roc-003 2.228."]),
("target","real-photos",S("nist-fate-age"),"NIST age evaluation / Results","Most age algorithms err less on larger faces: one goes from 2.8 years at 15 to 79 px between the eyes to 2.1 at 500 to 955 px.",["most algorithms have lower MAE at larger IOD; for example incode-000 goes from 2.8 (15–79 px) to 2.1 (500–955 px)."]),
("target","real-photos",S("nist-frte-1n"),"NIST identification / Results","On border photos ten or more years apart the median developer's error is 0.261, against 0.022 for visa and border pairs.",["Medians across developers: mugshot 1.6M 0.007; webcam 0.038; profile 0.61; visa/border 0.022; kiosk 0.139; **border ΔT ≥ 10 y 0.261"]),
("target","real-photos",P("adaface"),"AdaFace / Results","On low-quality surveillance video, matched against a single still, AdaFace trained on MS1MV2 ranks the right person first 65.26% of the time against ArcFace's 57.35%.",["Low quality, MS1MV2 (Table 3b): IJB-S Surveillance-to-Single rank-1 65.26 vs ArcFace 57.35"]),
("target","real-photos",P("restoreformer"),"RestoreFormer / Results","On the real web-photo set RestoreFormer scores an FID of 77.33 against GFPGAN's 87.35, and no identity measure is given for real data.",["**Real sets** (Table 2, FID only): LFW 47.75, CelebChild 101.22, WebPhoto 77.33, best on all three (GFP-GAN 49.96 / 111.78 / 87.35). No identity metric on real data."]),
("near","real-photos",PD,f"{DATE} / Bias","Shrinking face crops to 64 px costs 2.6 years of age error on AgeDB against 256 px.",["64 px crops cost 2.6 years on AgeDB against 256 px"]),
("near","real-photos",P("adaface"),"AdaFace / Results","On AgeDB, AdaFace trained on MS1MV2 scores 98.05 against ArcFace's 98.28.",["MS1MV2: AdaFace AgeDB 98.05","ArcFace 98.28"]),
("near","real-photos",P("deep-burst-sr"),"Burst super-resolution / Results","Averaging the frames scores 35.45 dB on synthetic bursts, below using a single image.",["Fusion** (Table 3, synthetic)","average-pool 35.45, below the single image"]),
("near","real-photos",S("nist-fate-age"),"NIST age evaluation / For us","Copy NIST's error-by-eye-distance table on our verified faces, with bins taken from the original scans.",["copy NIST's IOD-binned MAE on our verified subset. Bin faces by interocular distance in the original scan"]),
("near","real-photos",S("nist-fate-age"),"NIST age evaluation / Limits","The entries are mostly commercial black boxes, with no method details and no weights we could use.",["Mostly commercial black boxes; no method details, and no weights for us to use."]),
]


def plain(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return re.sub(r"\s+", " ", s.replace("**", "").replace("`", "")).strip()


def write(root, items, prefix, name):
    rows, bad = [], []
    for i, (kind, target, doc, head, text, passages) in enumerate(items, 1):
        for p in passages:
            if plain(p) not in plain((root / doc).read_text()):
                bad.append(f"{prefix}{i:02d} {doc}: {p[:80]}")
        cites = doc[: -len("README.md")] if doc.endswith("README.md") else doc
        rows.append([f"{prefix}{i:02d}", kind, target, f"[{head}] {text}", cites, cites,
                     " ... ".join(plain(p) for p in passages)])
    if bad:
        raise SystemExit("not verbatim:\n" + "\n".join(bad))
    with open(Path(__file__).parent / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "kind", "target", "draft", "from", "cites", "source_passage"])
        w.writerows(rows)
    t = sum(r[1] == "target" for r in rows)
    print(f"{len(rows)} drafts: {t} targets, {len(rows) - t} near misses")


write(Path(sys.argv[1]), D, "d", "drafts.csv")
write(Path(sys.argv[1]), REVISED, "w", "revised.csv")
