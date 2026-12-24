# Recommending taxonomy: changelog

## 2026-12-24

**Parents recorded for definitions that already named one (T4).** Nothing breaking: no label, ID or alias changed, and no term covers more or less than before.
- **redefine** (parent recorded) `candidate` and `rest-option` under `activity`; `logging-policy` and `fixed-order-fallback` under `policy`; `repeat-play` and `resumption` under `play`. `resumption` said "a later play" and now says "a play" (an earlier one is named already).
- **redefine** (clarified) `policy`: the scope says a fixed order that uses no predictions counts, as `fixed-order-fallback` is one.
- **redefine** (corrected) `serendipity`: a quality of an activity, not an activity; its Kind was already `property`.
- **redefine** (clarified) `follow`: an act in which a person asks to keep up, not "a person's choice", which here is taking an activity from what was offered. Its near miss says "standing request" to match.
- Proposed by: Claude. Approved by: Claude (J8).

## 2026-12-14

**Adopt stage 3 (media) after rounds 1-2 (branch `claude/recommending-stage-3`).** Jonathan asked for stage 3 while Tubes gathers data. Codex was over its usage limit until 2026-12-19, so the OpenAI rater (`gpt-6-luna`) was reached through OpenCode's Go plan, the route Jonathan asked for the same day (`tools/run_rater.py cli opencode`, method M6).
- `scope.md`: stage 3 in progress; competency questions 21-26.
- `facets.md`: `grain` (creator, media work, version of a work, work collection, part of a work) and `surface` (home page, up next, related list, creator page, theme page, search, continue list, every surface).
- `glossary.md`: 25 entries: 13 facet values and 12 terms (play, resumption, series continuation, repeat play, watch time, fraction of a work played, skippable segment, popularity, enrichment tier, row, follow, watch history). `check_domain.py`: 111 terms, only the three known plural flags.
- `rounds/stage3-round-1/` **new** (40 quoted sentences) and `rounds/stage3-round-2/` **new** (48 fresh sentences written by Gemini; name test). `tools/run_rater.py` gains `cli opencode` (`--family`, `--model`), with tests, and `design/method-v1.1.md` M6 says what the route is and what it records as a deviation.
- **Agreement (J23)**: round 1 (40 quoted sentences) Fleiss κ 0.76 (`grain`) and 0.90 (`surface`), OpenAI-Gemini 0.74 and 0.86; round 2 (48 fresh sentences) 0.97 and 1.00, 0.95 and 1.00; every value five items or more in round 2; no three-way splits.
- **Fourth rater**: GLM-5.3 on the Go plan through strata-models (`tools/run_rater.py api strata-models`): four-way Fleiss κ 0.83 and 0.87 (round 1), 0.97 and 1.00 (round 2).
- **Review** (CodeRabbit on PR 186): `watch time` is now elapsed time, and `fraction of a work played` the share of the work, as the near miss said; the no-fit notes are counted in the results (one Unsorted item in round 1).
- **Name test (T9)**: two readers (Gemini, OpenAI), 24 of 25 first time; `coverage` relabelled, after "share seen" missed with both, to `fraction of a work played`, which both read right.
- **T10**, competency questions 21-26: 21 by `grain`; 22 by `surface`; 23 by `play`, `resumption`, `repeat-play` and `series-continuation`; 24 by `watch-time`, `coverage` (fraction of a work played) and `fulfilment`; 25 by `popularity`, `desirability` and `follow`; 26 by `row`, `slate` and `work-collection`.
- **adopt** stage 3 (step 10, spec G1 / J8, subject to Jonathan's veto): the 25 entries are `approved`.

## 2026-12-07

**Adopt stage 2 after rounds 2-3 (branch `claude/recommending-stage-2`).**
- `rounds/stage2-round-1/results.md`, `rounds/stage2-round-2/`, `rounds/stage2-round-3/` **new**. The evidence for adoption is round 2 (37 quoted sentences: `owner` κ 0.88, `cadence` 0.74, three splits) and round 3 (48 fresh sentences: 0.96 and 1.00, every value at least five items), both with Claude, OpenAI and a Gemini Pro-class rater (J23). Round 1 (written items, Gemini Flash) is kept but does not count. Name test 21 of 25 (84%). Rounds have no `round.json` manifest (M10 is proposed), so `check_round.py` skips them; run records are in `runs/`.
- **Correction after review** (CodeRabbit on PR 97): an earlier draft of this entry cited round 1 for five items per value, used a Flash rater and counted 23 of 25 on the name test.
- **T10**, competency questions 14-20: 14 by `owner`; 15 by `cadence`; 16 by the eligible set, `learning-zone`, `open-skill` and `learning:pacing-gate` (near misses); 17 by `willingness` and `first-try-success`, apart from `learning:engagement` and mastery; 18 by instrumental value, `readiness-potential` and `recovery-activity` (a breather is its near miss); 19 by reward, `learning-progress` and `next-session-check`; 20 by `fixed-order-fallback`.
- `rounds/*/make_prompts.py` (stage 2): read the glossary at the kit commit, as UTF-8, so a rerun writes the bytes the raters saw.
- **rename** (labels only, IDs kept, before any repo used them): "curriculum call", "recommender call", "learner call", "grown-up call" to possessives; "on review" to **design change**; "learning zone" to **skill zone**.
- **adopt** stage 2 (step 10, spec G1 / J8, subject to Jonathan's veto): the 25 entries are `approved`.

**Start stage 2 (elearning): frame, facets, candidate glossary and round 1 kit (branch `claude/recommending-stage-2`).** Jonathan asked for taxonomy stage 2 before the central engine is built.
- `scope.md`: stage 2 in progress; competency questions 14-20.
- `facets.md`: two candidate facets for elearning decisions, `owner` (whose call: curriculum, recommender, learner, grown-up, fixed safeguard) and `cadence` (when it changes: each answer, each session, overnight, on review), from recommending-research's ownership table and the two-speed design (D24).
- `glossary.md`: 25 `candidate` entries: 9 facet values and 16 terms (`curriculum-service`, `activity-generator`, `learning-zone`, `open-skill`, `move-rule`, `willingness`, `first-try-success`, `refusal`, `readiness-potential`, `recovery-activity`, `choice-screen`, `fixed-order-fallback`, `learning-progress`, `next-session-check`, `model-snapshot`, `session-state`). Examples link recommending-research at `682ac3f`; counts over its `*.md` at that commit. `check_domain.py`: 86 terms, only the three known T3 plurals.
- `rounds/stage2-round-1/` **new**: 37 items written from recommending-research's designs, learning-research's Flashtap changes and Flashtap's docs (shuffled, seed 2207), the drafting key `key.csv`, `make_prompts.py` (seeds 221-223) and three rater prompts.

## 2026-11-30

**Adopt stage 1 (branch `claude/project-thread-118554`).** Jonathan chose to adopt on 2026-11-30.
- **Adopt** stage 1 (process step 10). `scope.md` status is now `in use`, and all 61 entries in `glossary.md` are `approved`, each with a History line. How each ending condition is met:
  - **T1-T6**: three flags remain, T3 plurals on `signals`, `values` and `records`. These are area names, explained in the label choices.
  - **T7 and T8**: rounds 1 and 2 passed J23 (Fleiss' κ ≥ 0.76 on every facet), with one item Unsorted in each round.
  - **T9**: 89%.
  - **T10**: competency questions 1-3 are answered by the three facets (`area`, `evidence`, `use`), and 4-12 by the kernel entries' definitions and near misses.
  - **T11**: the rater notes marked "unsure" in rounds 1-4 weigh two existing values against each other (for example `evaluation` or `exploration` for off-policy learning, `any` or `media` for a show-level model), and every one of them chose a listed value. None asks for a value the facets lack. The repeated pairs have near misses or rules: `planning` against `selection`, and the evidence order.
  - **Probe rounds 3-4**: every value has at least five items.
  - **Approval**: approved by Claude (G1). Jonathan chose to adopt and can veto any term, including the seven label choices.
- **Put into use** (step 11): recommending-research's `CLAUDE.md` now says to use the glossary's heading words, run `changes --since` at the start of a pass, and file a `clarify` or `change` issue for a term that is unclear or wrong (J32). Its design and topic docs are switched to the relabelled words in the same pass.
- `README.md`, `facets.md`, `scope.md`: status.

**Round 4 results updated with Codex (branch `claude/project-thread-118554`).** `rounds/round-4/results.md`: the openai judge and rater columns are added. Every outcome holds. `w13` is off the shortlist (two judges found it not faithful).

**Codex pass 2 and round 4 run (branch `claude/project-thread-118554`).** Jonathan asked to try Codex again and its limit had cleared: GPT-6.2-Astra (`codex exec`, effort high) wrote `probes/judgements/openai-2.csv` and `rounds/round-4/answers/openai.csv` with raw files, first run, no re-runs. It judged `w13` not faithful (says the passage does not mention students); its round-4 sorts put `v02` and `v04` on `small-study`. `results.md` not rescored.

**Round 4 scored: `small-study` filled (branch `claude/project-thread-118554`).** `rounds/round-4/results.md` **new**. `w09` and `w12` made the shortlist and landed on `small-study`, so it has 6 items. Codex was at its usage limit, but its answer cannot change any outcome that decides whether a value is filled. Every value now has five or more items, and stage 1 is ready for adoption.

**Judges pass 2 and round 4 run, two of three (branch `claude/project-thread-118554`).** Claude Opus 5.5 (`claude -p`) and Gemini 3.8 Flash (strata-models, paid key after the free key's 503; Antigravity still out of quota) judged w09, w12-w14 (`probes/judgements/<judge>-2.csv`) and sorted v01-v04 (`rounds/round-4/answers/`). Codex (GPT-6.2-Astra) did not run: the ChatGPT plan's usage limit is reached until 2026-12-03 08:09. Not yet scored.

**Round 3 scored; round 4 kit (branch `claude/project-thread-118554`).**
- `rounds/round-3/results.md` **new**. Nine drafts made the shortlist, and every shortlisted probe landed where it was written to. `records` is filled (8 across rounds 1-3). `small-study` has 4.
- `probes/revised.csv`, `probes/judge-prompt-2.md` and `probes/round-4-key.csv` **new**. Four drafts are fixed, for faithfulness to their passages.
- `rounds/round-4/` **new**: 4 items, with prompts at seeds 141-143.

**Probe judges and round 3 run (branch `claude/project-thread-118554`).** Jonathan said to continue. The three round-2 raters (Claude Opus 5.5 by `claude -p`, GPT-6.2-Astra by `codex exec`, Gemini 3.8 Flash through strata-models, Antigravity still out of quota) judged the 16 drafts (`probes/judgements/`) and sorted p01-p24 (`rounds/round-3/answers/`, `kappa.txt`); Gemini's round-3 run was repeated with a 64k token cap after the 32k one ran out. Not yet scored against the shortlist rule.

**Probe items and round 3 kit (branch `claude/project-thread-118554`).** Jonathan asked to continue to the probe round. The new files are:
- `probes/`: `quote.py`, `quoted.csv` (8 new items since `1b3f3bd`), `drafts.csv` (16 drafts for `records` and `small-study`, half near misses), `make_judge_prompt.py`, `judge-prompt.md`, `round-3-key.csv` and `README.md` (with the shortlist rule fixed in advance).
- `rounds/round-3/`: the 24 items shuffled as `p01`-`p24`, prompts (seeds 131-133) and `README.md`.

**Round 2 scored: J23 and T9 pass (branch `claude/project-thread-118554`).**
- `rounds/round-2/results.md` **new**: Fleiss' κ area 0.89, use 0.76, evidence 0.81; `h27` evidence Unsorted; across both rounds `records` (3) and `small-study` (2) are under five (M3).
- `rounds/round-2/name-test/results.md` **new**: 54 of 61 labels pass (89%).
- `glossary.md`: three round-1 relabels reverted, IDs kept: `governance` (from **compliance**), `uniform-random-slice` (from **measurement slice**), `confidence-weight` (from **evidence weight**). Breaking: none yet, since no repo uses these labels. `desirability-weight`'s near miss now names the confidence weight. A missing full stop in `small-study`'s near miss is fixed. `design/label-audit-2026-11-30.md` (from main) said the two relabels stay; a note there now points to round 2's reverts.

**Round 2 run and scored: J23 passes (branch `claude/project-thread-118554`).** On omarchy, kit `1868d58` (prompts regenerated byte-identical): `rounds/round-2/answers/{claude,openai,gemini}.csv` with raw files, 50 rows each, listed values only, no re-runs; `name-test/guesses-openai.md` and `guesses-gemini.md` (61 labels, not scored yet); `kappa.txt` **new**. Raters `claude-opus-5-5` (`claude -p`, effort high), `gpt-6.2-astra` (`codex exec`, effort high) and `gemini-3.8-flash` (thinking high) through strata-models, since Antigravity was still out of quota; the free key answered 503, so the paid key answered both Gemini calls ($0.14). Fleiss' κ area 0.89, use 0.76, evidence 0.81; openai-gemini 0.88, 0.72, 0.78; `h27` evidence is split.

**Round 2 kit (branch `claude/project-thread-118554`).** `rounds/round-2/` **new**: the held-out items `h01`-`h50`, `make_prompts.py` with round 1's rule fixes (order for "strongest", corrections, method without proof, media datasets), prompts with seeds 71-73, a fresh name test of all 61 labels, and the README with run and scoring steps.

**Round 1 results, name test, relabels and rule fixes (branch `claude/project-thread-118554`).**
- `rounds/round-1/results.md` **new**: J23 passes (Fleiss' κ area 0.95, use 0.78, evidence 0.81); `r01` area is Unsorted (split); seven values under five items (M3).
- `rounds/round-1/name-test/results.md` **new**: T9 46 of 61 (75%), below 80%.
- `glossary.md` relabels, IDs kept, old label kept as alias: `account` → **descriptive account**, `any` → **any use**, `confidence-weight` → **evidence weight**, `choice` → **person's choice**, `evidence-record` → **preference reading**, `governance` → **compliance**, `guardrail` → **guardrail metric**, `logging-policy` → **behaviour policy**, `media` → **media use**, `observation` → **raw event**, `presentation-mode` → **start mode**, `proposal` → **our proposal**, `select-mode` → **single pick**, `theory` → **formal argument**, `uniform-random-slice` → **measurement slice**. Breaking: none yet, since no repo uses these labels (recommending-research still uses the framework's words).
- `glossary.md` scope changes: `proposal` now covers corrections unless they quote a measured result, which matches the round's rule; before, its scope said the opposite. `account` covers a method or formula stated without proof or data. `media` excludes model comparisons on media datasets. New near misses on `theory` and `small-study`.
- `facets.md`: the `evidence` principle gives the order for "strongest"; the `use` principle says the evidence's origin does not decide the use.

**Round 1 scored: J23 passes (branch `claude/project-thread-118554`).** Antigravity's Gemini was out of quota, so Jonathan chose on 2026-11-30 to finish with a third rater through strata-models, the paid Gemini key last. Mistral Large 4 (NIM) failed all three calls; the rater is `gemini-3.8-flash` (thinking high) on the unchanged `prompt-gemini.md`, its free key busy so the paid key answered ($0.14, plus $0.34 for a cancelled `gemini-4-argon` call). `answers/gemini.csv`, `answers/gemini-raw.md`, `name-test/guesses-gemini.md`, `kappa.txt` **new**: Fleiss' κ area 0.95, use 0.78, evidence 0.81; openai-gemini 0.95, 0.72, 0.77. README: the route and result. Definitions unchanged; T9 not scored yet.

**Round 1 run, two of three raters (branch `claude/project-thread-118554`).** On omarchy, kit `79471b2` (prompts regenerated byte-identical): `answers/claude.csv` and `answers/openai.csv` with their raw files, 50 rows each, listed values only, no re-runs; `name-test/guesses-openai.md`. Antigravity (`gemini-4-carbon-high`) refused both the rating and the name-test run with `RESOURCE_EXHAUSTED (429): Individual quota reached`, reset in about 72 h, so `gemini.csv`, `guesses-gemini.md` and `kappa.txt` are not written yet.

**Facet set A chosen; first glossary (branch `claude/project-thread-118554`).** Jonathan chose set A (area, use, evidence) on 2026-11-30.
- `facets.md`: status chosen; Values lines in the spec's form.
- `glossary.md`: 20 `candidate` facet values and 41 `candidate` kernel terms answering competency questions 4-12; seven label choices listed for Jonathan's veto (J8), including `catalogue item`, `person` and `evidence record` to avoid clashes with `learning` and the repo's evidence rules. `check_domain.py`: 61 terms, only the three T3 plural checks, explained in the label choices.
- `map.md`: first mappings to `learning` and `voice`.
- `scope.md`: status.

**Review fixes (Codex on PR #48).** `sample.py`: round and held-out sets resized from 45 to 50, because M3 asks five per value of `area` (10 values); the redraw at the same commit added `r46`-`r50` and left every build, test and other round item unchanged. `samples.md`, `items-all.csv` regenerated. `map.md`: `catalogue-item` to `learning:item-template` is `narrowMatch`, not `broadMatch`.

**Step 5 facet test and round 1 kit (branch `claude/project-thread-118554`).**
- `facets.md`: step 5 results on `t01`-`t12`. Rename (G4): `public-data` to `offline-data`, because offline analysis of a platform's private logs had no value (`t11`).
- `glossary.md`: `offline-data` relabelled; scope notes on `selection` and `prediction` (a ranker's scoring model is `prediction`, `t07`).
- `rounds/round-1/` **new**: `items.csv` (50), `make_prompts.py`, three rater prompts, the 61-label name test, README.

## 2026-11-29

**Step 2 samples drawn and step 4 facet options (branch `claude/project-thread-118554`).** After the source writeups, topics and designs were written in recommending-research.
- `sample.py` **new**, adapted from `learning`: 527 items (94 sources, 433 findings) at recommending-research `1b3f3bd`; build 60, facet test 12, round 45, held-out 45. `samples.md` and `items-all.csv` **new**: the item text, copied by Jonathan's choice (2026-11-29).
- `facets.md` **new**: sets A (area, use, evidence), B (A plus stance) and C (area as framework sections), with build-sample counts; A recommended. Waiting for Jonathan's choice.
- `scope.md`: status.

**Start the domain: scope and a first harvest (branch `claude/project-thread-118554`).** Jonathan asked for
recommending-research to use this repo's process; the repo started the same day from his framework document.
- `scope.md` **new**: steps 0 and 1, three stages (kernel, elearning, media), 13 competency questions, out of
  scope, neighbours, ending conditions as `learning`.
- `harvest.md` **new**: counts from the framework document, 10 synonym sets, 11 homonyms (value, state, model,
  policy, evidence, item, domain, select, calibration, subject, feedback). Second pass over the source writeups to come.
- `glossary.md`, `requests.md`, `map.md` **new**: placeholders; `map.md` lists the clashes with `learning`,
  `voice` and `prompts` seen so far.
- Samples (step 2) wait for the source writeups, so items include sources and findings.
