# World taxonomy: scope

**In one line**: the vocabulary for describing a made-up world that games are played in, at every size from a motorway to
a fork in a drawer: what is there, where it is, how you get to it and what can change.

**In plain words**: three codebases already describe Market World and StrataVille, and they use many words for one thing
(lot, plot, parcel; prop, furniture, fixture; portal, doorway, door; instance, entity, item) and one word for several
("place" is a location, a verb and a group of pictures; "unit" is a flat, a measure and a wall cupboard; "layout" is a
town plan and a screen). This folder fixes one word per idea, so that the data in strata-taxonomy, the OpenUSD world built
from it in strata-game, and a question such as "how do I drive to the bakery?" all mean the same things.

Built with the method in [`design/process.md`](../../design/process.md) (version 1) and
[`design/spec.md`](../../design/spec.md), with the proposed changes of [`design/method-v1.1.md`](../../design/method-v1.1.md)
(M1 to M10), as `visual` is.

- **Context**: the worlds of [`strata-game`](https://github.com/jburnhams/strata-game) (Market World, then StrataVille), the
  world records of [`strata-taxonomy`](https://github.com/jburnhams/strata-taxonomy) and the shared town, floor plan and
  placement code of [`strata-python`](https://github.com/jburnhams/strata-python). Short context name: `world`.
- **Purpose**: to say what a game world contains and how its parts are linked, so that it can be stored once, asked
  questions and built.
- **Readers**, in priority order: Jonathan; the agents that write those repositories; anyone writing a town by hand.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; he reviews
  [`changelog.md`](./changelog.md) and can veto (J8, spec G1).
- **Status**: started 2026-12-29. Steps 0 to 5 are drafted ([samples](./samples.md), [harvest](./harvest.md),
  [facets](./facets.md)), and step 6 has a first draft ([glossary](./glossary.md), every entry `candidate`). Jonathan has
  not yet chosen the facet set, and no rater round or name test has been run. Do not rename code to these words yet.

## Where each kind of fact is kept

Jonathan, 2026-12-29:

| What | Where |
|---|---|
| The words: kinds of record, links and rules | this folder |
| Everyday kinds (bakery, fork) with typical sizes and parts | strata-taxonomy, as concepts |
| One world's logical layout and exact dimensions | strata-taxonomy, as data |
| The built OpenUSD world, and what changes in play | strata-game |

A game world is fictional, so its facts are kept apart from facts about the real one: strata-taxonomy never answers "how
many forks are in a drawer?" from Market World.

## Stages (M1)

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel, every level | the words needed from motorway to drawer, and the questions that sort every fact | drafted |
| 2. Roads in depth | signals, signs, lane types, parking, priority, public transport, rail and water | not started |
| 3. Buildings in depth | roofs, services, stairs and lifts, gardens and yards, furnishing a room from a template | not started |
| 4. Time and people | opening hours, timetables, residents' days, events, weather | not started |

Later stages start when a game needs them. Words they will need wait in [`backlog.md`](./backlog.md).

## Competency questions (stage 1)

Answered from `facets.md` and `glossary.md` alone (T10).

1. Can a van get from the motorway to the bakery, and can it come back the same way?
2. Which drawer holds this fork, in which room of which house?
3. Is the drawer empty, or has nobody recorded what is in it?
4. What is the difference between a business, its premises and the building?
5. What is the difference between a road, a street, a road segment, a carriageway and a lane?
6. When two lines cross on the map, how do we know whether you can turn from one to the other?
7. Which door faces the street, which is for deliveries, and where may a van stop for each?
8. Will the piano fit through the doorway and stand in the room with space to play it?
9. What is the difference between a part, a fixture, an item and contents?
10. Which facts are true of every drawer, which of this drawer, and which only since the player opened it?
11. If a cabinet is swapped or a building moves, what keeps its identity and what is measured again?
12. Which words here mean the same as an outside standard's, and which only look the same?

## Out of scope

- **Everyday kinds of thing** and their sizes, parts and pictures: strata-taxonomy's concepts and `pictures`.
- **Rendering and file formats** (prim, payload, mesh, level of detail): OpenUSD's and glTF's own words.
- **Game rules, levels and scores**, and a learner's progress: strata-game and `learning`.
- **Real places** (countries, capitals): [`data/places/`](../../data/places/README.md).
- **Screen layout**: `ux`. **Sounds**: `sounds`.
- **Standards' identifiers** keep their spelling; [`matches.sssom.tsv`](./matches.sssom.tsv) links to them.

## Neighbours

`pictures` (concept, model, look), `sounds`, `learning` (position words, capacity, item), `ux` (layout),
`taxonomies` (concept, building). Shared words are listed in [`map.md`](./map.md).

## Ending conditions (each stage)

As `visual` (J23 and method v1.1), on the same round: T1-T6 clean; T7 on a fresh sample of at least five per value of the
largest facet, with at most 3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on every facet across three raters from three model
families, and Cohen's κ ≥ 0.6 between the two that are not Claude; T9 at least 80% of preferred labels guessed right; T10
every competency question answered in `changelog.md`; T11 no unmarked synonym or missing facet; no facet added, split or
merged in the last round.
