# Visual taxonomy: scope

**In one line**: the vocabulary for `jburnhams/visual-research` (visual AI and ML for Jonathan's projects:
first longitudinal facial reconstruction from the family photo archive, later photo restoration, video
generation and more), built in stages: first the core words every visual area shares and the questions that
sort every source and finding, then one stage per area.

**In plain words**: visual-research reads papers, benchmarks and code about recognising, dating, restoring
and generating images. The field uses many words for one thing (restoration, enhancement, super-resolution,
upscaling, reconstruction; reference, exemplar, guide, prompt image; identity, person, subject, ID; age,
apparent age, chronological age, biological age) and one word for several ("reconstruction" is a 3D fit, a
restored photo and a generated portrait; "fidelity" is pixel agreement, identity agreement and faithfulness to
evidence; "prior" is a learned generative model and a Bayesian prior over dates; "reference" is a photo of the
same person and the ground-truth image a metric compares against). This folder fixes one word per idea, and a
few questions that sort every source and finding, so research passes, designs and the agents that write
strata-models' face and image code say the same thing the same way.

Built with the method in [`design/process.md`](../../design/process.md) (version 1) and
[`design/spec.md`](../../design/spec.md), with the large-domain changes of
[`design/method-v1.1.md`](../../design/method-v1.1.md) (M1-M9, proposed), as `voice`, `learning` and
`recommending` are.

- **Context**: [`jburnhams/visual-research`](https://github.com/jburnhams/visual-research) (private): the
  agendas (`agendas/`), the topic docs at the root (`<area>-*.md`, first `faces-*.md`), the designs in
  `design/<area>/`, and the READMEs of the source folders (`papers/`, `specs/`, `repos/`). Also read by
  [`jburnhams/strata-models`](https://github.com/jburnhams/strata-models) where its face store and image roles
  are designed. Short context name: `visual`.
- **Purpose**: to name the concepts of visual AI once, and sort every source and finding the repo holds by
  the questions a research pass or a design asks of it: which task it is about, what it takes in and what it
  claims about its output, and what kind of evidence it rests on.
- **Readers**, in priority order (◆ J9, recommendation followed): Jonathan first; then the agents that write
  visual-research and strata-models. Where they conflict, Jonathan's reading wins.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; Jonathan reviews
  [`changelog.md`](./changelog.md) and can veto (J8, spec G1).
- **Status**: `in use`, 2026-12-07 (stage 1 adopted). Steps 0 to 11 done ([samples](./samples.md),
  [harvest](./harvest.md), [facets](./facets.md), set A chosen by Jonathan, [glossary](./glossary.md), rounds
  [1](./rounds/round-1/results.md) and [2](./rounds/round-2/results.md) passing J23 and T9, probe rounds
  [3](./rounds/round-3/results.md) and [4](./rounds/round-4/results.md)). Stages 2 to 4 not started.

## Step 0: start, and reuse

- **The domain is being worked in**: visual-research was started on 2026-11-30 with Jonathan's
  longitudinal-faces survey and about 120 sources, and strata-models already runs a face store whose words
  (face, identity, assignment, hint, not-same) the design will use (J10).
- **Jonathan's direction** (2026-11-30): the repo "will grow to cover loads of visual ai stuff (say video
  generation, photo restoration)", so the kernel and the first facets must work across areas, not only for
  faces.
- **Existing vocabularies to reuse** (Z39.19 §11.1.1; Noy and McGuinness step 2), checked when the sources are
  written up:
  - The survey's own terms: the evidence levels **observed / transferred / inferred / synthesised**, the tasks
    **R0-R3** (same-image restoration, reference-guided restoration, canonical composite, age interpolation or
    extrapolation), the protocols P0-P7, and its data model (Person, Asset/Capture, Observation, Assertion,
    IdentityHypothesis, TemporalHypothesis, EvidenceBundle, GeneratedPortrait).
  - strata-models' face store (`docs/database.md#faces`): face image, face, embedding, identity, assignment,
    hint, batch, not-same, tag.
  - Immich's words (person, face, asset, cluster) for the archive it indexes.
  - Standards: C2PA (manifest, assertion, ingredient, action, digital source type), EXIF/XMP date fields
    (DateTimeOriginal, DateTimeDigitized). These keep their spelling; an entry maps them.
  - Field words with settled meanings: chronological, apparent and biological age (agenda §3.3); the
    perception-distortion trade-off (Blau and Michaeli); range and null space (DDNM).

## Stages (proposal M1)

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel | the words every visual area uses (image, capture, observation, face, person, identity, reference, restoration, super-resolution, generation, prior, fidelity, hallucination, evidence level, ...) and the split into areas | in use 2026-12-07 |
| 2. Longitudinal faces | identity, age and date inference, evidence bundles, composites, ageing | not started |
| 3. Photo restoration | damage, degradation models, colourisation, scans and prints, whole-image restoration | not started (no area in the repo yet) |
| 4. Video generation | not yet researched | not started |

Later areas get a stage when the repo gains an agenda for them.

## Competency questions (stage 1)

Answered from `facets.md` and `glossary.md` alone (T10).

1. Which sources and findings are about recognising who is in an image, which about when it was taken or how old someone is, which about restoring an existing image, and which about generating a new one?
2. Which methods keep to the input's pixels, which use other photos of the same person, and which generate content no photo shows?
3. Which findings were measured on real archival or degraded photos, which on synthetic degradations of clean images, which on celebrity or web benchmarks, and which are only claimed?
4. What is the difference between restoration, enhancement, super-resolution and reconstruction?
5. What is the difference between an observed, a transferred, an inferred and a synthesised detail?
6. What is the difference between a reference photo, a ground-truth image and a reference clip or reference in other domains?
7. What is the difference between chronological age, apparent age and biological age?
8. What is the difference between identity fidelity, pixel fidelity and faithfulness to evidence, and which metric measures each?
9. What is the difference between a hallucination, an unsupported detail and a false detail?
10. What is the difference between a face, an observation, a person and an identity?
11. What is the difference between a capture, a scan, a print and a derivative?
12. Which methods need a 3D face model, and which work in 2D?
13. Which words here mean the same as a `voice`, `agents` or `recommending` term, and which only look the same?

## Out of scope

- **Model and method names** (ArcFace, CodeFormer, MyTimeMachine) keep their authors' names; an entry may name
  them as examples, not redefine them.
- **Standards' identifiers** (C2PA, EXIF, XMP fields) keep their spelling; an entry maps them.
- **strata-models' code identifiers** (table and column names) keep their names; an entry may list one as a
  hidden label.
- **Model and agent words** (language model, eval, benchmark, LLM judge): `agents`.
- **Interface design** of review screens: `ux`.
- **Stored copies and quotes** keep their authors' words.

## Neighbours

- **voice**: reference clip, teacher, student, real and synthetic data, held-out set, listening test; likely
  shared words: reference, real data, synthetic data, held-out set, consent.
- **agents**: language model, eval, benchmark, LLM judge (VLMs that date or describe photos).
- **recommending**: evidence, confidence, calibration (relatedMatch candidates).
- **ux**: review screens for identity and date decisions.

## Ending conditions (each stage)

As `learning` and `recommending` (J23 and method v1.1), on the same round: T1-T6 clean; T7 on a fresh sample of
five per value of the largest facet with at most 3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on every facet across
three raters from three model families, and Cohen's κ ≥ 0.6 between the two non-Claude raters; T9 at least 80%
of preferred labels guessed right; T10 every competency question answered in `changelog.md`; T11 no unmarked
synonym or missing facet; no facet added, split or merged in the last round.
