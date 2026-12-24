# Pictures taxonomy: changelog

## 2026-12-24 (key pictures)

**A list of key things to have a picture of** (branch `claude/key-pictures`). **add**, nothing breaking.
Asked (Jonathan): strata-taxonomy should expose a list of key nouns for pictures, so each app can check it has them.
[`wordlists/key-pictures.csv`](./wordlists/key-pictures.csv) (**new**) holds 415 words: every word of learning's
`picture-words.csv` and a hand-picked set of concrete children's words (body, people, home, outdoors, animals, food,
clothes, things). `picture_ref` is the catalogue row
chosen to show the word, blank where none is chosen. It differs from `picture-words.csv` for ten words that have a
catalogue row of their own name (flower, chicken, tree, leaf, moon, shirt, clock, map, bridge, aeroplane).
All `candidate`: the choice was one model's, with no round. Served as `/api/v1/lists/key-pictures`. Proposed by: Claude.

## 2026-12-24 (things with a 3D model)

**51 concepts added (`922`-`972`) and a list of other names** (branch `claude/project-thread-iesqfr`). **add**, nothing breaking.
They are what strata-threedee's first 112 models show and the catalogue lacked; none has a picture yet. Subject groups were
given by one model, with no round. A kind that differs only in form (oval rug, long table) is threedee's own variant and has
no row. [`wordlists/other-names.csv`](./wordlists/other-names.csv) (**new**) holds everyday words for a concept under another
name; the `aliases` column stays an emoji's search keywords, which do not name it. Proposed by: Claude.

## 2026-12-24 (link)

**`link` is a loop of a chain, not a ring** (T4): `ring` here is the jewellery worn on a finger. **redefine** (clarified), nothing breaking. Proposed by: Claude. Approved by: Claude (J8).

## 2026-12-23 (container)

**New variant facet `container`: one concept milk, in a glass, a carton or a bottle** (branch `claude/milk-container`), proposed by Jonathan. No id or name changes, but a reader of headings sees a new word: `glass of milk` has the heading and plural `milk` (they were `glass of milk` and `glasses of milk`), `carton of milk` belongs to it, and `fizzy drink` lists a cup and a glass. No rounds have been run.

## 2026-12-23 (the values wanted for each concept)

**`facets` in `concepts.csv` now lists the values, not only the facet** (branch `claude/variant-values`): `cut: whole sliced`. Breaking only for a reader of that column, which was added today and has none. Etch can then tell a missing variant from one that makes no sense, such as a spouting door. `whale`, `ticket`, `pushpin` and `fog` have the variant `plain`.

## 2026-12-23 (variant facets)

**One concept for two pictures of one thing, with the ways they differ as variant facets** (branch `claude/picture-variants`), proposed and agreed by Jonathan. Nothing breaking: rows, ids and names stay.
- `facets.md`: Set C, eight variant facets (`orientation`, `view`, `part`, `character`, `state`, `cut`, `amount`, `form`), untested. `cut` is from Jonathan's example of ham, whole or sliced; `amount` separates a picture of one cherry from a picture of a pair. Each row's `variant` describes its own catalogue picture, so `cherry` is `pair` too.
- `concepts.csv`: new columns `variant_of`, `variant` and `facets`, filled for 37 rows that belong to another concept. `vertical traffic light` has the heading `traffic light`.
- Not done: rounds on the eight facets, and a glossary entry for each value.

## 2026-12-21 (phase 5C: 17 early-learning concepts and prefixed maps)

**Closed the 17 missing early-learning concepts for `picture-words.csv` and registered Flashtap's two prefixed interactive maps (branch `claude/pictures-missing-17-and-maps`).** Nothing breaking.
- `concepts.csv`: appended rows `903`-`919` (11 coloured shapes, `keycap 10`, `tooth`, `thumbs up`, `woman`, `man`, `boy`) with `subject_group=unsorted` and `flashtap_category` matching `strata-etch`'s `missing-word-concepts.json` seed (`shapes`, `symbols`, `body`, `gestures`, `people`); appended rows `920` (`map:uk`, `subject_group=place`, alias `map:uk-countries`) and `921` (`map:world`, `subject_group=place`, alias `map:world-continents`, distinct from flat illustration `world map` at row `902`). Existing rows `1`-`902` unchanged (`concepts.csv` CRLF preserved).
- `facets.md`: recorded the 17 `unsorted` additions under `Unsorted` (S6, awaiting a future facet round) and noted `map:uk` and `map:world` under `place`.
- `scope.md`: documented the 921-row `concepts.csv` count and the prefixed map names (`map:uk` / `map:uk-countries`, `map:world` / `map:world-continents`).

## 2026-12-20 (learning architecture phase 1)

**Diagrams, maps and cross-links to `learning` (branch `claude/learning-architecture-phase1`).** Implements the agreed Etch ownership contract (`docs` repo `tech/code/learning-architecture/`). Nothing breaking.
- `scope.md`: noted that Etch owns all non-parametric pictures, using plain descriptive names for illustrations and explicit prefixes (`map:`, `diagram:`, reserved `scene:`) for complex spec-backed assets.
- `glossary.md`: appended `candidate` terms `picture-spec` and `picture-region` at the end of the file (clean rebase over `origin/pictures-first-round`).
- `map.md`: added `relatedMatch` links to `learning:representation`, `learning:parametric-manipulative`, `learning:diagram-brief` and `learning:word-list`.
- Review fixes (PR #202): added `## Diagram and map assets (2026-12-20)` heading before `picture-spec` in `glossary.md` and updated the candidate count from 16 to 18; narrowed `picture`'s exclusion to data-driven charts/maps/widgets so spec-backed `map:` and `diagram:` assets are consistently inside scope; added `learning` to `map.md`'s summary line.

## 2026-12-20 (stage 2, round 2)

**`household-office` and `play-celebration` split, on Jonathan's request ("household is different from office, and toys are very different from medals")** (branch `pictures-first-round`).
- `facets.md`: sixteen values. **Split**: `household-office` into `home`, `office`, `money`; `play-celebration` into `sport`, `toy-game`, `award`, `party-festival`. `made-thing` added as the parent of nine of them so the top level stays within spec T6 (about a dozen).
- `glossary.md`: the two entries removed, seven added plus `made-thing`; `home` and `office` relabelled **`household item`** and **`office item`** (ids stay, spec G4) after both fresh readers read the bare labels as a dwelling and a workplace and read the new ones clearly. References in other entries updated.
- `concepts.csv`: 207 concepts relabelled (two families agreed on 188, the drafting agent decided 19).
- Round `stage2-round-2`: Fleiss' kappa 0.92 on 96 fresh names across three families (T7 and T8 pass); T9 clear 14/14 for the labels in use. Gemini ran on the paid key (one call, allowed by Jonathan).
- `tools/check_round.py`: `Unsorted` is accepted as an answer (S6) instead of an error; one test added.
- Review fixes (strata-agent, 2026-12-21): the `home`, `clothing` and `sky-weather` scopes now say what the data does with umbrellas (`clothing`, an umbrella on the ground `home`, rain drops `sky-weather`); this edits Scope text the round-2 raters saw, so those three entries are **revised after their test** and want a retest before approval. `fuel pump` and the two traffic lights moved from `vehicle` to `place` to match the published definition. `same_as_ids` is now symmetric. Round 1's report records that its gold labels came from the drafters, that the drafters used looser descriptions, and that draft transcripts are not committed; `rounds/README.md` says the scripts are a record, not a pipeline.
- Not done: T10 and T11; an agreement test of `made-thing`.

## 2026-12-20 (stage 2, round 1)

**The subject groups split from five to eleven, all 902 concepts labelled, 24 more multi-sense names recorded** (branch `pictures-first-round`; Etch had just imported flashtap's 902 pictures on omarchy).
- `facets.md`: `subject-group` Set B (eleven values) replaces Set A (flashtap's five, kept as the record of where they came from). **Split**: `living-thing` into `animal`, `plant` and part of `sky-weather`; `travel` into `place`, `vehicle`, `sky-weather` and `time`; `object` into `tool-device`, `household-office`, `clothing`; `activity` into `play-celebration` (with some `object`). `food` kept.
- `glossary.md`: the four retired value entries removed, ten new value entries, 24 new multi-sense concept entries (`joker`, `kite`, `cricket`, `ram`, `turkey`, `wing`, `cookie`, `flute`, `glasses`, `key`, `keyboard`, `musical-keyboard`, `link`, `pen`, `pick`, `present`, `ruler`, `shower`, `sponge`, `window`, `bridge`, `desert`, `fire`, `star`). All `candidate`.
- `concepts.csv` **new**: all 902 concepts with their Etch heading (qualified where a name has two senses, e.g. `bat (animal)`), plural, subject group, flashtap's tags as aliases and near-duplicate pairs (not merged). `concepts-snapshot.csv` is what Etch held.
- Round `stage2-round-1`: kappa 0.94 on 66 fresh names across three families, T9 clear 18/22; `household-office` and `play-celebration` are `rename-recommended` (spec G4: Jonathan chooses, after a retest).
- Not done: T10 and T11, a retest of the two labels, the 61 names only one family flagged as ambiguous, whether near-duplicate pairs are one concept. The competency questions 1 and 4 are now answerable from `facets.md` and the glossary (T10 still waits for a full check).

## 2026-12-20

**Domain started: scope, one facet and a first batch of 16 candidate entries (branch `claude/project-thread-88mw7a`).** Jonathan chose to start a `pictures` domain (Etch design Q4: a scope note and a first batch seeded from flashtap's words).
- `scope.md`, `facets.md`, `glossary.md`, `map.md`, `requests.md`, `changelog.md` **new**. `map.md` links `picture` to `visual:capture` and `look` to `ux:theme` (relatedMatch); `facets.md` records Kind, Order, Unsorted and Agreement; `scope.md` Status is `draft` (spec §2), after the automated review.
- `glossary.md`: 5 core terms (`picture`, `concept`, `look`, `audience`, `subject-group`), 5 subject-group values taken from flashtap's catalogue, 6 concepts with more than one sense (`bat`, `mouse`, `computer-mouse`, `seal`, `ring`, `bank`). All `candidate`.
- `facets.md`: one proposed facet, `subject-group`, the catalogue's five groups renamed; not found by a sorter and not chosen by Jonathan yet.
- Not done: no sample, rounds or name test; the 902 concept entries; a finer subject-group set (`travel` mixes places, vehicles and weather, as Noto does).
- Competency questions: not yet answered from the files (T10 waits for a round).
