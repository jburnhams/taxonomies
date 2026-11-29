# Learning stage 1, round 2: agreement test kit

**In one line**: the three-rater test on the 45 held-out items `h01`-`h45`, the name test
for the five labels changed after round 1 and the three terms added for T10, and how to
score both.

**In plain words**: the same three models sort 45 items no one has read yet, using the
definitions as they stand after round 1. Two readers guess the eight new or changed labels.
This is the last round (method v1.1 M2: the held-out sample is kept for it).

Same as [round 1](../round-1/README.md) in every other way: the same three models, commands
and rules for a clean run (method v1.1 M6). The seeds are 71-73. Two rules in the prompt
changed after round 1 ([`../round-1/results.md`](../round-1/results.md)): `subject` is exempt
from the first-named rule, so an item naming two subjects is `cross-subject`, and a topic
doc's heading does not name the item's learners.

## Files

- [`items.csv`](./items.csv): `h01`-`h45` from [`../../samples.md`](../../samples.md).
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: regenerate with `python3 make_prompts.py`.
- `answers/<rater>.csv` (header `id,area,subject,authority,population,note`) and `answers/<rater>-raw.md`.
- [`name-test/prompt.md`](./name-test/prompt.md): 8 labels, replies in `name-test/guesses-openai.md` and `name-test/guesses-gemini.md`.

## Scoring

```
R=domains/learning/rounds/round-2/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
python3 tools/kappa.py $R/{openai,gemini}.csv --ref $R/claude.csv
```

Pass as round 1 (J23, T9). Then count the items per value across both rounds (M3): any value
under five gets probe items (M9, J34).
