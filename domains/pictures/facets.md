# Pictures taxonomy: facets

**In one line**: one sorting question for every concept, which broad kind of thing the picture shows (`subject-group`), taken from flashtap's catalogue as it is.

**In plain words**: a facet is a question you can ask of any concept with a short list of answers. Etch needs this one to choose a look's drawing guidelines (an animal and a tool need different ones) and to see which kinds of picture are asked for most. Stage 1 has only this facet because it is the only question the catalogue already answers for all 902 pictures; the audience and look are not facets of a concept (a look is how a picture is drawn, not what it shows).

**Status**: proposed 2026-12-20, not yet a chosen set (process step 4 is Jonathan's); five values, each with a `candidate` entry in [`glossary.md`](./glossary.md).

## How these were found

- **Taken from the data**: the `category` field of flashtap's `catalogue.json` has five values over 902 pictures (276, 226, 172, 141 and 87), which is the Noto emoji set's own grouping. No sorter was run: this is the catalogue's grouping renamed, not a facet found by comparing items.
- **Known weakness**: `travel` mixes places, vehicles, weather and sky, because Noto does. A finer split (place, vehicle, weather) is the first thing a round should test.

## Set A (proposed): subject-group

### Subject group (`subject-group`)

- **Question**: which broad kind of thing does the picture show?
- **Principle**: the thing the picture is of, not what it is used for in a lesson.
- **Kind**: property
- **Values**: `living-thing`, `food`, `travel`, `object`, `activity`
- **Order**: from the living world outward to what people make and do: living things, what is eaten, where people go, what they use, what they do. It is not the catalogue's order or the count order.
- **Unsorted**: none yet.
- **Agreement**: no round yet.
- **Value notes** (catalogue count in brackets): `living-thing` (172), `food` (141), `travel` (226), `object` (276), `activity` (87).
