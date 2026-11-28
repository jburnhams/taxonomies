# Voice stage 3 (generation), round 1: results

**In one line**: `method` passes (Fleiss' κ 0.94, non-Claude pair 0.91) but `origin` fails
J23 (0.57, pair 0.45), because one rater read "whose data" as the paper's test set and the
other two as the data the method copies when used for Jonathan. `origin` is redefined and
goes to round 2.

Run on omarchy on 2026-11-28, from kit `5ef928e`, with answers in `509744e`. Raters,
commands and clean-run rules as stage 1; run details are at the top of each
`answers/<rater>-raw.md`. Gemini took 18 minutes, the others about a minute.

## In the area

`in_area`: 95% unanimous, Fleiss' κ 0.91 (openai-gemini 0.87). 31 of 40 items are in the
area; 9 are out (`gr03, gr04, gr05, gr08, gr11, gr12, gr17, gr18, gr26`).

## Scores (`tools/kappa.py --where in_area=yes`, 31 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini | J23 |
|---|---|---|---|---|---|---|
| method | 94% | 0.94 | 0.91 | 1.00 | 0.91 | pass |
| origin | 58% | 0.57 | 0.42 | 0.95 | 0.45 | **fail** |

## Disagreements in the area (claude / openai / gemini → majority, M5)

- `gr01` method: input / architecture / input → input (IndexTTS-2.5's separate prompts).
- `gr07` method: preference / weights / preference → preference (DITTO: SFT then DPO).
- `origin`, others' test sets: `gr01, gr14, gr16, gr25, gr27, gr29, gr30, gr36, gr39` are
  real-data / others-data / real-data → real-data. Each is a zero-shot model or a
  benchmark of cloning from a reference clip. OpenAI read the speakers in the paper's
  test set; Claude and Gemini read the clip the method would copy here, his.
- `origin`, own outputs as negatives: `gr07` (DITTO) and `gr33` (TICL) are real-data /
  mixed-data / real-data → real-data. Both learn from his texts and use the model's own
  outputs only as the losing side or a failed draft.
- `gr32` origin: mixed-data / others-data / mixed-data → mixed-data (how much of a fixed
  100 utterances comes from the target speaker).
- `gr38` origin: real-data / others-data / others-data → others-data (a style-tag model
  learnt from one other speaker's 26 h corpus).

13 of 15 disagreements are on `origin`, and 9 of those are one misreading.

## Changes for round 2 (M8)

- [`facets.md`](../../../facets.md) `origin`: the principle now says to judge the method
  as used here, not the paper's test set, and the values name the cases above.
- [`glossary.md`](../../../glossary.md): `others-data` (scope and near miss) and
  `mixed-data` (scope) take the same edges. Both were `candidate` already. `real-data` is
  the adopted stage-1 term and is unchanged; the new cases are written in the facet and
  the prompt instead.
- [`make_stage_prompts.py`](../../../make_stage_prompts.py): the stage-3 origin rule says
  the same.

Round 2 rates the 40 held items `gh01`-`gh40` ([kit](../round-2/README.md)). The name
test is in [`name-test/results.md`](name-test/results.md).
