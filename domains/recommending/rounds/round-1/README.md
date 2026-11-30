# Recommending stage 1, round 1: agreement test kit

**In one line**: everything three raters need for round 1 of the recommending taxonomy's stage 1, the name test
for its 61 labels, and how to score both.

**In plain words**: three models from three families each sort the same 50 fresh items (sources and findings
from recommending-research) using only the definitions, without seeing each other's answers. Separately, two
readers guess what each label means from the label alone.

Tests facet set A (`area`, `use`, `evidence`; [`../../facets.md`](../../facets.md)), chosen by Jonathan
2026-11-30, after the step 5 fixes. Same three model families as `learning`'s rounds. 50 items: method v1.1 M3
asks at least 5 per value of the largest facet, and `area` has 10 values. Item text is copied from the private repo by Jonathan's choice (2026-11-29).

## Files

- [`items.csv`](./items.csv): the 50 round-1 items `r01`-`r50` from [`../../samples.md`](../../samples.md).
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: the same prompt with values and definitions in a
  different order for each rater (spec T8, seeds 61-63). Self-contained: send the whole file as the only input.
  Regenerate with `python3 make_prompts.py` (set `KIT` to the kit commit first, so reruns read that version).
- `answers/<rater>.csv`: each rater's answers, header `id,area,use,evidence,note`; `answers/<rater>-raw.md`: the
  full reply and run details.
- [`name-test/prompt.md`](./name-test/prompt.md): the T9 name test, labels in alphabetical order. Replies go in
  `name-test/guesses-openai.md` and `name-test/guesses-gemini.md`.

## Running the raters (on omarchy, through each vendor's CLI)

As `learning`'s round 1 ([`../../../learning/rounds/round-1/README.md`](../../../learning/rounds/round-1/README.md),
method v1.1 M6): a new empty directory per rater holding only its prompt, read-only, tools and web off where the
CLI allows, the whole prompt as the only input, the strongest model at high effort. Record CLI, version, model,
effort, date and tokens at the top of each raw file. Check 50 rows with the ids in `items.csv` and only the
listed values.

**Third rater (2026-11-30)**: Antigravity's `gemini-4-carbon-high` refused both runs with a 429 quota error (reset
in about 72 h), so Jonathan chose on 2026-11-30 to finish the round with another route instead of waiting: through
strata-models, from any family but Anthropic's and OpenAI's, with the paid Gemini key as the last resort. Mistral
Large 4 (NVIDIA NIM, free, on a seed-64 prompt) failed on all three calls (the connection closed once, and two calls timed out at 600 s). The rater is therefore
`gemini-3.8-flash` at thinkingLevel high through strata-models' AI Studio route, on the unchanged `prompt-gemini.md`
(seed 63); the free key answered 503, so both calls fell through to the paid key ($0.14 in all; a `gemini-4-argon` call on the paid key,
started before the last-resort rule was clear and then cancelled, cost $0.34 more and its answer was not used). Run details are
at the top of `answers/gemini-raw.md` and `name-test/guesses-gemini.md`.

## Scoring

From the repo root:

```
R=domains/recommending/rounds/round-1/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
python3 tools/kappa.py $R/{openai,gemini}.csv --ref $R/claude.csv
```

Pass (J23): Fleiss' κ ≥ 0.6 on each facet, and the openai-gemini pair κ ≥ 0.6 on each.

Result ([`kappa.txt`](./kappa.txt)): Fleiss' κ area 0.95, use 0.78, evidence 0.81; openai-gemini area 0.95,
use 0.72, evidence 0.77. J23 passes on all three facets. The name test (T9) is not scored yet.

Name test: a label passes when both readers' guesses fit its definition; at least 80% must pass (T9).
