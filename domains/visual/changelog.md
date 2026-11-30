# Visual taxonomy: changelog

## 2026-11-30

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
