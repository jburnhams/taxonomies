# Flashtap word list: facets

**In one line**: one sorting question for every picture word, which category it belongs to.

**In plain words**: Flashtap draws a round's wrong tiles from the answer's category, so the category is what a learner
meets. The ten categories are the ones `packs/words.toml` already uses; this domain adopts them as they are, and a later
round of the method may refine them (owner's decision, 2026-12-20).

**Status**: set from the word pack on 2026-12-20, all values `approved` because they are in use.

### Category (`category`)

- **Question**: Which group of picture words does this word belong to?
- **Principle**: the kind of thing the picture shows.
- **Kind**: thing
- **Values**: `animal`, `food`, `vehicle`, `home-item`, `clothing-item`, `nature-item`, `play-item`, `place`, `everyday-thing`, `shape`
- **Order**: by the number of words in the word pack, largest first at the seed.
- **Unsorted**: none.
- **Agreement**: not measured; the categories come from the word pack, not from a rating round.
