# Pictures taxonomy: scope

**In one line**: the vocabulary for `jburnhams/strata-etch` (the service that owns, serves and finds the pictures the strata apps show): the words of its design, and the names of what a picture shows, built in stages starting from flashtap's 902 pictures.

**In plain words**: Etch is asked for a picture by name ("cat", "bat"). A name can mean two things, two names can mean one, and a model that draws or matches pictures needs to know which. This folder fixes one word per idea and keeps the list of concepts those names resolve to, so Etch never invents a heading word: an unknown name becomes a `term-request` here (Etch design §3 decision 4, §6).

- **Context**: [`jburnhams/strata-etch`](https://github.com/jburnhams/strata-etch) (`docs/design.md`; short context name: `pictures`) and the catalogue in [`jburnhams/flashtap`](https://github.com/jburnhams/flashtap) (`src/flashtap/pictures/catalogue.json`).
- **Purpose**: to name the concepts pictures show once, so a request resolves to one concept, and to sort them by the question Etch asks of every concept.
- **Readers**, in priority order: Jonathan; then the agents that build Etch and the apps that ask it for pictures. Where they conflict, Jonathan's reading wins.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; Jonathan reviews [`changelog.md`](./changelog.md) and can veto (J8, spec G1).
- **Status**: `draft`, 2026-12-20 (stage 1 started on Jonathan's choice, Etch design Q4). Nothing is `approved`. Stage 2 ran on 2026-12-20: round 1 ([results](./rounds/stage2-round-1/results.md)) made eleven `subject-group` values (kappa 0.94, three families); round 2 ([results](./rounds/stage2-round-2/results.md)) split two of them on Jonathan's request into sixteen (kappa 0.92, three families).

## Stages (proposal M1)

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel | the design's own words (picture, concept, look, audience, subject group), the five subject groups of the catalogue, and the concepts whose names have more than one sense | started 2026-12-20 (first batch, 16 entries) |
| 2. Concepts | a heading word, plural and aliases for each of the 902 catalogue pictures, and a finer subject-group set | rounds 1 and 2 done 2026-12-20: finer set (16 values) and a group, heading and aliases for all 902 in [`concepts.csv`](./concepts.csv); `home` and `office` relabelled after a name test; Jonathan's choice between old and new labels (G4) and T10/T11 remain; no approvals |
| 3. Requests | names callers ask for that no concept covers, answered through `term-request` issues | not started (needs Etch serving) |

## Why not all 902 now

The method wants a sample, a facet chosen by Jonathan and rounds with independent raters before entries are approved. The catalogue names are already unique in English (`bat` is the animal, `computer mouse` is the device), so most concepts need no decision. The first batch is therefore the words the design uses and the names that clearly need one.

## Illustrations, diagrams and maps

Etch owns **all non-parametric pictures** across apps: concept illustrations use plain descriptive names (`cow`, `bat (animal)`), while complex spec-backed assets carry an explicit prefix (`map:uk`, `map:world`, `diagram:plant-parts`, and reserved `scene:...`) because they carry a structured `picture-spec` and optional normalised `picture-region` hit-areas beyond a single noun. Dynamic widgets drawn from numeric or state parameters live in `strata-react` (`learning:parametric-manipulative`), not here.

Current `concepts.csv` holds **972 rows**: the 902 original Flashtap catalogue pictures (`1`-`902`), the 17 early-learning concepts needed to close `domains/learning/wordlists/picture-words.csv` (`903`-`919`, `subject_group=unsorted` pending a future facet round), and the two prefixed interactive maps Flashtap references (`920` `map:uk` with alias `map:uk-countries`; `921` `map:world` with alias `map:world-continents`, kept distinct from the flat `world map` illustration at row `902`), and 51 things that strata-threedee has a 3D model of (`922`-`972`, no picture yet). Other everyday words for these are in [`wordlists/other-names.csv`](./wordlists/other-names.csv). American words among the names are listed with the British one in [`wordlists/american-words.csv`](./wordlists/american-words.csv); an app for British learners shows the British word.

## Key concepts: what a library should cover

[`wordlists/key-concepts.csv`](./wordlists/key-concepts.csv) lists the things, places, people, actions and describing words
that every picture or model library should be able to show, so that each app can check itself for gaps. It says what is
wanted, never what an app has. `group` is there to filter by (a 3D library has no use for `actions`; it is not a facet and has had no round).
`level` is how common the word is in children's books and television: 1 first, 3 last. Each word's meaning is in
[`data/meanings/`](../../data/meanings/README.md). An app has a concept when one of its own has the same meaning, whatever it is called.

## Competency questions (stage 1)

1. Which broad kind of thing does a concept show: a living thing, a food, a place or vehicle, an object or an activity?
2. What is the difference between a picture, a concept and a look?
3. What is the difference between a look and an audience?
4. When a name has two senses (bat, mouse, seal), which concept does a request mean, and what are the others called?
5. Which words mean the same as a `visual`, `learning` or `ux` term, and which only look the same (a look against a `ux` theme; a `capture` in `visual` against a picture here)?

## Out of scope

- **Which picture a lesson or round needs**: the calling app (Etch design §1).
- **Model and drawing words** (embedding, judge, brief): `agents`.
- **Interface design** of Etch's screens: `ux`.
- **Photographs and image processing**: `visual`.

## Neighbours

- **visual**: `capture`, image, generation; a picture here is a drawing, not a capture.
- **learning**: Flashtap's skills and words; the words packs name the things a picture shows.
- **ux**: theme, palette; a look is the pictures' counterpart of a theme.
- **agents**: the diagram task that draws a picture from a brief.

## Ending conditions (each stage)

As `learning`, `recommending` and `visual` (J23 and method v1.1): T1-T6 clean; T7 on a fresh sample of five per value of the largest facet with at most 3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on every facet across three raters from three model families; T9 at least 80% of preferred labels guessed right; T10 every competency question answered in `changelog.md`; T11 no unmarked synonym or missing facet; no facet added, split or merged in the last round.
