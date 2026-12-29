# World stage 1: probe items (M9)

**In one line**: written test items for the values that round 1 left with fewer than five items: `condition` (0), `any-aspect` (1),
`passage`, `permitted-use` and `play-fact` (2 each).

- **Quoted items**: none. Our public text says little about play yet, and what it says was already in the population.
- **Drafts**: [`make_drafts.py`](./make_drafts.py) writes [`drafts.csv`](./drafts.csv) (36: 25 targets, 11 near misses) and
  checks each source passage is verbatim in its file.
- **Judges**: [`make_judge_prompt.py`](./make_judge_prompt.py); answers in `judgements/`, run records in `runs/`.
- **Rule, fixed before the judges ran**: a draft is on the shortlist when two of three judges mark it `faithful` and `plain`.
