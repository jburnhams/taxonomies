# Recommending taxonomy: changelog

## 2026-11-30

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
