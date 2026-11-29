# Voice stage 2 (evaluation), round 2: results

**In one line**: all three facets pass J23 again, on 22 fresh in-area items. Fleiss' κ is
0.91 on `component`, 0.82 on `judge` and 0.92 on `reference`, and the non-Claude pair
scores 0.93, 0.87 and 0.88. With round 1 that is 46 in-area test items, above M3's 30.
One gap is left: no test item used the `judge` value `jonathan`.

Run on omarchy on 2026-11-28 from kit `7afbf27`, with answers in `bb891c3`. Raters,
commands and clean-run rules as round 1. Gemini took 13 minutes, the others under a minute.

## In the area

`in_area`: 93% unanimous, Fleiss' κ 0.89 (openai-gemini 0.84). 22 of 30 items are in the
area; 8 are out (`eh11, eh15, eh20, eh23, eh25, eh26, eh28, eh30`).

## Scores (`tools/kappa.py --where in_area=yes`, 22 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| component | 91% | 0.91 | 0.87 | 0.93 | 0.93 |
| judge | 82% | 0.82 | 0.74 | 0.87 | 0.87 |
| reference | 91% | 0.92 | 0.94 | 0.94 | 0.88 |

## Disagreements (claude / openai / gemini → majority, M5)

- `eh08` component: test-material / use / test-material → test-material
- `eh21` component: procedure / judge-quality / judge-quality → judge-quality (a fix for
  self-preference that does not work: about the bias, not the rule)
- `eh01` judge: automatic-metric / any-judge / any-judge → any-judge (Expresso, a benchmark)
- `eh02` judge: any-judge / listeners / any-judge → any-judge (matched context as the reference)
- `eh06` judge: automatic-metric / any-judge / automatic-metric → automatic-metric
- `eh27` judge: any-judge / listeners / listeners → listeners (forced-choice style identification)
- `eh01` reference: request / request / alone → request
- `eh09` reference: request / real-reference / request → request

`any-judge` is in four of the six judge disagreements, at the edge between a benchmark or
a reference rule that holds for every judge and a test whose judge is implied. Each
resolves to a majority, and no rule change is made.

## Values covered (majority values, both rounds, 46 items)

| Facet | Values |
|---|---|
| component | judge-quality 22, procedure 12, test-material 9, use 3 |
| judge | automatic-metric 24, listeners 10, llm-judge 7, any-judge 5, **jonathan 0** |
| reference | real-reference 20, alone 13, other-output 7, request 6 |

Spec T8 asks that every value be used at least once. The three items where Jonathan judges
(`e02`, `e04`, `e34`: the primary outcome, the accent test, the primary test) were all drawn
into the build set, and the population has no others: all 122 evaluation items are now drawn.
`use` has 3. This is Jonathan's call: accept with the gap recorded, or write a few probe
items where he judges, from the design docs, for a short round 3.
