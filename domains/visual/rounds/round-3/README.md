# Visual stage 1, round 3: probe round (M9)

**In one line**: the three raters sort 60 written items that probe the five values with fewer than five items after
rounds 1 and 2. Indicative (M9), not a test of agreement. The same folder holds the name tests of 2026-12-07.

- [`items.csv`](./items.csv) (`p01`-`p60`), shuffled from [`../../probes/drafts.csv`](../../probes/drafts.csv)
  (30 targets, 30 near misses); [`../../probes/round-3-key.csv`](../../probes/round-3-key.csv) maps them back.
- `prompt-<rater>.md`: `python3 make_prompts.py` (`KIT` pinned). `answers/`, `runs/`, [`kappa.txt`](./kappa.txt).
- [`score.py`](./score.py): judges' shortlist, where each probe landed, totals per value.
- `name-test/` (the relabels "unmeasured claim" and "proof"), `name-test-2/` ("mathematical proof"),
  `name-test-3/` (the new entry "face observation").
