# World stage 1: judged probe drafts and shortlist

**In one line**: 23 of 36 drafts pass (two of three judges call them `faithful` and `plain`): 14 targets and 9 near misses.
They are rated in [`rounds/round-2-probes`](../rounds/round-2-probes/), apart from the round itself.

- **Passed by value** (targets): `condition` 4, `play-fact` 4, `permitted-use` 3, `passage` 3, `any-aspect` 0.
- **`any-aspect` stays thin**. All four drafts stretched their source, and two of the judges said so of each. Statements about
  everything at once are rare in our text, so its test items are whatever the two rounds draw.
- No draft was rewritten after judging, so the rule fixed in [`README.md`](./README.md) is the one applied.

| Draft | Kind | claude faithful / plain / ambiguous | openai | gemini | Passes |
|---|---|---|---|---|---|
| p01 | target `condition` | yes / yes / 2 | no / yes / 2 | no / yes / 2 | 1 |
| p02 | target `condition` | yes / no / 2 | yes / no / 2 | yes / no / 1 | 0 |
| p03 | target `condition` | yes / yes / 1 | yes / no / 1 | yes / no / 1 | 1 |
| p04 | target `condition` | yes / yes / 1 | yes / yes / 1 | yes / no / 1 | 2 |
| p05 | target `condition` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p06 | target `condition` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p07 | target `condition` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p08 | target `condition` | yes / yes / 2 | no / yes / 1 | no / yes / 1 | 1 |
| p09 | near `condition` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 |
| p10 | near `condition` | yes / no / 2 | no / yes / 2 | no / no / 2 | 0 |
| p11 | target `play-fact` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p12 | target `play-fact` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p13 | target `play-fact` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 |
| p14 | target `play-fact` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p15 | near `play-fact` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p16 | near `play-fact` | yes / yes / 1 | no / yes / 3 | no / yes / 1 | 1 |
| p17 | near `play-fact` | yes / yes / 1 | no / yes / 2 | yes / yes / 1 | 2 |
| p18 | target `permitted-use` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 |
| p19 | target `permitted-use` | yes / yes / 1 | no / yes / 2 | no / no / 1 | 1 |
| p20 | target `permitted-use` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 |
| p21 | target `permitted-use` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 |
| p22 | target `permitted-use` | yes / no / 1 | yes / no / 1 | yes / no / 1 | 0 |
| p23 | near `permitted-use` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p24 | near `permitted-use` | yes / no / 2 | yes / yes / 2 | yes / yes / 2 | 2 |
| p25 | target `passage` | yes / yes / 1 | yes / yes / 2 | yes / yes / 1 | 3 |
| p26 | target `passage` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 |
| p27 | target `passage` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 |
| p28 | target `passage` | yes / yes / 1 | no / yes / 2 | no / yes / 2 | 1 |
| p29 | near `passage` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p30 | near `passage` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |
| p31 | target `any-aspect` | no / yes / 2 | no / yes / 3 | no / yes / 3 | 0 |
| p32 | target `any-aspect` | yes / yes / 2 | no / yes / 3 | no / yes / 3 | 1 |
| p33 | target `any-aspect` | no / yes / 2 | no / yes / 3 | no / no / 3 | 0 |
| p34 | target `any-aspect` | yes / no / 2 | no / no / 3 | no / no / 3 | 0 |
| p35 | near `any-aspect` | yes / yes / 2 | no / yes / 2 | yes / yes / 3 | 2 |
| p36 | near `any-aspect` | yes / yes / 1 | no / yes / 2 | yes / yes / 1 | 2 |
