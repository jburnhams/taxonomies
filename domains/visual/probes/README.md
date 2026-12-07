# Visual stage 1: probe items (M9)

**In one line**: written test items for the five values with fewer than five items after rounds 1 and 2.

- **Quoted items**: none. Everything in visual-research was already in stage 1's population (`809bbd5`).
- **Drafts**: [`make_drafts.py`](./make_drafts.py) writes [`drafts.csv`](./drafts.csv) (60: 30 targets, 30 near
  misses) and [`revised.csv`](./revised.csv) (10), and checks each source passage is verbatim in visual-research.
- **Judges**: [`make_judge_prompt.py`](./make_judge_prompt.py); answers in `judgements/` and `judgements-2/`.
- **Rule, fixed in advance**: a draft is on the shortlist when two of three judges mark it `faithful` and `plain`.
  No revision pass in round 3; judges and raters ran together, as in `recommending`.
