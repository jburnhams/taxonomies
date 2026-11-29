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

## Pass 2 and the shortlist (`judgements/*-2.csv`, kit `7531e38`, answers `c69c106`)

`judge-prompt-2.md` (seed 92) sent the 32 revised drafts to the same three judges, with no
reruns. [Round 4](../rounds/round-4/README.md) ran at the same time (answers `3fb2de4`). This
shortlist was fixed from pass 2 and committed before round 4's answers were read.

Two of three judges passed 26 of 32 (pass 1: 14). The shortlist keeps all of them, so
ranking by `ambiguous` (the sum of the three scores, 3 to 9) is recorded but cuts nothing.
Targets kept: practice 4, engagement 2, governance 4, adult 4; near misses
12 of 26 (46%, about half as M9 asks).

| Draft | Kind | claude faithful / plain / ambiguous | openai | gemini | Pass | Ambiguous (sum) | Shortlist |
|---|---|---|---|---|---|---|---|
| w01 | target `practice` | yes / yes / 2 | yes / no / 2 | yes / yes / 2 | 2 | 6 | **kept** |
| w02 | target `practice` | yes / yes / 2 | yes / yes / 2 | no / yes / 2 | 2 | 6 | **kept** |
| w03 | target `practice` | yes / yes / 2 | yes / yes / 2 | yes / yes / 2 | 3 | 6 | **kept** |
| w04 | target `practice` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w05 | near `practice` | yes / yes / 2 | yes / no / 3 | no / yes / 2 | 1 | 7 | dropped |
| w06 | near `practice` | yes / yes / 2 | yes / no / 2 | yes / yes / 2 | 2 | 6 | **kept** |
| w07 | near `practice` | yes / yes / 2 | yes / yes / 2 | yes / yes / 2 | 3 | 6 | **kept** |
| w08 | near `practice` | yes / yes / 2 | yes / no / 3 | no / yes / 2 | 1 | 7 | dropped |
| w09 | target `engagement` | yes / yes / 2 | no / yes / 2 | no / yes / 2 | 1 | 6 | dropped |
| w10 | target `engagement` | yes / yes / 2 | yes / yes / 3 | yes / yes / 2 | 3 | 7 | **kept** |
| w11 | target `engagement` | yes / yes / 3 | yes / yes / 1 | yes / yes / 1 | 3 | 5 | **kept** |
| w12 | target `engagement` | yes / yes / 1 | yes / no / 1 | yes / no / 1 | 1 | 3 | dropped |
| w13 | near `engagement` | yes / yes / 2 | yes / no / 3 | yes / yes / 2 | 2 | 7 | **kept** |
| w14 | near `engagement` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 | 4 | **kept** |
| w15 | near `engagement` | yes / no / 2 | yes / no / 2 | yes / yes / 2 | 1 | 6 | dropped |
| w16 | target `governance` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 | 4 | **kept** |
| w17 | target `governance` | yes / yes / 1 | no / no / 1 | yes / yes / 1 | 2 | 3 | **kept** |
| w18 | target `governance` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w19 | target `governance` | yes / yes / 2 | yes / yes / 1 | yes / yes / 3 | 3 | 6 | **kept** |
| w20 | near `governance` | yes / yes / 2 | yes / yes / 2 | yes / yes / 2 | 3 | 6 | **kept** |
| w21 | near `governance` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w22 | near `governance` | yes / yes / 2 | yes / yes / 2 | yes / yes / 3 | 3 | 7 | **kept** |
| w23 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w24 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w25 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 | 4 | **kept** |
| w26 | target `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 1 | 3 | 3 | **kept** |
| w27 | near `adult` | yes / yes / 1 | yes / yes / 2 | yes / yes / 2 | 3 | 5 | **kept** |
| w28 | near `adult` | yes / yes / 1 | yes / yes / 1 | yes / yes / 2 | 3 | 4 | **kept** |
| w29 | near `adult` | yes / yes / 2 | yes / no / 2 | yes / yes / 2 | 2 | 6 | **kept** |
| w30 | near `adult` | yes / yes / 2 | yes / no / 3 | yes / yes / 3 | 2 | 8 | **kept** |
| w31 | near `engagement` | yes / no / 2 | yes / no / 3 | yes / no / 3 | 0 | 8 | dropped |
| w32 | near `governance` | yes / yes / 2 | yes / yes / 2 | yes / yes / 3 | 3 | 7 | **kept** |

**Shortlist**: `w01`, `w02`, `w03`, `w04`, `w06`, `w07`, `w10`, `w11`, `w13`, `w14`, `w16`, `w17`, `w18`, `w19`, `w20`, `w21`, `w22`, `w23`, `w24`, `w25`, `w26`, `w27`, `w28`, `w29`, `w30`, `w32`.
