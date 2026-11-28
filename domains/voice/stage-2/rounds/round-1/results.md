# Voice stage 2 (evaluation), round 1: results

**In one line**: all three facets pass J23 on the 24 items the raters put in the area.
Fleiss' κ is 0.95 on `component`, `judge` and `reference`, and the non-Claude pair scores
0.93, 0.93 and 1.00. But 24 in-area items is below M3's 30, so round 2 on the held items
is needed before the stage counts as tested.

Run on omarchy on 2026-11-28, from kit `5ef928e`, with answers in `509744e`. Raters,
commands and clean-run rules as stage 1 ([round 1](../../../rounds/round-1/README.md)); run
details are at the top of each `answers/<rater>-raw.md`. Gemini took 26 minutes, the
others under a minute.

## In the area

`in_area`: 92% unanimous, Fleiss' κ 0.90 (openai-gemini 0.90). 24 of 40 items are in the
area by majority; 16 are out (`er01, er03, er07, er09, er11, er15, er16, er18, er21, er23,
er28, er31, er35, er36, er38, er40`). The keyword draw (`sample_area.py`) picks up model
papers that report scores, and those belong to `generation`, as the prompt's rule says.

## Scores (`tools/kappa.py --where in_area=yes`, 24 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| component | 96% | 0.95 | 1.00 | 0.93 | 0.93 |
| judge | 96% | 0.95 | 1.00 | 0.93 | 0.93 |
| reference | 96% | 0.95 | 0.93 | 0.93 | 1.00 |

On all 40 items: 0.93, 0.91 and 0.91, with one split (`er09` reference, an out-of-area item).

## Disagreements in the area (claude / openai / gemini → majority, M5)

- `er37` component: use / use / judge-quality → use (prompting moves LUAR similarity
  below the human floor: a result read against a floor).
- `er14` judge: automatic-metric / automatic-metric / llm-judge → automatic-metric (the
  item names MOS predictors first, then audio LLM judges; the first-named rule holds).
- `er12` reference: real-reference / alone / alone → alone (a fixed protocol that names no
  comparison).

## Changes for round 2 (M8)

- `reference` rule in [`make_stage_prompts.py`](../../../make_stage_prompts.py): "If the
  item names no comparison at all, `alone`", from `er12`.
- No glossary change: the other two follow rules the prompt already had.

Round 2 rates the 30 held items `eh01`-`eh30` ([kit](../round-2/README.md)). The name
test is in [`name-test/results.md`](name-test/results.md).
