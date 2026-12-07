# Recommending stage 2, round 2: results

**In one line**: on 37 sentences quoted from recommending-research, learning-research and Flashtap, both facets still pass
(`owner` κ 0.90, `cadence` 0.72), with `cadence` clearly the weaker: three three-way splits, all about rules whose
thresholds could change at more than one speed.

Items are verbatim, picked by the drafter from sentences matching a keyword filter, with the picker's key written
before the raters ran ([`draw.py`](./draw.py), seed 3308; [`key.csv`](./key.csv)). Raters as round 1; Gemini's first call
timed out on the free key and was run again ($0.19).

## Agreement (T8 / J23)

| Facet | Unanimous | Fleiss' κ | openai-gemini κ | Splits |
|---|---|---|---|---|
| `owner` | 89% | 0.90 | 0.89 | 0 |
| `cadence` | 76% | 0.72 | 0.65 | 3 (`q01`, `q24`, `q29`) |

- **Splits**: `q01` (the player's skip rule), `q24` (how many reviews a journey holds), `q29` (what a new learner's
  journey holds). Each states a rule, and raters differed on whether the item is the rule (design change) or what it
  produces (each answer, overnight).
- **Raters against the picker's key**: on `cadence` the key and Claude agree on only 70% (κ 0.58). The raters read
  standing rules as `on-review` more often than the picker did. That is the definition working as written.
- **Five per value**: round 2 alone is short on `learner-call` (2), `grown-up-call` (3), `per-session` (4) and
  `overnight` (4), because the sources say little about them. Across rounds 1 and 2 every value has at least five.
- **Unsorted**: the three splits (at most 3 allowed). Some notes mark items that describe no decision at all (`q05`
  a writing task, `q18` a score display, `q28` a missing feature). None asks for a value the facets lack, apart from
  one snapshot written by both the curriculum and the recommender (`q26`).

## Competency questions 14-20 (T10)

14 `owner`; 15 `cadence`; 16 eligible set, `learning-zone`, `open-skill`, `learning:pacing-gate` (near misses);
17 `willingness`, `first-try-success`; 18 instrumental value, `readiness-potential`, `recovery-activity` (breather as its
near miss); 19 reward, `learning-progress`, `next-session-check`; 20 `fixed-order-fallback`.
