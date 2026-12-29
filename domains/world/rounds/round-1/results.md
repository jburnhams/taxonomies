# World stage 1, round 1: results

**In one line**: three model families sorted 50 unread items by three questions and agree well above the 0.6 needed: Fleiss' κ
1.00 for `level`, 0.85 for `aspect`, 0.89 for `standing`. Two readers of the names alone understood 65 of 81.

## Facet round

Raters: Claude Opus 5.6 (`claude -p`, Claude Code 2.1.358, high effort), `gpt-6.3-astra` (codex-cli 0.180.0, effort reported as
"none") and `gemini-4-neon-high` (`agy -p` 1.6.5, high effort). Run records are in [`runs/`](./runs/). **Deviations**: `agy` has no switch for tools,
read-only mode or the user's own settings, so it ran in an empty folder; each CLI's built-in system prompt cannot be removed.

| Facet | Unanimous | Fleiss' κ | Claude-OpenAI | Claude-Gemini | OpenAI-Gemini |
|---|---|---|---|---|---|
| `level` | 100% | 1.00 | 1.00 | 1.00 | 1.00 |
| `aspect` | 84% | 0.85 | 0.83 | 0.81 | 0.91 |
| `standing` | 90% | 0.89 | 0.94 | 0.87 | 0.87 |

No item split three ways. From [`tools/kappa.py`](../../../../tools/kappa.py) on `answers/`.

**Unsorted**: the prompt asks for the closest value and a note. All three say that no level fits `r09` and `r17` (the sky) and
`r14` (weather): three items, the most the rule allows. They are typical facts about picture words, which no world of ours
places. Weather is stage 4.

**What the splits showed, and what changed**

- `r29`, `r30`, `r31`: "Bakery Floor is a room 7.2 by 6.8 m" was `form` to Claude and `identity` to the others. The rule now says
  that a record that first says what a thing is, is `identity`.
- `r16`, `r21`, `r48`: outside definitions that say how a thing is recorded or tested were a typical fact to Gemini and a modelling
  rule to the others. The rule now says which.
- `r03`, `r05`, `r15`, `r38`, `r39`: one-offs, no change.

**Limits**: by majority, `condition` has no item, `any-aspect` 1, `passage`, `permitted-use` and `play-fact` 2 each, and `being` and
`room` 4. κ says little about those. Written [probe items](../../probes/shortlist.md) cover them next, apart from the round.

## Name test

Each of the 81 names was read alone by a fresh OpenAI and a fresh Claude session. The key ideas were written first
([`key-ideas.json`](./name-test/key-ideas.json)) and each guess is scored in [`scores.csv`](./name-test/scores.csv) by the drafter, so
Jonathan can score them again. Gemini read 11 before its free quota ran out; those are kept and not counted.

T9 clear: 65/81 by both readers (68 for each reader alone). 80% is needed.

Thirteen names were replaced and three kept with a note (`anchor`, `footpath`, `world-graph`). The replacements were read the same way, by the same two
families, in [`relabel/`](./relabel/), and are clear to both. For `land` it took four tries: "terrain" and
"landscape" left out part of the idea, and "ground or water" was clear but a name may not hold an "or" (spec T3), so it is
"world surface". With the replacements, T9 clear is 78 of 81.
