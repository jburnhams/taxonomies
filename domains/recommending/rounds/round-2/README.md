# Recommending stage 1, round 2: agreement test kit

**In one line**: round 2 runs the three raters on the 50 held-out items with round 1's fixes, and runs a fresh name
test of all 61 labels, 15 of them new.

**What changed since round 1** ([`../round-1/results.md`](../round-1/results.md)):
- **Rules**:
  - an order for the "strongest" evidence;
  - a correction is `proposal` unless it quotes a measured result;
  - a method or formula stated without proof or data is `account`;
  - a model comparison on a media dataset is `any`.
- **Glossary**: 15 relabels after the name test, and the scope fixes to `proposal`, `account` and `media`.

## Files

- [`items.csv`](./items.csv): the held-out items `h01`-`h50` from [`../../samples.md`](../../samples.md). No rater
  has seen them.
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`:
  - seeds 71-73;
  - regenerate with `python3 make_prompts.py`, which reads the glossary at `KIT`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`, as in round 1.
- [`name-test/prompt.md`](./name-test/prompt.md): all 61 current labels in alphabetical order. Replies go in
  `name-test/guesses-openai.md` and `name-test/guesses-gemini.md`. The readers must not have seen round 1's prompt.

## Running

As in round 1 ([`../round-1/README.md`](../round-1/README.md)):
- **Claude**: `claude -p`.
- **OpenAI**: `codex exec`, effort high.
- **Gemini**: through Antigravity if its quota is back. Otherwise use strata-models' Gemini route, the same model as
  round 1's Gemini (`gemini-3.8-flash`, thinking high). The paid key is the last resort (Jonathan, 2026-11-30).

Each rater gets a new empty folder holding only its prompt. Check that each answer file has 50 rows and uses only
listed values.

## Scoring

```
R=domains/recommending/rounds/round-2/answers
python3 tools/kappa.py $R/{claude,openai,gemini}.csv
python3 tools/kappa.py $R/{openai,gemini}.csv --ref $R/claude.csv
```

**Pass (J23)**: Fleiss' κ ≥ 0.6 on each facet, and the openai-gemini pair's κ ≥ 0.6 on each.

**Name test (T9)**: at least 80% of labels pass with both readers.
