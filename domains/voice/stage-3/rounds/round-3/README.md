# Voice stage-3, round 3: agreement test kit

**In one line**: the same three raters sort the 40 fresh items of this stage (`gf01`-`gf40`), first saying if each is in the area, then answering the stage's facets, after the round-2 revisions.

Same raters, commands and clean-run rules as [round 1](../round-1/README.md) (method v1.1 M6, M8).

- `items.csv`: the fresh set of [`../../samples.md`](../../samples.md), not seen in rounds 1 or 2.
- `prompt-{claude,openai,gemini}.md`: regenerate with `python3 domains/voice/make_stage_prompts.py stage-3 round-3`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`.
- What changed since round 2: [`../round-2/results.md`](../round-2/results.md).

Scoring as round 1: items that two or three raters put out of the area are left out, then `tools/kappa.py` on the rest. Pass (J23): Fleiss' κ ≥ 0.6 on every facet and the openai-gemini pair ≥ 0.6.
