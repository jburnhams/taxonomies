# World stage 1, round 3: results

**In one line**: with `sky` added, three model families agree on 64 new items at Fleiss' κ 0.96 `level`, 0.93 `aspect` and 1.00
`standing`; every item found a level, and every level has six or more. The stage's ending conditions hold.

Raters: Claude Opus 5.6 (Claude Code 2.1.358, high effort), `gpt-6.3-astra` (codex-cli 0.180.0, no effort set), `gemini-4-neon-high` (agy 1.6.5, high
effort). The deviations are those of [round 1](../round-1/results.md).

| Facet | Unanimous | Fleiss' κ | Claude-OpenAI | Claude-Gemini | OpenAI-Gemini |
|---|---|---|---|---|---|
| `level` | 95% | 0.96 | 0.98 | 0.96 | 0.95 |
| `aspect` | 92% | 0.93 | 0.90 | 1.00 | 0.90 |
| `standing` | 100% | 1.00 | 1.00 | 1.00 | 1.00 |

- **T7**: none Unsorted (limit 3). By majority: `network` 9, `building` 9, `fixture` 7, `room` 7, `being` 7, `land` 7, `item` 6, `sky` 6,
  `any-level` 6. All 54 chosen items got the level they were chosen for.
- **T8**: no three-way split ([`kappa.txt`](./kappa.txt)). The five `aspect` splits are one-offs by OpenAI, three of them a link with
  a width first ("a footpath 4 m wide joins ..."), which the others read as access.
- **Limit**: most items were chosen to fill the levels, which makes `level` easier than a random draw. Rounds 1 and 2 were random, and
  gave 1.00 and 0.94.
- **Name of the new value**: "sky" was read alone by OpenAI and Claude and is clear to both, though neither puts rain or wind first.
- **Over the four sets** by majority: `condition` 11, `passage` 12, `any-aspect` 8, `permitted-use` 8, `play-fact` 9.
