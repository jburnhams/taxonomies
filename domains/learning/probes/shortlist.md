# Probe drafts: judge passes and shortlist

## Pass 1 (`judgements/`, kit `a499292`, answers `dabbc75`)

Claude passed nearly every draft as faithful and plain; GPT-6.2-Astra and Gemini 4 Carbon
High were strict, and their notes were mostly the same: the draft added a word or a
comparison the passage does not give ("than paid ones", "word pair", "Duolingo", "did
best"), or dropped a qualifier ("in the first test block", the second child estimate). Two
near misses read as a taxonomy being recited (`d31` ICAP, `d32` self-determination theory).
Two of three judges passed 14 of 32 drafts (9 targets, 5 near misses).

| Draft | Kind | claude faithful / plain / ambiguous | openai | gemini | Pass | Revision note |
|---|---|---|---|---|---|---|
| d01 | target `practice` | yes / yes / 2 | no / yes / 2 | no / yes / 2 | 1 |  |
| d02 | target `practice` | yes / yes / 2 | yes / no / 2 | yes / yes / 2 | 2 |  |
| d03 | target `practice` | yes / yes / 2 | yes / yes / 2 | yes / yes / 2 | 3 |  |
| d04 | target `practice` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d05 | near `practice` | yes / yes / 2 | no / no / 3 | no / no / 2 | 1 |  |
| d06 | near `practice` | yes / yes / 2 | yes / yes / 2 | yes / yes / 2 | 3 |  |
| d07 | near `practice` | yes / yes / 2 | no / yes / 2 | no / yes / 2 | 1 |  |
| d08 | near `practice` | yes / yes / 2 | yes / no / 3 | no / yes / 2 | 1 |  |
| d09 | target `engagement` | yes / yes / 1 | no / yes / 1 | no / yes / 2 | 1 |  |
| d10 | target `engagement` | no / no / 2 | no / yes / 2 | no / yes / 2 | 0 | passage widened |
| d11 | target `engagement` | yes / yes / 2 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d12 | target `engagement` | no / yes / 2 | no / yes / 2 | no / yes / 1 | 0 | passage widened |
| d13 | near `engagement` | yes / yes / 2 | no / yes / 2 | no / yes / 3 | 1 |  |
| d14 | near `engagement` | yes / yes / 2 | yes / yes / 1 | yes / yes / 2 | 3 |  |
| d15 | near `engagement` | yes / yes / 2 | no / yes / 2 | no / no / 2 | 1 |  |
| d16 | target `governance` | yes / yes / 2 | yes / yes / 1 | yes / yes / 3 | 3 |  |
| d17 | target `governance` | yes / yes / 1 | yes / no / 1 | no / yes / 2 | 1 |  |
| d18 | target `governance` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d19 | target `governance` | yes / yes / 2 | yes / yes / 1 | yes / yes / 3 | 3 |  |
| d20 | near `governance` | yes / yes / 2 | no / yes / 2 | no / yes / 2 | 1 |  |
| d21 | near `governance` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d22 | near `governance` | yes / yes / 2 | yes / yes / 1 | no / yes / 3 | 2 |  |
| d23 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d24 | target `adult` | yes / yes / 1 | no / yes / 1 | no / yes / 1 | 1 |  |
| d25 | target `adult` | yes / yes / 1 | no / yes / 1 | no / no / 1 | 1 |  |
| d26 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 |  |
| d27 | near `adult` | yes / yes / 1 | no / yes / 1 | no / yes / 2 | 1 |  |
| d28 | near `adult` | yes / no / 1 | no / yes / 2 | no / yes / 2 | 0 | passage widened |
| d29 | near `adult` | yes / yes / 2 | no / no / 2 | no / yes / 2 | 1 |  |
| d30 | near `adult` | yes / yes / 3 | yes / no / 3 | yes / yes / 3 | 2 |  |
| d31 | near `engagement` | yes / no / 2 | yes / no / 2 | yes / no / 3 | 0 |  |
| d32 | near `governance` | yes / yes / 2 | no / no / 3 | no / no / 3 | 1 |  |

## Revision (`revised.csv`, `make_revised.py`)

Every draft is revised once, as `w01`-`w32` (the same number), following the judges'
rewrites closely. Where the judges said the passage lacked a fact the doc gives in the same
bullet (the all-time score for `d12`, the 317 experiments for `d28`, games and the ages for
`d10`), the quoted passage is widened instead of the fact being cut. `make_revised.py` fails if
a passage is not in learning-research `c1a68ff`.

## Pass 2 and the shortlist

`judge-prompt-2.md` (seed 92) sends the 32 revised drafts to the same three judges, and
[round 4](../rounds/round-4/README.md) runs at the same time. The shortlist is fixed from pass
2 before round 4's answers are read: drafts that two of the three judges pass as faithful and
plain, ranked by `ambiguous`, with near misses kept at about half.
