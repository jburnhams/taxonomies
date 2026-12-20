# Pictures taxonomy: facets

**In one line**: one sorting question for every concept, which broad kind of thing the picture shows (`subject-group`), now with eleven values after stage 2 split flashtap's five.

**In plain words**: a facet is a question you can ask of any concept with a short list of answers. Etch needs this one to choose a look's drawing guidelines (an animal and a tool need different ones) and to see which kinds of picture are asked for most. The audience and look are not facets of a concept (a look is how a picture is drawn, not what it shows).

**Status**: proposed 2026-12-20, set B (eleven values) tested once by three raters; not yet chosen by Jonathan (process step 4 is his). Each value has a `candidate` entry in [`glossary.md`](./glossary.md).

## How these were found

- **Set A (superseded 2026-12-20)**: the `category` field of flashtap's `catalogue.json`, five values over 902 pictures, which is the Noto emoji set's own grouping (`living-thing`, `food`, `travel`, `object`, `activity`). Known weakness: `travel` mixed places, vehicles, weather and sky, and `object` mixed tools, clothes and furniture.
- **Set B (proposed)**: the split that weakness called for, found by two drafting families (Claude and Gemini) labelling all 902 names against the eleven definitions: they agreed on 864 of 902 (96%); the drafting agent decided the other 38 (`rounds/stage2-round-1/build.py`). A fresh sample of 66 names (six per value) was then labelled by three model families with Fleiss' kappa 0.98 (`rounds/stage2-round-1/results.md`).

## Set B (proposed): subject-group

### Subject group (`subject-group`)

- **Question**: which broad kind of thing does the picture show?
- **Principle**: the thing the picture is of, not what it is used for in a lesson.
- **Kind**: property
- **Values**: `animal`, `plant`, `sky-weather`, `food`, `place`, `vehicle`, `clothing`, `tool-device`, `household-office`, `play-celebration`, `time`
- **Order**: from the living world outward to the made world: animals, plants, the sky, what is eaten, where people go, how they travel, what they wear, what they use, what is in a home or office, what they play and celebrate with, and the hours of the day. It is not the catalogue's order or the count order.
- **Unsorted**: none yet (one answer of three in the round, `p49`, was Unsorted).
- **Agreement**: Fleiss' kappa 0.98 across three families on 66 fresh items (`rounds/stage2-round-1`); the T7 check (at most 3 Unsorted) and T9 name tests are not yet run for the new labels.
- **Value notes** (counts over the 902 pictures): `animal` (135), `plant` (33), `sky-weather` (60), `food` (139), `place` (60), `vehicle` (64), `clothing` (52), `tool-device` (124), `household-office` (119), `play-celebration` (88), `time` (28).
- **Known weak edge**: `tool-device` against `household-office` (the largest source of disagreement between the drafting families: rulers, toolboxes, videocassettes).
