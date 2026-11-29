# Probe drafts: judge passes and shortlist

## Pass 1 (`judgements/`, kit `f63cdf3`, answers `7032103`)

Both judges were strict: only `d07` passed both as faithful and plain. Their notes were
mostly the same: the drafts added a purpose, a rule or a detail the passage does not give.

| Draft | openai faithful / plain / ambiguous | gemini | Outcome |
|---|---|---|---|
| d01 | yes / yes / 2 | no / yes / 2 | revised (purpose clause cut) → r01 |
| d02 | no / yes / 1 | no / yes / 2 | revised (who tags the reason left open, "pair of drafts") → r02 |
| d03 | no / yes / 1 | no / yes / 1 | revised (no clip-marking rule; full word list) → r03 |
| d04 | yes / yes / 1 | no / yes / 1 | revised ("to measure his own consistency") → r04 |
| d05 | no / yes / 1 | no / yes / 1 | revised ("held-out" cut, "real take") → r05 |
| d06 | no / no / 2 | no / no / 2 | **dropped**: unfaithful (similarity and WER are among the deciders) and reads like a label boundary |
| d07 | yes / yes / 1 | yes / yes / 1 | kept → r07 |
| d08 | no / yes / 1 | no / yes / 2 | revised (no schedule, no "in both orders", "checked") → r08 |
| d09 | yes / no / 3 | no / no / 3 | revised (passage's own words: ceiling, floor, medium and recipient class) → r09 |

The one revision follows the judges' rewrites closely. `revised.csv` keeps the link to
each draft and passage: 5 on `jonathan`, 3 near misses, so the near-miss share stays above a third.

## Pass 2 and the shortlist

`judge-prompt-2.md` sends the 8 revised drafts to the same two judges. The rater round
(`../rounds/round-4/`) runs at the same time, and the shortlist is fixed from pass 2 before
its answers are read. Only shortlisted items are scored.
