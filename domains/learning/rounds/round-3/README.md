# Learning stage 1, round 3: probe round on quoted items (M9 step 1)

**In one line**: the three raters sort the 37 items learning-research gained after stage 1's
population was drawn (`d6e1959`). This shows whether the seven thin values can be applied.
It is indicative, not a test of agreement on the population (M9, J34).

**In plain words**: after rounds 1 and 2, seven values had fewer than five items: `practice`,
`engagement`, `governance`, `oral-language`, `science`, `school-age` and `adult`. Jonathan
asked to bring in later key stages for the light subjects. The 13 new sources, three
browser-fetched papers and the new science and oral-language sections give 37 items no one
has sorted. All are taken, drawn by [`../../probes/quote.py`](../../probes/quote.py) with
`sample.py`'s own rules from learning-research `2c13025`. None is picked for a value, so the
round does not tell the raters what it is testing. Values still short after this round get
written probe items (M9 step 2).

Same raters, commands and rules as [round 2](../round-2/README.md). The seeds are 81-83.

## Files

- [`items.csv`](./items.csv): `q01`-`q37` from [`../../probes/quoted.csv`](../../probes/quoted.csv).
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: regenerate with `python3 make_prompts.py`.
- `answers/<rater>.csv` (header `id,area,subject,authority,population,note`) and `answers/<rater>-raw.md`.

## Scoring

```
R=domains/learning/rounds/round-3/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
```

Indicative: a value passes its probe when at least one item has a two-of-three majority on
it. A value whose probes split or go to a neighbour returns to revision (M8).
