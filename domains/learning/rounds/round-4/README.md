# Learning stage 1, round 4: probe round on written items (M9 step 4)

**In one line**: the three raters sort the 32 revised probe drafts
([`../../probes/revised.csv`](../../probes/revised.csv)), written for `practice`,
`engagement`, `governance` and `adult`, the four values round 3 left under five items. Half
the drafts are near misses that belong to a neighbour. Only the drafts on the shortlist are
scored, and the round is indicative (M9, J34).

**In plain words**: the shortlist is fixed from the judges' second pass
([`../../probes/shortlist.md`](../../probes/shortlist.md)) before these answers are read. The
raters see every revised draft, so a dropped draft cannot be spotted by its absence. Items are
in a shuffled order (seed 104) with only `id`, `item` and `from`.

Same raters, commands and rules as [round 2](../round-2/README.md), and one rule changed
after [round 3](../round-3/results.md): the doc and heading in brackets do not name an item's
`subject`, and a subject's own vocabulary is that subject. The seeds are 101-103.

## Files

- [`items.csv`](./items.csv): `w01`-`w32`.
- `prompt-claude.md`, `prompt-openai.md`, `prompt-gemini.md`: regenerate with `python3 make_prompts.py`
  (`KIT` is pinned once the answers are in).
- `answers/<rater>.csv` (header `id,area,subject,authority,population,note`) and `answers/<rater>-raw.md`.

## Scoring

Indicative: a target passes when two of three raters give it its value; a near miss passes
when the majority gives it something other than the thin value it sits next to. A value is
filled when its shortlisted targets that pass bring it to five items across rounds 1-4. A value
whose probes split or go to a neighbour returns to revision (M8).
