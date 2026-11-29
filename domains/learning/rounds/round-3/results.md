# Learning stage 1, round 3: results (probe round, quoted items)

**In one line**: the 37 quoted items fill `science`, `oral-language` and `school-age`, but
give no item at all to `practice`, `engagement`, `governance` or `adult`, so those four get
written probe items (M9 step 2). Fleiss' κ is 0.97 on `area`, 0.71 on `subject`, 0.88 on
`authority` and 0.95 on `population` (indicative, J34).

Run on omarchy on 2026-11-29 (kit `1e2b363`, answers `732e089`), with the raters, commands
and clean-run rules of [round 1](../round-1/results.md). All three CSVs were well formed on
the first run. `make_prompts.py` now reads the glossary and facets at the kit commit, so a
rerun gives the prompts the raters saw.

## Scores (`tools/kappa.py`, 37 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 97% | 0.97 | 0.96 | 1.00 | 0.96 |
| subject | 81% | 0.71 | 0.78 | 0.63 | 0.73 |
| authority | 86% | 0.88 | 0.93 | 0.89 | 0.82 |
| population | 95% | 0.95 | 0.92 | 1.00 | 0.92 |

Every κ is ≥ 0.6, the J23 line, but a probe round is not a test of the population, so this
is recorded, not counted as a pass (J34). No item is `SPLIT` on any facet.

## Disagreements (claude / openai / gemini → majority, M5)

- `q11` area: instruction / content / instruction → instruction (Ofsted's science report).
- `subject`, seven items, all `science` against `cross-subject`:
  - The science topic's own rules, where only the bracketed heading names science: `q28`
    (children's ideas resist change), `q33` (distractors as named misconceptions), `q34`
    (no retrieval while a misconception is live). Claude says `cross-subject`; the other
    two say `science`.
  - Items that name science and vocabulary: `q19` and `q29` (Claude and OpenAI:
    `cross-subject`, two subjects named; Gemini: `science`), `q35` (the same).
  - `q09`: EEF's primary science report, which asks for science vocabulary (OpenAI:
    `cross-subject`).
- `authority`: `q05` statute / guidance / statute (Scotland's Curriculum for Excellence,
  which is non-statutory in law); `q14` and `q28` guidance / guidance / research (Harlen's
  big ideas, an expert group); `q15` research / review / research (expertise reversal);
  `q31` guidance / guidance / review.
- `population`: `q08` and `q11` mixed-age / unstated / mixed-age (Wales's progression
  steps, Ofsted's school visits).

**Pattern**: the round's one weak facet is `subject`, and every split is one question: does
a rule stated inside the science topic, or a subject's own vocabulary, count as `science`?
Two revisions for the next round (M8):

1. **The bracketed heading does not name the subject.** As for `population` since round 2,
   the doc and heading in brackets set the doc's scope; `subject` is what the item's own
   text names. That settles `q28`, `q33` and `q34` as `cross-subject`, and keeps `q35`
   ("science senses") as `science`.
2. **A subject's own vocabulary is that subject.** "Science words" is science, not two
   subjects; `oral-language` is talk and vocabulary in general. That settles `q19`, `q29`
   and `q35` as `science`. Added as a near miss to `oral-language` in the glossary.

## Spread across rounds 1 to 3 (majority label, 127 items; M3 asks for five per value)

| Facet | Round 3 | Rounds 1-3 |
|---|---|---|
| area | content 17, instruction 11, assessment 7, learner-model 1, sequencing 1 | content 45, instruction 29, assessment 17, sequencing 12, evaluation 6, learner-model 6, **practice 4, engagement 4, governance 4** |
| subject | science 27, cross-subject 6, oral-language 4 | cross-subject 54, science 27, maths 23, literacy 15, oral-language 8 |
| authority | statute 12, review 9, proposal 7, guidance 6, research 3 | review 29, statute 28, guidance 25, research 26, proposal 19 |
| population | unstated 13, mixed-age 12, school-age 9, early-years 3 | unstated 55, mixed-age 31, early-years 25, school-age 13, **adult 2**, Unsorted 1 |

Bringing in the later key stages filled the three light values the curriculum could fill:
`science` (0 to 27), `oral-language` (4 to 8) and `school-age` (4 to 13). The four still
short are not curriculum values. `practice`, `engagement` and `governance` are parts of the
work and `adult` is a population; learning-research has fewer than five items on each because
most of its evidence on them sits inside topic docs, not as sources of their own. They get
written probe items in [`../../probes/`](../../probes/README.md) (M9 step 2) and a probe
round 4.
