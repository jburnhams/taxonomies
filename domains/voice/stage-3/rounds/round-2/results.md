# Voice stage 3 (generation), round 2: results

**In one line**: `method` passes (Fleiss' κ 0.89, pair 0.84). `origin` rises from 0.57 to
0.71, but the non-Claude pair is 0.59, just under J23's 0.6, so it fails again. The
cause is the same misreading on model and architecture papers. `origin` gets one more rule,
and round 3 runs on 40 fresh items.

Run on omarchy on 2026-11-28 from kit `7afbf27`, with answers in `bb891c3`. Gemini took 19
minutes, the others under a minute.

## In the area

`in_area`: 95% unanimous, Fleiss' κ 0.90 (openai-gemini 0.93). 32 of 40 items are in the
area; 8 are out (`gh02, gh05, gh12, gh15, gh21, gh23, gh34, gh37`).

## Scores (`tools/kappa.py --where in_area=yes`, 32 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini | J23 |
|---|---|---|---|---|---|---|
| method | 88% | 0.89 | 0.96 | 0.88 | 0.84 | pass |
| origin | 78% | 0.71 | 0.75 | 0.81 | 0.59 | **fail** (pair) |

## Disagreements (claude / openai / gemini → majority, M5)

- `gh06` method: input / input / architecture → input (Tacotron reference embedding)
- `gh09` method: input / preference / input → input
- `gh38` method: architecture / architecture / input → architecture (Llasa)
- `gh40` method: input / input / weights → input (zero-shot named first)
- `gh10` (VITS), `gh18` (FastSpeech 2), `gh38` (Llasa) origin: real-data / others-data /
  real-data → real-data. Architecture papers tested on LJ Speech or VCTK: OpenAI read the
  test corpus again.
- `gh06`, `gh40` origin: real-data / real-data / others-data → real-data. Gemini read the
  paper's data on items that name a reference clip first.
- `gh20` origin: others-data / others-data / synthetic-data → others-data (RLAIF rewards
  from a model, on LibriSpeech text).
- `gh35` origin: others-data / synthetic-data / others-data → others-data (others' speech
  with machine-written captions).

The round-1 rule fixed the zero-shot and benchmark items (9 of 13 disagreements in round 1;
none in round 2). What is left is the same question on papers that only propose a design.

## Changes for round 3 (M8)

- `origin` in [`facets.md`](../../../facets.md), the prompt rule and `others-data` in the
  glossary: a model or architecture paper whose test corpus is not its point takes the data
  it would be given here, his (`real-data`); the speech decides, not labels or captions on
  it; rewards that are not about him are `others-data`.
- [`sample_area.py`](../../../sample_area.py) continues the same seeded draw with a fresh set
  `f` of 40 (`gf01`-`gf40`); the earlier 132 items are unchanged.

## Values covered (majority values, both rounds, 63 items)

method: input 23, data 14, weights 11, architecture 9, preference 6. origin: real-data 38,
others-data 12, synthetic-data 10, mixed-data 3.
