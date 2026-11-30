# Recommending stage 1, round 3: probe round (M9)

**In one line**: the three raters sort 24 items written or quoted to probe `records` and `small-study`, the two values
under five items after rounds 1 and 2. The round is indicative (M9, J34), not a test of agreement.

**Where the items come from** ([`../../probes/README.md`](../../probes/README.md)):
- 8 quoted items, which are every new item in recommending-research since the population was drawn;
- 16 written drafts, of which half are near misses that belong to a neighbouring value.

They are shuffled (seed 113) and renumbered `p01`-`p24`, and raters see only `id`, `item` and `from`.
[`../../probes/round-3-key.csv`](../../probes/round-3-key.csv) maps each item back to its source. Raters never see it.

Same raters, commands and rules as [round 2](../round-2/README.md). The seeds are 131-133.

## Files

- [`items.csv`](./items.csv), plus `prompt-claude.md`, `prompt-openai.md` and `prompt-gemini.md`. Regenerate them with
  `python3 make_prompts.py` (`KIT` pinned).
- `answers/<rater>.csv` (header `id,area,use,evidence,note`) and `answers/<rater>-raw.md`.

## Scoring (fixed before the answers are read)

Only drafts on the judges' shortlist count, and quoted items always count.

- **A target passes** when two of the three raters give it its value.
- **A near miss passes** when the majority gives it something other than the thin value it sits next to.
- **A value is filled** when the passing targets and quoted items bring it to five across rounds 1-3.
- **A value returns to revision (M8)** if its probes split or go to a neighbour.
