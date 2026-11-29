# Learning stage 1, round 1: results

**In one line**: all four facets pass J23. Fleiss' κ is 0.96 on `area`, 0.85 on `subject`,
0.98 on `authority` and 0.91 on `population`; the non-Claude pair scores 0.97, 0.84, 0.97 and
0.90. Every item has a majority on every facet, so none goes to **Unsorted** (T7).

Run on omarchy on 2026-11-29 (kit `12acbe3`, answers `2cf8374`). The three raters were
Claude Opus 5.5 (`claude -p`), GPT-6.2-Astra (`codex exec`, effort high) and Gemini 4
Carbon High (`agy -p`). Each ran in a new empty folder with only its prompt (method v1.1
M6). Run details are at the top of each `answers/<rater>-raw.md`. All three CSVs were well
formed on the first run. The CLIs' own system prompts and the user's global
`~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` could not be removed; they say nothing about
taxonomies.

## Scores (`tools/kappa.py`, 45 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 96% | 0.96 | 0.95 | 0.97 | 0.97 |
| subject | 84% | 0.85 | 0.84 | 0.87 | 0.84 |
| authority | 98% | 0.98 | 1.00 | 0.97 | 0.97 |
| population | 91% | 0.91 | 0.90 | 0.93 | 0.90 |

Pass (J23): every Fleiss' κ is ≥ 0.6, and every openai-gemini κ is ≥ 0.6.

## Disagreements (claude / openai / gemini → majority, M5)

- `r22` area: instruction / practice / practice → practice (EEF KS2-3 maths guidance; the
  quoted line is quick retrieval of facts).
- `r27` area: content / assessment / content → content (a Give-N round proposed as a new skill).
- `r09`, `r24`, `r28` subject: cross-subject / maths / cross-subject → cross-subject.
- `r16`, `r21` subject: maths / maths / cross-subject → maths.
- `r23` subject: cross-subject / maths / maths → maths.
- `r45` subject: cross-subject / oral-language / oral-language → oral-language (a vocabulary
  experiment).
- `r13` authority: review / review / research → review.
- `r01` population: early-years / unstated / unstated → unstated (Letters and Sounds names
  phases, not stages).
- `r15`, `r27` population: unstated / early-years / unstated → unstated.
- `r24` population: unstated / unstated / mixed-age → unstated.

**Pattern**: 6 of the 7 `subject` disagreements are maths against cross-subject on items that
name two subjects (numeracy and literacy) or name maths only as the main case. The prompt's
rule "if an item names several things, classify the first one named" pulled raters to the
first subject, against `cross-subject`'s definition ("holds for several"). The fix is a near
miss on `cross-subject` (two subjects named is `cross-subject`, whichever comes first), and a
later round's prompt should exempt `subject` from the first-named rule. On `population`,
OpenAI twice took a topic doc's heading ("to the end of KS1") as the item's learners;
`unstated` now says a heading sets the doc's scope, not the item's learners.

## Spread (majority label per item, T7 and M3)

| Facet | Items per value |
|---|---|
| area | content 14, instruction 10, assessment 7, sequencing 4, learner-model 3, evaluation 3, practice 2, engagement 1, governance 1 |
| subject | cross-subject 17, maths 14, literacy 10, oral-language 4, science 0 |
| authority | review 12, research 10, guidance 9, statute 9, proposal 5 |
| population | unstated 22, early-years 10, mixed-age 9, school-age 3, adult 1 |

Ten values have fewer than five items (M3), and `science` has none. The round passes on
agreement, but it does not yet show that the thin values can be applied. Next: round 2 on the
held-out sample (`h01`-`h45`, [`../../samples.md`](../../samples.md)) with the fixes above,
then probe items (M9, J34) for any value still under five across both rounds.
