# Visual stage 1, round 1: agreement test kit

**In one line**: everything three raters need for round 1 of the visual taxonomy's stage 1, the name test for its
53 labels, and how to score both.

**In plain words**: three models from three families each sort the same 50 fresh items (sources and findings from
visual-research) using only the definitions, without seeing each other's answers. Separately, two readers guess
what each label means from the label alone.

Tests facet set A (`task`, `grounding`, `evidence`; [`../../facets.md`](../../facets.md)), chosen by Jonathan
2026-11-30, after the step 5 rules. Same three model families as `learning`'s and `recommending`'s rounds. 50 items:
method v1.1 M3 asks at least 5 per value of the largest facet, and `task` has 8 values. Item text is copied from
the private repo by Jonathan's choice (2026-11-30).

## Files

- [`items.csv`](./items.csv): the 50 round-1 items `r01`-`r50` from [`../../samples.md`](../../samples.md).
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: the same prompt with values and definitions in a
  different order for each rater (spec T8, seeds 61-63). Self-contained: send the whole file as the only input.
  Regenerate with `python3 make_prompts.py` (`KIT` pins the kit commit, so reruns read that version).
- `answers/<rater>.csv`: each rater's answers, header `id,task,grounding,evidence,note`; `answers/<rater>-raw.md`:
  the full reply and run details.
- [`name-test/prompt.md`](./name-test/prompt.md): the T9 name test, labels in alphabetical order. Replies go in
  `name-test/guesses-openai.md` and `name-test/guesses-gemini.md` (two non-Claude readers).

## Running the raters (on omarchy)

As `recommending`'s round 1 ([`../../../recommending/rounds/round-1/README.md`](../../../recommending/rounds/round-1/README.md)):
a new empty directory per rater holding only its prompt, read-only, tools and web off where the CLI allows, the
whole prompt as the only input, the strongest model at high effort. Record route, version, model, effort, date and
tokens at the top of each raw file. Check 50 rows with the ids in `items.csv` and only the listed values.

## Scoring

From the repo root:

```
R=domains/visual/rounds/round-1/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
python3 tools/kappa.py $R/{openai,gemini}.csv --ref $R/claude.csv
```

Pass (J23): Fleiss' κ ≥ 0.6 on each facet, and the openai-gemini pair κ ≥ 0.6 on each.

Name test: a label passes when both readers' guesses fit its definition; at least 80% must pass (T9).
