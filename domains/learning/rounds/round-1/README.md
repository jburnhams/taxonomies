# Learning stage 1, round 1: agreement test kit

**In one line**: everything three raters need for round 1 of the learning taxonomy's stage 1,
the name test for its 51 labels, and how to score both.

**In plain words**: three models from three families each sort the same 45 fresh items
(sources and findings from learning-research) using only the definitions, without seeing each
other's answers. Separately, two readers guess what each label means from the label alone.

Tests facet set A (`area`, `subject`, `authority`, `population`; [`../../facets.md`](../../facets.md)),
chosen by Jonathan 2026-11-29. Same three models as voice's round 1 (Claude Opus 5.5,
GPT-6.2-Astra, Gemini 4 Carbon High). 45 items: method v1.1 M3 asks at least 5 per value of
the largest facet (`area`, 9 values). Item text is copied here from the private repo by
Jonathan's choice (2026-11-29, as for voice).

## Files

- [`items.csv`](./items.csv): the 45 round-1 items `r01`-`r45` from
  [`../../samples.md`](../../samples.md): item text and `from`.
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: the same prompt with values
  and definitions in a different order for each rater (spec T8, seeds 61-63). Each is
  self-contained: send the whole file as the only input. Regenerate with
  `python3 make_prompts.py`.
- `answers/<rater>.csv`: each rater's answers, header `id,area,subject,authority,population,note`.
  `answers/<rater>-raw.md`: the full reply and the run details.
- [`name-test/prompt.md`](./name-test/prompt.md): the T9 name test, 51 labels in
  alphabetical order. Replies go in `name-test/guesses-openai.md` and
  `name-test/guesses-gemini.md` (two non-Claude readers).

## Running the raters (on omarchy, through each vendor's CLI)

As voice's round 1 ([`../../../voice/rounds/round-1/README.md`](../../../voice/rounds/round-1/README.md),
method v1.1 M6): a new empty directory per rater holding only its prompt, read-only, tools
and web off where the CLI allows, the whole prompt as the only input, the strongest model
at high effort. Record CLI, version, model, effort, date and tokens at the top of each raw
file. Check 45 rows with the ids in `items.csv` and only the listed values. The name test
runs the same way for openai and gemini.

## Scoring

From the repo root:

```
R=domains/learning/rounds/round-1/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
python3 tools/kappa.py $R/{openai,gemini}.csv --ref $R/claude.csv
```

Pass (J23): Fleiss' κ ≥ 0.6 on each of the four facets, and the openai-gemini pair κ ≥ 0.6
on each. Name test: a label passes when both readers' guesses fit its definition; at least
80% must pass (T9).
