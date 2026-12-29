# World stage 1, round 2: results

**In one line**: on the 50 held-out items the raters agree again (Fleiss' κ 0.94 `level`, 0.94 `aspect`, 0.84 `standing`), but all
three found four items that no level fits, one more than the rule allows. A value was missing: `sky`. Round 3 tests it.

Raters and set-up as in [round 1](../round-1/results.md): Claude Opus 5.6 (Claude Code 2.1.358), `gpt-6.3-astra` (codex-cli 0.180.0),
`gemini-4-neon-high` (agy 1.6.5). The same deviations apply.

| Facet | Unanimous | Fleiss' κ | Claude-OpenAI | Claude-Gemini | OpenAI-Gemini |
|---|---|---|---|---|---|
| `level` | 92% | 0.94 | 0.98 | 0.90 | 0.93 |
| `aspect` | 94% | 0.94 | 0.97 | 0.94 | 0.91 |
| `standing` | 84% | 0.84 | 0.94 | 0.82 | 0.76 |

- **T8 passes** on every facet, no three-way split ([`kappa.txt`](./kappa.txt)).
- **T7 fails**: `h01` (a sun), `h35` (a sunrise), `h38` (the milky way) and `h43` (a wind face) are Unsorted. Round 1 had three of the
  same sort. Our town data does have a sky (`TownEnvironment`: the sun and the light), which the first draw never picked up.
  **Added** `sky` to `level`.
- **`standing`**: Gemini read technical outside definitions (`h10`, `h19`) as modelling rules, and round 1's clarified rule caused it.
  It is now simpler: an outside definition is always a typical fact, a statement about our own records or software never is.
- **`h18`, `h23`**: a business has no level of its own. It now takes that of its premises, `building`.
- **Limit**: by majority, `item` and `being` have 2 items, `room` 3 and `fixture` 4, so round 3 is drawn to fill every level.
