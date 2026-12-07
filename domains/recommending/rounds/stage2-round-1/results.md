# Recommending stage 2, round 1: results

**In one line**: both elearning facets agree well (`owner` κ 0.98, `cadence` 0.90) and every value has at least five
items, but the items were written by the drafter and echo the definitions, so read the figures with
[round 2](../stage2-round-2/results.md), which uses quoted sentences. The name test passed at 23 of 25 after six relabels.

## Agreement (T8 / J23)

Raters: Claude Opus 5.5 (`claude -p`), GPT-6.2-Astra (`codex exec`), Gemini 3.8 Flash (thinking high, through
strata-models; the paid key, $0.15). **A Flash model does not meet J23 (M4), and these items are not a held-out
sample, so this round is not part of the adoption evidence.** Run records are in [`runs/`](./runs/), the full output in [`kappa.txt`](./kappa.txt).

| Facet | Unanimous | Fleiss' κ | openai-gemini κ | Splits |
|---|---|---|---|---|
| `owner` | 97% | 0.98 | 0.97 | 0 |
| `cadence` | 89% | 0.90 | 0.84 | 0 |

Majority items per value: `curriculum-call` 9, `recommender-call` 9, `fixed-safeguard` 8, `learner-call` 6,
`grown-up-call` 5; `per-answer` 16, `on-review` 11, `per-session` 5, `overnight` 5.

**Limit**: the 37 items are paraphrases written for this round, with a drafting key ([`key.csv`](./key.csv)), and
several follow the wording of a value's scope note closely.

## Name test (T9)

Readers: GPT-6.2-Astra and Gemini 3.8 Flash, 25 labels, key ideas written before they ran
([`name-test/keys.md`](./name-test/keys.md)). Claude scored; a label passes when both readers carry the key idea.

- **First pass**: 20 of 25. Misses: `curriculum call`, `recommender call` (Gemini: a request sent to a service),
  `on review` (Gemini: spaced review), `learning zone` (both: a band of difficulty), `learning progress` (Gemini:
  cumulative progress through the curriculum).
- **Relabelled** (IDs kept): curriculum's call, recommender's call, learner's call, grown-up's call, design change
  (was "on review"), skill zone (was "learning zone").
- **Retest** ([`name-test/retest/`](./name-test/retest/)): five of the six pass with both. `skill zone` still misses with
  Codex ("activities that fit what the learner is ready to practise") and is kept as the better of the two.
- **Rescored after review** (CodeRabbit on PR 97): `next-session check` is a miss (Gemini read a check made before the
  next session, not a measure of performance in it) and so is `first-try success` (both readers read an observed
  result; the entry means a predicted chance). The key text is unchanged.
- **Result**: 21 of 25 (84%, target 80%). Misses: `skill zone`, `learning progress`, `next-session check`,
  `first-try success`. The last two are relabel candidates for the next pass.
