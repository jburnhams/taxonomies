# Visual taxonomy: changelog

## 2026-12-07

**Stage 1 adopted: probe rounds, two last label fixes, all 54 entries `approved` (branch
`claude/visual-stage1-adopt`).** Jonathan asked to continue and agreed the probe round and paid Gemini calls.
- `probes/`, `rounds/round-3/`, `rounds/round-4/` **new**: probe items fill `detection`, `same-capture`,
  `population-only`, `real-photos` and `theory` to at least five each; name tests.
- `glossary.md`: relabel `theory` "proof" → "mathematical proof" (ID kept); **new** `face-observation`
  (competency question 10); `Matches` lines for words shared with `voice`, `agents` and `recommending`, and the
  `prompts:` references renamed to `agents:`; `benchmark` scope says why synthetic degradations are not split off.
  Every entry `approved` (G1; Jonathan can veto).
- `facets.md`, `scope.md`: status `in use`.

**Ending conditions**
- **T1-T6**: clean but for one T3 flag, the plural in "real degraded photos", kept on purpose (label choice 8).
- **T7, T8**: round 2 (Fleiss' κ 0.87 / 0.77 / 0.91; no item without a majority). The two scope notes written after
  round 2 (`same-subject` for identity-conditioned generators, `same-capture` for ground truths) have not had a
  held-out agreement round of their own.
- **T9**: round 2 50 of 53; the three that failed were relabelled or tightened and retested in round 3.
- **T10**, competency questions:
  1. `task`: `recognition`, `estimation`, `restoration`, `generation`.
  2. `grounding`: `single-image` keeps to the input, `same-subject` uses other photos; content no photo shows is a
     `synthesised-detail`.
  3. `evidence`: `real-photos`, `benchmark`, `account` (claimed). **Partly answered**: synthetic degradations and
     celebrity or web benchmarks are both `benchmark`, because papers usually report them in one table.
  4. `restoration` (alias enhancement), `super-resolution` (narrower); "reconstruction" is split into `restoration`,
     `3d-fit` and `composite-portrait`.
  5. `observed-detail`, `transferred-detail`, `inferred-detail`, `synthesised-detail`.
  6. `reference-photo`, `ground-truth-image`; `voice:reference-clip` and `voice:hidden-reference` by `Matches`.
  7. `chronological-age`, `apparent-age`, `biological-age`.
  8. `identity-fidelity` (AdaFace), `pixel-fidelity` (PSNR, SSIM, LPIPS, DISTS), `faithfulness` (masks and trait audit).
  9. `hallucination` is an alias of "false detail" and "unsupported detail" of "synthesised detail".
  10. `face`, `face-observation`, `person`, `identity-record`.
  11. `capture`, `scan`, `print`, `derivative`.
  12. `3d-face-model`: methods that use one are `geometry` or work in its frame.
  13. The `Matches` lines: related on `evaluation`, `benchmark`, `proposal`, `reference-photo`, `ground-truth-image`
      and `real-photos`; only the word on `generation`, `person` (`agents`) and `capture`.
- **T11**: the raters' "unsure" notes weigh two listed values against each other and none asks for a missing one; no
  facet was added, split or merged.

## 2026-11-30

**Round 2 results (branch `claude/project-thread-8papnr`).** Same three raters on the 50 held-out items. J23 passes:
Fleiss' κ `task` 0.87, `grounding` 0.77, `evidence` 0.91. The name test passes at 94%.
- `rounds/round-2/`: answers, raw replies, name-test guesses and `kappa.txt` (run on omarchy); `results.md` and
  `name-test/results.md` **new**.
- `glossary.md`: relabel `account` "description only" → "unmeasured claim", `theory` → "proof" (IDs kept, not yet
  retested); scope notes on `same-subject` (identity-conditioned generators) and `same-capture` (ground truth); `inferred-detail` near miss against learned priors.
- `facets.md`, `scope.md`: round 2 summary and status.

**Round 1 results and round 2 kit (branch `claude/project-thread-8papnr`).** Three raters ran on omarchy (Claude Opus
5.5, GPT-6.2-Astra, Gemini 3.8 Flash on the paid key by Jonathan's choice). J23 passes: Fleiss' κ `task` 0.83,
`grounding` 0.78, `evidence` 0.66. The name test passes at 92%.
- `rounds/round-1/`: answers, raw replies, name-test guesses and `kappa.txt` (run on omarchy); `results.md` and
  `name-test/results.md` **new**.
- `glossary.md`: relabel `account` → "description only", `records` → "storage", `real-photos` → "real degraded
  photos", `hallucination` → "false detail" (IDs kept); scope notes on `evaluation`, `none`, `account`, `proposal`,
  `theory`. Label choices 6, 8 and 9 rewritten.
- `facets.md`: round 1 summary.
- `rounds/round-2/` **new**: held-out items `h01`-`h50`, prompts with the new rules, name test of all 53 labels.

**Round 1 kit (branch `claude/project-thread-8papnr`).** Jonathan agreed (2026-11-30) that item text from
visual-research may be copied here, as for `learning` and `recommending`. Process steps 7 and 8.
- `rounds/round-1/` **new**: `items.csv` (`r01`-`r50`), `make_prompts.py`, three shuffled rater prompts, the name
  test prompt for 53 labels, and a README with how to run and score them.
- `glossary.md`: `same-subject` scope no longer points raters at `facets.md`.
- `samples.md`: item-text note updated.

**Facet set A chosen; bare facet test and glossary candidates (branch `claude/project-thread-8papnr`).** Jonathan
chose set A (task, grounding, evidence) on the decision card. Steps 5 and 6.
- `facets.md`: set A marked chosen; step 5 results on `t01`-`t12` (no value missing; rules for the subject of a
  photo-level output, evidence as written, and unreadable sources).
- `glossary.md` **new**: 18 facet values and 35 kernel terms, all `candidate`; nine label choices listed for
  Jonathan's veto (J8). `tools/check_domain.py` passes except two plural flags, explained there.
- `scope.md`: status updated.

**Samples, harvest and facet options (branch `claude/project-thread-8papnr`).** Steps 2 to 4 over
visual-research at `809bbd5`, once its topic and design docs existed.
- `sample.py` **new**: adapted from `recommending`; items are sources, topic and design findings, and decision
  and experiment table rows. Seed 20261130.
- `items-all.csv` **new**: 172 items drawn from 574.
- `samples.md` **new**: build 60, test 12, round 50, held-out 50. Item text copying awaits Jonathan's say.
- `harvest.md` **new**: term counts over 139,049 words, 16 synonym sets, 12 homonyms.
- `facets.md` **new**: sets A (task, grounding, evidence; recommended), B and C, for Jonathan to choose.
- `scope.md`: status updated.

**Start the domain: scope (branch `claude/project-thread-8papnr`).** Jonathan asked for a taxonomy for
visual-research built by this repo's process, and said the repo will grow to cover much more visual AI than
faces (video generation, photo restoration), so the kernel is for every visual area and faces are its first
stage-2 area.
- `scope.md` **new**: steps 0 and 1, stages, 13 competency questions, out of scope, neighbours, ending
  conditions.
- `requests.md` **new**: empty.
