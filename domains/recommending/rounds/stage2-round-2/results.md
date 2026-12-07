# Recommending stage 2, round 2: results

**In one line**: on 37 sentences quoted from recommending-research, learning-research and Flashtap, both facets pass
(`owner` κ 0.88, `cadence` 0.74), with `cadence` clearly the weaker on real prose: three three-way splits, all about
rules whose thresholds could change at more than one speed.

Items are verbatim, picked by the drafter from sentences matching a keyword filter, with the picker's key written
before the raters ran ([`draw.py`](./draw.py), seed 3308; [`key.csv`](./key.csv)). Raters: Claude Opus 5.5 (`claude -p`),
GPT-6.2-Astra (`codex exec`) and Gemini 4 Neon high (`agy -p`). The round was first run with Gemini 3.8 Flash, which J23
does not allow; those answers are kept as [`answers/gemini-flash.csv`](./answers/gemini-flash.csv) and gave `owner` 0.90,
`cadence` 0.72.

## Agreement (T8 / J23)

| Facet | Unanimous | Fleiss' κ | openai-gemini κ | Splits |
|---|---|---|---|---|
| `owner` | 86% | 0.88 | 0.82 | 0 |
| `cadence` | 78% | 0.74 | 0.68 | 3 (`q01`, `q24`, `q29`) |

- **Splits**: `q01` (the player's skip rule), `q24` (how many reviews a journey holds), `q29` (what a new learner's
  journey holds). Each states a rule, and raters differed on whether the item is the rule (design change) or what it
  produces (each answer, overnight).
- **Raters against the picker's key**: on `cadence` the raters read standing rules as `on-review` more often than the
  picker did. That is the definition working as written.
- **Five per value**: this round is short on `learner-call` (2), `grown-up-call` (3), `per-session` (4) and
  `overnight` (4), because the sources say little about them. [Round 3](../stage2-round-3/results.md) covers every value.
- **Unsorted**: the three splits (at most 3 allowed). Some notes mark items that describe no decision at all (`q05`
  a writing task, `q18` a score display, `q28` a missing feature). None asks for a value the facets lack, apart from
  one snapshot written by both the curriculum and the recommender (`q26`).
