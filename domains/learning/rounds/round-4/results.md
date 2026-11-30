# Learning stage 1, round 4: results (probe round, written items)

**In one line**: all 26 shortlisted probes land where they were written to. The 14 targets
get their value from all three raters, and the 12 near misses go to the neighbour they were
written for. That brings `practice`, `engagement`, `governance` and `adult` to five items or
more, so every value in stage 1 now has at least five (M3). Fleiss' κ over all 32 items is
0.96 on `area`, 0.74 on `subject`, 0.94 on `authority` and 1.00 on `population`
(indicative, J34).

Run on omarchy on 2026-11-29 (kit `7531e38`, answers `3fb2de4`), at the same time as the
judges' second pass, with the raters, commands and clean-run rules of
[round 1](../round-1/results.md). All three CSVs were well formed on the first run. The
[shortlist](../../probes/shortlist.md) was fixed from pass 2 and committed (`48d83af`) before
these answers were read. `make_prompts.py` is pinned to the kit, and a rerun gives the same
prompts.

## Scores (`tools/kappa.py`, all 32 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 97% | 0.96 | 0.96 | 0.96 | 0.96 |
| subject | 97% | 0.74 | 0.66 | 0.66 | 1.00 |
| authority | 94% | 0.94 | 0.90 | 0.90 | 1.00 |
| population | 100% | 1.00 | 1.00 | 1.00 | 1.00 |

`subject` is 97% unanimous, but nearly every item is `cross-subject`, so one disagreement
moves κ a long way. Since round 3, `subject` no longer counts the bracketed heading, and this
round has no science-vs-cross-subject split.

## Disagreements (claude / openai / gemini → majority, M5)

- `w29` area: evaluation / engagement / learner-model → **SPLIT**. This is half-life
  regression's next-day activity gain. It is a near miss for `adult` on `population`, where
  all three said `unstated`, so the split does not affect what the probe tests. It is
  shortlisted, and its `area` is recorded as Unsorted for this round.
- `w22` subject: literacy / cross-subject / cross-subject → cross-subject (GraphoGame, a
  reading game, with an adult beside the child).
- `w03`, `w19` authority: research / review / review → review (fixed vs expanding gaps from two
  papers; UNESCO's report).

## The probes (shortlist only)

| Value (facet) | Targets that got it | Near misses that went to their neighbour |
|---|---|---|
| `practice` (area) | 4 of 4 (`w01`-`w04`) | 2 of 2: `w06` to `sequencing`, `w07` to `instruction` |
| `engagement` (area) | 2 of 2 (`w10`, `w11`) | 2 of 2: `w13` to `instruction`, `w14` to `governance` |
| `governance` (area) | 4 of 4 (`w16`-`w19`) | 4 of 4: `w20`, `w21`, `w22`, `w32` to `engagement` |
| `adult` (population) | 4 of 4 (`w23`-`w26`) | 4 of 4: `w27`, `w28` to `mixed-age`, `w29`, `w30` to `unstated` |

Every target was unanimous, and so was every near miss on the facet it tests.

## Spread across rounds 1 to 4 (majority label; M3 asks for five per value)

The four values this round was for:

| Value | Rounds 1-3 | Round 4 (shortlisted targets) | Total |
|---|---|---|---|
| `practice` | 4 | 4 | 8 |
| `engagement` | 4 | 2 | 6 |
| `governance` | 4 | 4 | 8 |
| `adult` | 2 | 4 | 6 |

With [round 3](../round-3/results.md)'s `science` 27, `oral-language` 8 and `school-age`
13, every value of the four facets now has at least five items. Probe rounds are indicative:
they show that each value can be applied. Agreement on the population is rounds 1 and 2,
which passed J23.
