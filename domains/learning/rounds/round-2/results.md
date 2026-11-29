# Learning stage 1, round 2: results

**In one line**: all four facets pass J23 again, on the 45 held-out items. Fleiss' κ is 0.93
on `area`, 0.94 on `subject`, 0.94 on `authority` and 0.83 on `population`; the non-Claude
pair scores 0.92, 0.91, 0.92 and 0.80. One item (`h22`) has no majority on `population` and
goes to **Unsorted** (T7 allows up to three).

Run on omarchy on 2026-11-29 (kit `4f40985`, answers `645aac3`). It used the same raters,
commands and clean-run rules as [round 1](../round-1/results.md). All three CSVs were well
formed on the first run.

## Scores (`tools/kappa.py`, 45 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 91% | 0.93 | 0.95 | 0.92 | 0.92 |
| subject | 96% | 0.94 | 0.95 | 0.95 | 0.91 |
| authority | 93% | 0.94 | 1.00 | 0.92 | 0.92 |
| population | 84% | 0.83 | 0.86 | 0.84 | 0.80 |

Pass (J23): every Fleiss' κ is ≥ 0.6, and every openai-gemini κ is ≥ 0.6. `subject` rose
from 0.85 to 0.94 once it was exempt from the first-named rule.

## Disagreements (claude / openai / gemini → majority, M5)

- `h05` area: content / assessment / content → content (the EYFS, judged once at the end).
- `h22` area: practice / practice / content → practice.
- `h30` area: assessment / assessment / content → assessment (the UN's proficiency framework).
- `h38` area: content / instruction / instruction → instruction.
- `h28` subject: maths / maths / cross-subject → maths.
- `h45` subject: cross-subject / maths / cross-subject → cross-subject.
- `h15` authority: statute / statute / guidance → statute (the US Common Core).
- `h43` authority: statute / statute / guidance → statute.
- `h18` authority: research / research / review → research.
- `h12`, `h20` population: early-years / unstated / early-years → early-years.
- `h04`, `h32`, `h42` population: unstated / unstated / mixed-age → unstated.
- `h45` population: unstated / mixed-age / mixed-age → mixed-age.
- `h22` population: mixed-age / unstated / early-years → **SPLIT**, to Unsorted (KS1
  spelling, read from the English programmes of study, which cover KS1 and KS2).

**Pattern**: on `population`, OpenAI chose `unstated` four times where the item names
learners by a curriculum's own label (EYFS, "children who recite to ten") rather than an
age. Gemini chose `mixed-age` three times for reviews that name classrooms or children
without a stage. Both readings are allowed by the current wording, so `population` is the
facet to watch. On `authority`, Gemini twice read another country's statutory standards as
`guidance` because they do not bind Flashtap. `statute` now has a near miss for that case.

## Spread across rounds 1 and 2 (majority label, 90 items; M3 asks for five per value)

| Facet | Items per value |
|---|---|
| area | content 28, instruction 18, sequencing 11, assessment 10, evaluation 6, learner-model 5, practice 4, engagement 4, governance 4 |
| subject | cross-subject 48, maths 23, literacy 15, oral-language 4, science 0 |
| authority | research 23, review 20, guidance 19, statute 16, proposal 12 |
| population | unstated 42, early-years 22, mixed-age 19, school-age 4, adult 2, Unsorted 1 |

Seven values are still under five: `practice`, `engagement`, `governance`, `oral-language`,
`science`, `school-age` and `adult`. Both fresh samples are used up, so these values get probe items and a probe round (M9, J34).
