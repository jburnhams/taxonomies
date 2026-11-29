# Learning taxonomy: changelog

## 2026-11-29

**Round 1 kit (branch `claude/project-thread-s4pqve`).** Jonathan confirmed item text may be copied into this public repo, as for voice.
- `rounds/round-1/` **new**: `README.md`, `items.csv` (the 45 round items), `make_prompts.py` and three rater prompts (values and definitions shuffled per rater, seeds 61-63), `name-test/prompt.md` (51 labels).
- `samples.md`: the item-text note records his choice.

**Facet set A chosen; glossary candidates (branch `claude/project-thread-s4pqve`).** Jonathan chose set A (area, subject, authority, population) on the decision card.
- `facets.md`: set A marked chosen.
- `glossary.md`: 24 `candidate` facet values and 27 `candidate` kernel terms (skill, curriculum objective, key stage, phonics phase, difficulty step, mastery learning, teaching for mastery, mastery threshold, learner state, ...); "mastery" alone gets no entry. `check_domain.py`: 51 terms, two T3 plural flags on mass nouns (`maths`, `early years`), noted for veto.
- `scope.md`: status.

**Start the domain: scope, samples, harvest and facet options (branch `claude/project-thread-s4pqve`).**
Jonathan asked for a taxonomy for learning-research built by this repo's process; the first research pass
(185 sources written up, 22 topics) gave the items.
- `scope.md` **new**: steps 0 and 1, stages, 13 competency questions, out of scope, neighbours.
- `sample.py` **new** (from `domains/voice/sample.py`), `items-all.csv` **new**, `samples.md` **new**: 162 items in
  four sets from learning-research `d6e1959`, seed 20261129; round and held-out sets 45 each (M3, after review).
- `harvest.md` **new**: counts, 10 synonym sets, 10 homonyms, vocabularies to reuse.
- `facets.md` **new**: set A (area, subject, authority, population) recommended, sets B and C, with build-sample
  counts from one sorter.
- `glossary.md`, `requests.md`, `map.md` **new**: skeletons; entries wait for the facet choice.
