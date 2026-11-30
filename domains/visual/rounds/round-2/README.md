# Visual stage 1, round 2: agreement test kit

**In one line**: round 2 runs the three raters on the 50 held-out items with round 1's fixes, and a fresh name test
of all 53 labels, four of them new.

**What changed since round 1** ([`../round-1/results.md`](../round-1/results.md)):
- **Rules**: method results take the method's task; datasets and licences take the task they serve; `none` only
  when no image of a subject is involved; a stated measured number is `benchmark`; corrections and conclusions are
  `proposal` unless they quote a measured result; `theory` only when the item gives the proof.
- **Glossary**: four relabels after the name test (`description only`, `storage`, `real degraded photos`,
  `false detail`; IDs kept) and scope notes on `evaluation`, `none`, `account`, `proposal` and `theory`.

## Files

- [`items.csv`](./items.csv): the 50 held-out items `h01`-`h50` from [`../../samples.md`](../../samples.md).
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: seeds 61-63, as round 1. Regenerate with
  `python3 make_prompts.py` (`KIT` pins the kit commit).
- `answers/<rater>.csv` and `answers/<rater>-raw.md`, as round 1.
- [`name-test/prompt.md`](./name-test/prompt.md): all 53 labels; replies in `name-test/guesses-openai.md` and
  `name-test/guesses-gemini.md`.

Run and score as [round 1](../round-1/README.md), with `round-2` in the paths. Gemini runs through strata-models on
the paid key with `max_tokens` 64,000 (Jonathan, 2026-11-30).
