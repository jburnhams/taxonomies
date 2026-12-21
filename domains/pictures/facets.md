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
