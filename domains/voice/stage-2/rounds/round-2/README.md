# Voice stage-2, round 2: agreement test kit

**In one line**: the same three raters sort the 30 held items of this stage (`eh01`-`eh30`), first saying if each is in the area, then answering the stage's facets, after the round-1 revisions.

Same raters, commands and clean-run rules as [round 1](../round-1/README.md) (method v1.1 M6, M8).

- `items.csv`: the held set of [`../../samples.md`](../../samples.md), not seen in round 1.
- `prompt-{claude,openai,gemini}.md`: regenerate with `python3 domains/voice/make_stage_prompts.py stage-2 round-2`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`.
- What changed since round 1: [`../round-1/results.md`](../round-1/results.md).

Scoring as round 1: items that two or three raters put out of the area are left out, then `tools/kappa.py` on the rest. Pass (J23): Fleiss' κ ≥ 0.6 on every facet and the openai-gemini pair ≥ 0.6.
