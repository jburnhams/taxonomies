# World taxonomy: changelog

## 2026-12-29

**Stage 1 adopted** (branch `claude/project-thread-nqvozd`). Approved by Claude under spec G1; Jonathan can veto.

- **adopt**: all 82 entries `candidate` → `approved`; `scope.md` in use.
- `rounds/round-3/results.md` **new**, the evidence. T1-T6: no hard problem; `premises` and `contents` are plural in form only. T7: 0 of 64
  Unsorted, six or more for every level. T8: Fleiss' κ 0.96, 0.93, 1.00; OpenAI and Gemini 0.95, 0.90, 1.00. T9: 79 of 82 clear to two
  families. T10: below. T11: no unmarked synonym found; the missing level was found in round 2 and none in round 3. No facet
  or value changed after round 3.
- **Not done**: the outside matches of four terms have had one reader; the code has not been renamed.

**Round 2 agrees but finds a missing level, `sky`; round 3 prepared** (branch `claude/project-thread-nqvozd`).

- `glossary.md`: **add** `sky` (82 entries); **redefine** `typical-fact`, `building`; `land` is now called world surface.
- `facets.md`: `sky` added to `level`; a business takes the level of its premises; an outside definition is always a typical fact. Jonathan
  can veto the added value.
- `rounds/round-2/results.md`, `rounds/round-2-probes/results.md`, `rounds/round-3/` **new**.

**Round 1 written up, thirteen names replaced, outside matches read again** (branch `claude/project-thread-nqvozd`).

- `glossary.md`: **rename** (IDs kept) `land` → world surface, `passage` → access, `permitted-use` → possible use,
  `condition` → state, `any-aspect` → whole record, `world-fact` → fact of one world, `play-fact` → playthrough fact,
  `build-rule` → modelling rule, `world-instance` → individual thing, `crossing` → pedestrian crossing, `support` → support link,
  `attachment` → attachment link, `openness` → degree of opening. **Redefine** `identity`, `typical-fact`, `build-rule`,
  `condition`, `any-aspect`.
- `facets.md`: two rules made exact after round 1's splits; agreement figures.
- `rounds/round-1/results.md`, `name-test/scores.csv` **new**: 65 of 81 names clear to both readers (80% needed).
- `matches.sssom.tsv`: reconciled with two blind second readers: ten changed, two withdrawn, eight added
  (`second-reading/README.md` **new**).
- `probes/shortlist.md` **new**: 23 of 36 drafts pass. `rounds/round-2/`, `rounds/round-2-probes/` **new**: prompts for the next rounds.
- **T10**, competency questions, each answered from the glossary by ID:
  1. A `route` of `permitted-movement`s over `network-link`s for one `travel-mode`, from the `motorway` by a `slip-road` to the
     bakery's `stopping-place`. The way back is a second route, since a one-way link or `turn-restriction` holds in one direction.
  2. `containment`, step by step: fork, drawer (a `part` of its cabinet), cabinet, `room`, `building`.
  3. `contents` has three answers: known, known to be empty, unknown.
  4. `business` (keeps its identity when it moves), `premises` (the portion it occupies), `building` (the structure); `occupant` joins them.
  5. `road` (one name along its length), `street` (a road with buildings), `road-segment` (a stretch between junctions),
     `carriageway` (the strip driven on), `lane` (one line of vehicles).
  6. A `junction` joins the ways. A `bridge` has no join with what it passes over.
  7. `frontage` faces the street and proves no access. `entrance` says which street it opens onto. `stopping-place` is where the van waits.
  8. The size of the `opening`, then the piano's `footprint` and its `clearance`.
  9. `part` (goes with its object), `fixture` (stays put), `item` (can be carried off), `contents` (what items are while inside).
  10. `standing`: `typical-fact`, `world-fact`, `play-fact`.
  11. A `world-instance` keeps its ID. Its `pose`, `footprint` and `clearance` are measured again.
  12. `matches.sssom.tsv` for near meanings (none is exact) and `map.md` for words that only look the same.

**Facet set A chosen; round 1 and the name test prepared** (branch `claude/project-thread-nqvozd`). Jonathan chose
`level`, `aspect`, `standing`.

- Round 1 read by three families: Fleiss' κ 1.00 (`level`), 0.85 (`aspect`), 0.89 (`standing`); OpenAI read all 81 names.
- `probes/` **new**: 36 drafts for five thin values, and the judges' prompt. `rounds/round-1/relabel/` **new**: 23 candidate
  labels for the 12 names OpenAI did not read as meant. `second-reading/` **new**: a blind second reading of the outside matches.
- After CodeRabbit's review of PR 262: `b54` and `t02` are Unsorted, not `any-level`; `any-level` is a thing, like the rest of its
  facet; `containment` says which links a drawer has; `harvest.md` no longer says CityGML has no loose items; `count.py` reads a
  hyphenated query as a spaced one and counts "entities" and "people" (four counts corrected, no label changes), and both
  scripts read UTF-8.
- `facets.md`: status; sets B and C kept as the alternatives not taken.
- `rounds/round-1/` **new**: 50 unread items, one prompt per rater, and `name-test/` with the key ideas for all 81 terms,
  written before any reader saw a label.

**Stage 1 drafted** (branch `claude/project-thread-nqvozd`). Jonathan: "get the world terms right first, at every level".

- `scope.md`, `backlog.md` **new**: purpose, who keeps which facts, stages, 12 competency questions, ending conditions.
- `sample.py`, `market-world.json`, `standards.csv`, `items-all.csv`, `samples.md` **new**: 172 items from four pools.
- `count.py`, `harvest.md` **new**: 18 synonym sets and 10 words with two meanings.
- `facets.md`, `first-sort.csv` **new**: set A (level, aspect, standing) recommended, sets B and C; bare-facet test on 12 items.
- `glossary.md` **new**: 81 entries, all `candidate`.
- `matches.sssom.tsv`, `map.md` **new**: first pass by one reader; 29 terms near an outside one, 5 with none found, 47 not looked up.

**Not done**: the choice of facets (Jonathan's), rounds by three model families, name tests, a second reader of the matches,
probe items for `play-fact`, `condition` and `permitted-use`.
