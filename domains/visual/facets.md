# Visual taxonomy: facets

**In one line**: three sorting questions for every source and finding in visual-research (which task, what
subject-specific evidence the output rests on, what kind of support the item has), set A, chosen by Jonathan
2026-11-30, with the two alternatives he did not take.

**In plain words**: a facet is a question you can ask of any item, with a short list of answers. With set A you
could find, for example, "every restoration finding that leans on other photos of the same person and was only
shown on a benchmark". The faces design needs that kind of question most often: it keeps asking whether a detail
came from this photo, from the person's other photos, or from a model's prior. Stage 1 only needs facets that work
across the whole visual domain, so the values are chosen to hold for photo restoration and video generation too,
not only faces. Those areas get finer facets later (method v1.1 M1).

**Status**: set A chosen by Jonathan, 2026-11-30 (process step 4), and in use since 2026-12-07. Its 18 values have
`approved` entries in [`glossary.md`](./glossary.md).

## How these were found

- **Compared unlike items** (constant comparison) in the [build sample](./samples.md):
  - a detector's landmark gain (`b04`);
  - a personal age-calibration finding (`b52`);
  - a posterior-sampling method for inverse problems (`b26`);
  - our export decision with C2PA (`b05`);
  - Deep Sets' theorem (`b44`).

  Each of these is about one task, rests on a different kind of subject evidence (this image only, the person's
  other photos, a population prior, nothing at all), and is backed by a different kind of support (a benchmark,
  a proof, our own proposal).
- **Reused the scope's competency questions**: CQ1 gives `task`, CQ2 gives `grounding` and CQ3 gives `evidence`
  ([scope.md](./scope.md)).
- **Generalised the agenda's evidence hierarchy**: the faces agenda grades each output detail as observed,
  transferred, inferred or synthesised. `grounding` asks the same question one level up, of a method or a
  finding, and it applies unchanged to restoring a landscape or generating a video from reference frames.
- **Checked against general categories** (OBO Foundry Table 1):
  - `task` is a process;
  - `grounding` is a role (what the input plays in producing the output);
  - `evidence` is a quality of the item.
- **Tried on the build sample**: one sorter, not a round. Every item took one value of each facet; the counts are
  below. In a first try `restoration` took 27 of 60 items, so geometry (3D fits, correspondence, atlases) was
  split out as its own task.

## Set A (chosen): task, grounding, evidence

### Task (`task`)

- **Question**: which task is it about?
- **Principle**: the task whose output would change if the item were acted on. A method used inside another task
  (an identity embedding used to score a restorer) takes the task it is used for in the item.
- **Values**: `detection`, `recognition`, `estimation`, `restoration`, `generation`, `geometry`, `evaluation`, `records`
- **Value notes** (build-sample count in brackets):
  - `detection` (2): finding and aligning faces or objects: detectors, landmarks, size limits.
  - `recognition` (6): who it is: embeddings, verification, clustering, thresholds, relatives.
  - `estimation` (13): reading a quantity from an image: age, date, capture type, pose, expression.
  - `restoration` (16): recovering an existing image: denoising, super-resolution, deblurring, reference-based and multi-frame restoration, inverse problems.
  - `generation` (4): making an image no capture shows: identity-conditioned portraits, re-ageing, novel views.
  - `geometry` (11): shape and correspondence: 3D face models, fitting, UV atlases, dense features, reconstruction of scenes.
  - `evaluation` (5): telling whether an output is right: metrics, protocols, hallucination detection, human tests.
  - `records` (3): what is stored and how: provenance, metadata, export, the face store.

### Grounding (`grounding`)

- **Question**: what subject-specific evidence does the method or output rest on?
- **Principle**: the widest source of evidence about this subject that the item uses. The subject is what the
  output is about: the photo for a photo-level output (a date, a capture type), the person for a person-level one
  (identity, age, a portrait) (step 5, `t09`). "Widest" is the first in
  this order: `same-subject`, `same-capture`, `single-image`, `population-only`, `none`.
- **Values**: `same-subject`, `same-capture`, `single-image`, `population-only`, `none`
- **Value notes**:
  - `same-subject` (30): other images of the same person or thing from other captures: references, galleries, personal calibration.
  - `same-capture` (3): several images of one capture: bursts, repeated scans of one print, video frames.
  - `single-image` (18): the one image being processed, plus a learned prior.
  - `population-only` (2): statistics over many subjects with no image of this one, such as a decade prior.
  - `none` (7): no subject evidence: infrastructure, licences, theory, process.

### Evidence (`evidence`)

- **Question**: what kind of support stands behind it?
- **Principle**: the strongest support the item itself reports, taking the item as written: a finding that
  describes a paper's method without its numbers is `account`, even if the paper has them (step 5, `t02`). "Strongest" is the first in this order:
  `real-photos`, `benchmark`, `theory`, `account`, `proposal`.
- **Values**: `real-photos`, `benchmark`, `theory`, `account`, `proposal`
- **Value notes**:
  - `real-photos` (6): measured on real degraded, archival or operational images (NIST's government photos, real scans).
  - `benchmark` (18): measured on a public dataset, including synthetic degradations of clean images.
  - `theory` (2): a proof or derivation.
  - `account` (13): a description, model card, standard or claim with no measurement we can see.
  - `proposal` (21): our own decision, experiment or open question.

### Open for step 5

- CQ3 separates synthetic degradations from celebrity and web benchmarks. Set A keeps both in `benchmark`, because
  most restoration papers report both in one table. Step 5 tests whether raters can split them; if they can,
  `benchmark` becomes `synthetic` and `benchmark`.
- Small values (`detection`, `same-capture`, `population-only`, `theory`) get probe items before round 1
  (method v1.1 M2), as `learning` and `recommending` did.
- Photo restoration and video generation have no items yet. When their first topic docs land, a probe round
  checks that their items take these values without a new one (scope, stages 3 and 4).

### Step 5: bare facet test (12 items, 2026-11-30)

One sorter classified `t01`-`t12` with the facet names and value notes only. All twelve took a value of each facet,
and no value was missing. Five hesitated, and each gave a rule rather than a new value:

| Item | Took | Hesitation and outcome |
|---|---|---|
| `t02` AlbumVSR's atlas, described | geometry, same-subject, account | the paper has numbers but the item does not: evidence is the item as written (principle above) |
| `t03` BioDDM | restoration, single-image, benchmark | looks like identity guidance, but the identity comes from the degraded input itself, so `single-image`; it becomes the near miss for `same-subject` |
| `t04` DINOv3 in metrics, not guidance | evaluation, none, proposal | sits in the geometry doc; the task it would change is evaluation (task principle) |
| `t08` RigFace, unreadable | generation, none, account | an unreadable source takes the task and grounding of the passage that cites it, and `account` (rule for raters) |
| `t09` D13 review order | estimation, single-image, proposal | dating a photo from its other faces: the subject is the photo, so `single-image` (principle above); a review loop takes the task whose output it improves |

The split CQ3 asks for (synthetic degradations versus web benchmarks) could be made on these items: `t03` is
synthetic, `t06`, `t10` and `t12` are real benchmark photos. It stays one value until round 1 shows whether raters
agree on it for papers that report both.

### Round 1 (2026-11-30)

All three facets pass J23 (Fleiss' κ `task` 0.83, `grounding` 0.78, `evidence` 0.66;
[results](./rounds/round-1/results.md)). The fixes are scope notes and rater rules, not new values: method results
take the method's task, `none` only when no image of a subject is involved, a stated measured number is `benchmark`,
and corrections are `proposal` unless they quote a measured result. Unsorted: `r02` (`task`), `r32` (`grounding`),
`r07` (`evidence`). Round 2 tests the fixes on the held-out items.

### Round 2 (2026-11-30)

Passes on the held-out items: Fleiss' κ `task` 0.87, `grounding` 0.77, `evidence` 0.91
([results](./rounds/round-2/results.md)). Two scope notes: a generator conditioned on a photo of the person is
`same-subject`; a ground truth is not an input, so a metric is not `same-capture`.

### Probe rounds 3 and 4 (2026-12-07)

Five values had fewer than five test items after rounds 1 and 2 (`detection`, `same-capture`, `population-only`,
`real-photos`, `theory`). Probe items filled all five (M9; [round 3](./rounds/round-3/results.md),
[round 4](./rounds/round-4/results.md)); no value or rule changed.

### Checks

- **Mutual exclusivity**: a reference-based restorer that also uses a burst takes `same-subject` (the wider); a
  finding that reports a benchmark and a real-scan check takes `real-photos`.
- **Independence**: the facets vary across one another in the build sample. For example, `restoration` items include
  `single-image` (`b20`, `b26`), `same-capture` (`b35`) and `same-subject` (`b03`), and both `benchmark` (`b03`)
  and `real-photos` (`b35`).
- **Counts**: no facet has more than eight values, so test T6 is met.

## Set B: task and evidence only

- **For**: two facets, a simple grid; `grounding` is the hardest to rate and could be left to the topic docs.
- **Against**: it loses CQ2, which is the question the faces design asks most (D15's observed and synthesised
  masks, D17's reference selection). It would also leave restoration, at 16 items, with no way to split blind from
  reference-based methods.

## Set C: set A plus `subject`

Set C adds a fourth facet, `subject` (`face`, `person`, `scene`, `video`, `any`): what the images show.

- **For**: it is ready for photo restoration and video generation, and lets you ask "every restoration item about
  scenes, not faces".
- **Against**: today it is nearly constant (every item comes from the faces area; only a few, such as NeRF `b40` and burst super-resolution `b35`, are not about faces), so a round cannot test it. It can be
  added at stage 3 when the first non-face items exist, which the process allows (M1).

## Recommendation

Set A. Each facet answers a competency question (1: `task`, 2: `grounding`, 3: `evidence`), every value occurred
in the build sample, and the values are written for any visual area, not only faces. Set B drops the question the
design depends on. Set C's `subject` is better added at stage 3, when there are items to test it on.
