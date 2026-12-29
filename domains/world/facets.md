# World taxonomy: facets

**In one line**: three sorting questions for every fact about a game world (how big is the thing, what does the fact say
about it, and where does it hold), chosen as set A, with the two alternatives kept.

**In plain words**: take "fork 7841 is in the cutlery drawer". It is about an *item*, it says where it is (*placement*),
and it holds in this one world as released (a *fact of one world*). Together the answers say who should store it and which
question it helps with: driving directions need `network` and `passage`, "which drawer?" needs `item` and `placement`.

**Status**: set A chosen by Jonathan 2026-12-29 (process steps 4 and 5). Sets B and C are kept below as the alternatives
he did not take. Agreement is tested in [`rounds/`](./rounds/).

## How these were found

- **Compared unlike items** in the [build sample](./samples.md): a banned turn (`b01`), a loaf on a counter (`b41`), a
  house on its plot (`b60`), a typical bear (`b56`) and a packing algorithm (`b58`). They differ in size, in what is said,
  and in whether they are true of a kind, of one thing or of our software.
- **From the competency questions**: questions 1, 2, 7 and 8 need `level` and `aspect`; question 10 is `standing`.
- **From Jonathan's split** of who keeps what (scope.md): `standing` separates them.

## Set A (chosen): level, aspect, standing

One sorter put 59 of the 60 build items into it and left one unsorted ([`first-sort.csv`](./first-sort.csv)). Counts in brackets.

### Level (`level`)

- **Question**: what is it about, by size?
- **Principle**: the smallest thing the statement is about. A part takes the level of its whole, and a boundary the level of what it bounds. A business or household takes the level of its premises, `building`.
- **Kind**: thing
- **Values**: `sky`, `land`, `network`, `building`, `room`, `fixture`, `item`, `being`, `any-level`
- **Order**: large to small, then beings, then what has no size
- **Value notes**:
  - `sky` (0): sun, clouds, weather. Added after round 2.
  - `land` (10): ground, water, plots, districts.
  - `network` (11): roads, paths, junctions, rules of travel.
  - `building` (10): buildings, premises, storeys, walls, doorways.
  - `room` (3): the spaces inside.
  - `fixture` (4): what stays put, indoors or in the street, with its drawers and doors.
  - `item` (7): what can be carried off, vehicles included.
  - `being` (5): people and animals.
  - `any-level` (9): frames, IDs, links in general.
- **Unsorted**: `b54` (a shadow). `t02` (a planet) was, until `sky` was added. Both are typical facts of picture words that no world of ours holds. Neither holds at several levels, so neither is `any-level` (corrected 2026-12-29).
- **Agreement**: round 1: Fleiss' κ 1.00, all 50 items unanimous. Round 2: 0.94. `sky` added after it. Round 3: 0.96 ([results](./rounds/round-1/results.md))

### Aspect (`aspect`)

- **Question**: what does it say about it?
- **Principle**: what you would know after reading it. If it says several things, the first one named. A record that first says what a thing is ("Ada's kitchen is a room 3 by 4 m") is `identity`. A definition of a link or rule takes the aspect that the link or rule records; a definition of a thing is `identity`.
- **Kind**: property
- **Values**: `identity`, `form`, `placement`, `passage`, `permitted-use`, `condition`, `any-aspect`
- **Order**: what it is, where it is, what can be done, what changes
- **Value notes**:
  - `identity` (12): what it is and what it is called.
  - `form` (27): shape, size, parts, material.
  - `placement` (11): where it is, in or on or beside what.
  - `passage` (8): who can get through or along, and to where.
  - `permitted-use` (1): what can be done with it or at it.
  - `condition` (0): the state it is in.
  - `any-aspect` (1): the whole thing at once.
- **Unsorted**: none
- **Agreement**: round 1: Fleiss' κ 0.85; OpenAI and Gemini 0.91. `identity` clarified after it. Round 2: 0.94. Round 3: 0.93 ([results](./rounds/round-1/results.md))

### Standing (`standing`)

- **Question**: where does it hold?
- **Principle**: how far you could go and still find it true: every thing of the kind, one world, one playthrough. A definition in an outside standard is a typical fact, however technical. A statement about our own records, files or software is a `build-rule`.
- **Kind**: property
- **Values**: `typical-fact`, `world-fact`, `play-fact`, `build-rule`
- **Order**: widest to narrowest, then how it is made
- **Value notes**:
  - `typical-fact` (33): kept with concepts in strata-taxonomy.
  - `world-fact` (15): kept with the world in strata-taxonomy.
  - `play-fact` (0): kept by strata-game.
  - `build-rule` (12): kept in code and design docs.
- **Unsorted**: none
- **Agreement**: round 1: Fleiss' κ 0.89; OpenAI and Gemini 0.87. Definitions of words clarified after it. Round 2: 0.84; OpenAI and Gemini 0.76. Clarified again. Round 3: 1.00 ([results](./rounds/round-1/results.md))

### Checks

- **Independence**: the 60 items fall in 31 different combinations, so no facet repeats another.
- **Thin values**: `play-fact`, `condition` and `permitted-use` have none or one. They stay because Jonathan's split and
  question 3 need them, and they get probe items (M9). If the raters cannot tell `condition` from `permitted-use`, merge them.
- **Hesitations**: 9 of 60 build items, noted in `first-sort.csv`. Most are records that say several things at once, which the
  first-named rule settles. `form` is large because typical sizes are a quarter of the draw.

### Step 5: bare-facet test (12 items, 2026-12-29)

The drafter sorted `t01`-`t12` from the names and notes alone. Eleven took a value of each facet, one has no level, and three made the sorter hesitate:

- `t01` (add a second shop): finding premises you can reach is `passage`, and that nothing else moves is `placement`. First named decides.
- `t02` (a planet): no level fits; see Unsorted.
- `t06` ("What can I take out?" of a drawer): a question asked of any drawer, so `typical-fact`.

This is one reader who also wrote the notes, so it shows that the facets can be applied and nothing about agreement.

## Set B: space or thing, link, standing

- **Sort**: a space you can be in, a solid thing that fills space, or a link between two of them. This is CityGML's and
  BOT's division, and maps to them most closely.
- **Link**: contains, stands on, touches, leads to, is part of, belongs to.
- **Standing**: as set A.
- **For**: the nearest to a data model, and easy to export. **Against**: it loses the large-to-small order Jonathan asked
  for, and a sorter must decide whether a doorway or a road is a space or a thing, on which the standards themselves differ.

## Set C: layer, source

- **Layer**: the six layers of our `TownDocument` (terrain, network, lots, placed things, named places, environment).
- **Source**: fixed by hand, generated, or typical.
- **For**: matches today's code. **Against**: it stops at the front door, so rooms, drawers and forks have no layer, and the
  source of a fact changes when a generated shop is fixed by hand.
