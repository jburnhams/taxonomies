# Pictures taxonomy: facets

**In one line**: one sorting question for every concept, which broad kind of thing the picture shows (`subject-group`), now with sixteen values after stage 2 split flashtap's five.

**In plain words**: a facet is a question you can ask of any concept with a short list of answers. Etch needs this one to choose a look's drawing guidelines (an animal and a tool need different ones) and to see which kinds of picture are asked for most. The audience and look are not facets of a concept (a look is how a picture is drawn, not what it shows).

**Status**: proposed 2026-12-20, set B (sixteen values) tested by three raters in two rounds; not yet chosen by Jonathan (process step 4 is his). Each value has a `candidate` entry in [`glossary.md`](./glossary.md).

## How these were found

- **Set A (superseded 2026-12-20)**: the `category` field of flashtap's `catalogue.json`, five values over 902 pictures, which is the Noto emoji set's own grouping (`living-thing`, `food`, `travel`, `object`, `activity`). Known weakness: `travel` mixed places, vehicles, weather and sky, and `object` mixed tools, clothes and furniture.
- **Set B (proposed)**: round 1 made eleven values; round 2 (Jonathan: home is not office, toys are not medals) split `household-office` into `home`, `office` and `money`, and `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`. The split that weakness called for, found by two drafting families (Claude and Gemini) labelling all 902 names against the eleven definitions: they agreed on 864 of 902 (96%); the drafting agent decided the other 38 (`rounds/stage2-round-1/build.py`). A fresh sample of 66 names (six per value) was then labelled by three model families with Fleiss' kappa 0.94 (`rounds/stage2-round-1/results.md`).

## Set B (proposed): subject-group

### Subject group (`subject-group`)

- **Question**: which broad kind of thing does the picture show?
- **Principle**: the thing the picture is of, not what it is used for in a lesson.
- **Kind**: property
- **Values**: `animal`, `plant`, `sky-weather`, `food`, `place`, `vehicle`, `made-thing` (`clothing`, `tool-device`, `home`, `office`, `money`, `sport`, `toy-game`, `award`, `party-festival`), `time`. Raters and the concepts file use the sixteen leaves; `made-thing` is only their parent, which keeps the top level at eight (spec T6).
- **Order**: from the living world outward to the made world: animals, plants, the sky, what is eaten, where people go, how they travel, what they wear, what they use, what is in a home or office, what they play and celebrate with, and the hours of the day. It is not the catalogue's order or the count order.
- **Unsorted**: 17 early-learning concepts added 2026-12-21 (`concepts.csv` rows `903`-`919`: 11 coloured `shapes`, `keycap 10` in `symbols`, `tooth` in `body`, `thumbs up` in `gestures`, and `woman`/`man`/`boy` in `people`), which fall outside round 2's sixteen values and wait for a future facet round (S6). Round 2 also had three Unsorted answers, all OpenAI's (`bone`, `brick`, `coffin`); those items are sorted by the majority and listed in `rounds/stage2-round-2/results.md`.
- **Agreement**: round 1 (eleven values): Fleiss' kappa 0.94 across three families on 66 fresh items; round 2 (sixteen values, `rounds/stage2-round-2`): Fleiss' kappa 0.92 across three families on 96 fresh items, 3 Unsorted (T7 and T8 pass). T10 and T11 are not run.
- **Value notes** (counts over the 902 round-2 catalogue pictures; excludes the 17 `unsorted` additions and the 2 prefixed maps in `place`): `animal` (135), `plant` (33), `sky-weather` (60), `food` (139), `place` (60), `vehicle` (64), `clothing` (54), `tool-device` (127), `home` (40), `office` (61), `money` (9), `sport` (29), `toy-game` (27), `award` (10), `party-festival` (26), `time` (28). Prefixed interactive maps `map:uk` and `map:world` (`concepts.csv` rows `920`-`921`) sit in `place`.
- **Known weak edge**: `tool-device` against `home` and `office` (rulers, toolboxes, videocassettes), and `sport` against `toy-game` (a flying disc, a sled).

## Set C (adopted 2026-12-23): variant facets

Jonathan (2026-12-23): two pictures of one thing should not be two concepts; the taxonomy could hold the ways they differ, such as orientation, and Etch could have a picture for each. A **variant facet** is asked of a picture, not of a concept: its answer never makes a new concept. The facets below come from the 902 names; Jonathan agreed to them on 2026-12-23, adding `cut` himself. No rounds have been run.

| Facet | Question | Values |
|---|---|---|
| `orientation` | which way does the thing lie? | `vertical`, `horizontal` |
| `view` | from which side is it seen? | `side-view`, `front-view` |
| `part` | how much of the animal is shown? | `whole`, `face` |
| `character` | has a thing without a face been given one? | `plain`, `with-face` |
| `state` | what is it doing, or how is it set? | `plain`, `open`, `closed`, `spouting` |
| `cut` | is the food whole or cut up? | `whole`, `sliced` |
| `amount` | how many are shown? | `one`, `pair`, `bunch` |
| `container` | what is the drink in? | `glass`, `carton`, `bottle`, `cup` |
| `form` | which make of it, or in what setting? | `plain`, `admission`, `round`, `with-bridge` |

- **Test**: a person would call both pictures by the same plain word (a traffic light either way up). If they would use another word, it is another concept (a chair and an armchair; a keyboard and a musical keyboard).
- **In `concepts.csv`**: `variant_of` is the id of the concept a row belongs to, and `variant` the value its picture has; `variant_of` with no `variant` is only another name (airplane). `facets` on a concept's own row names the variant facet asked of it and the values wanted, as in `cut: whole sliced` (a second facet would follow a `;`). The first value is the row's own `variant` and the one a plain request means. A listed value with no picture is a known gap, not an error. Rows and ids stay, and every old name stays a name of the concept.
- **Counts**: 5 other names, 33 variants over 8 facets (`cut` has no row of its own yet). 15 of the 33 were not in `same_as_ids`: asking the facet question of every name found them (`horse face`, `oncoming bus`, `open door`).
- **One name, two pictures**: a concept can need a facet though no second row exists. Etch has two pictures named ham: the Lucide icon is a whole ham, the one drawn for Etch is slices (Jonathan, 2026-12-23), so `ham` has the facet `cut`. Its `variant` here is that of the catalogue picture. Such cases show only in the pictures, never in the names.
- **`variant` records the picture, not the word** (one exception, `carton of milk`, under `container`): the catalogue pictures of `cherry` and `grape` already show a pair and a bunch, so those rows say `pair` and `bunch` like `cherries` and `grapes`. A picture of one cherry is tagged `one` in Etch.
- **`container` is asked of a drink, not of the container** (Jonathan, 2026-12-23): milk is one concept in a glass, a carton or a bottle. A picture of the container itself (`beer mug`, `wine glass`, `teapot`, `baby bottle`) stays its own concept. `carton of milk` keeps the variant `carton`, which its name says, although its catalogue picture (Lucide) shows a bottle; Etch tags that picture `bottle`. A row's `variant` is also what its old name asks for, and `bottle` there would make "carton of milk" mean a bottle for good.
- **Asked only when needed**: concepts whose pictures differ in shape or type (moon as a crescent or full, a T-shirt or a buttoned shirt, a folded or a treasure map, a suspension or an arch bridge) get no facet until an app has to choose between them (Jonathan, 2026-12-23).
- **Known weak edges**: `form` gathers what fits no other facet, and `with-bridge` is a setting; a round may split it. `state` has no closed list. The two file folders look almost alike, so `closed` and `open` rest on their names there. The `same_as_ids` pairs that fail the test are kept as separate concepts.
