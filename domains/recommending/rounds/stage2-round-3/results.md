# Recommending stage 2, round 3: results

**In one line**: on 48 fresh sentences, used in nothing that built the facets or the glossary, both facets pass
(`owner` κ 0.96, `cadence` 1.00), every value has at least five items and no item is a three-way split.

GPT-6.2-Astra wrote the sentences from [`writer-prompt.md`](./writer-prompt.md), which describes the app in plain words
and shows no label or definition (`written.csv`; shuffled with seed 3309 into `items.csv`). Raters: Claude Opus 5.5,
GPT-6.2-Astra (a separate run) and Gemini 4 Neon high.

| Facet | Unanimous | Fleiss' κ | openai-gemini κ | Splits |
|---|---|---|---|---|
| `owner` | 96% | 0.96 | 0.95 | 0 |
| `cadence` | 100% | 1.00 | 1.00 | 0 |

Majority items per value: `learner-call` 12, `grown-up-call` 12, `fixed-safeguard` 12, `curriculum-call` 7,
`recommender-call` 5; `per-answer` 14, `overnight` 12, `on-review` 12, `per-session` 10.

**Limits**: these sentences are cleaner than real documents. The writer was asked for a spread and mostly states who
acts and when, so the figures show the values are distinct, not that every real sentence sorts this easily. Round 2 is
the harder test. One writer shares a family with one rater.
