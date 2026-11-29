# Voice stage-2, round 1: agreement test kit

**In one line**: three raters sort the 40 round-1 items of this stage, first saying if each is in the area, then answering the stage's facets.

Same raters, commands and clean-run rules as stage 1 ([round 1](../../../rounds/round-1/README.md)): Claude Opus 5.5, GPT-6.2-Astra and Gemini 4 Carbon High, each in a new empty folder (method v1.1 M6).

- `items.csv`: the round-1 set of [`../../samples.md`](../../samples.md).
- `prompt-{claude,openai,gemini}.md`: regenerate with `python3 domains/voice/make_stage_prompts.py stage-2 round-1`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`.

Scoring: items that two or three raters put out of the area are left out (`results.md` says how many), then `tools/kappa.py` on the rest, as prompts stage 2. Pass (J23): Fleiss' κ ≥ 0.6 on every facet and the openai-gemini pair ≥ 0.6.
