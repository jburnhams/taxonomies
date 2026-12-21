# Flashtap word list: scope

**In one line**: the names, other names, categories and curriculum sources of the picture words Flashtap draws, kept in one place with a process for disputes.

**In plain words**: Flashtap (`jburnhams/flashtap`) teaches young learners with picture words. Reviews of its rounds keep
finding faults in the word list rather than in a round (a boat that is also called "ship", a picture that is not quite the word).
This domain holds the naming facts and settles those disputes with the usual request process. Plan and reasons:
[flashtap `docs/words-taxonomy.md`](https://github.com/jburnhams/flashtap/blob/main/docs/words-taxonomy.md).

- **Context**: [`jburnhams/flashtap`](https://github.com/jburnhams/flashtap), `src/flashtap/packs/words.toml`. Short context name: `flashtap-words`.
- **Purpose**: to say once what each picture word is called, what else it is called, which category it is in and where in the curriculum it came from, so a round never pairs words a learner could take for each other.
- **Readers**: Flashtap's round builders and the round review agent first; then the people who sign off a kind of round. Where they conflict, the owner's reading wins.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; Jonathan reviews [`changelog.md`](./changelog.md) and can veto (spec G1).
- **Competency questions**: (1) What is this word's preferred label and what else is it called? (2) Which category is it in? (3) Where did it come from in the curriculum? (4) Could a learner take this word for another one (an alias in each direction)? (5) Is this word approved for use, proposed, or retired?
- **Out of scope**: pictures (they will have their own repo and use taxonomy for naming; a word record holds only an opaque picture id); `level`, first sounds, sounds, plurals and sentences (teaching fields, still in Flashtap; the aim is to converge so this domain holds them later, owner 2026-12-20).
- **Neighbours**: `learning` (skills and stages the curriculum sources name); no map yet.
- **Ending conditions**: T1-T6 pass; Flashtap's drift check (word names, aliases and categories equal this glossary) passes once built.
- **Status**: `in use` 2026-12-20 (seeded from the word pack; the method's judgement tests and rounds do not apply to a controlled word list).
