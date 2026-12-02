# Learning taxonomy stage 2e, round 1 (`inclusion-role` extension & broader-domain T9 name test): results

**In one line**: after extending the Stage 2 `inclusion-role` facet from 5 to 6 values by adding `optional-track` (opt-in, learner- or family-specific curriculum pathways such as heritage/second languages or denominational RE) and adding five broader whole-child learning domain terms (`psed`, `religious-education`, `additional-language`, `drama`, `practical-life`) while keeping Stage 1 `subject` at T6's 12-value cap, `inclusion-role` was revalidated across **30 fresh, unseen held-out items** (5 per value satisfying T8 and J34/M9, zero overlap with `stage2-round-1` or `glossary.md` examples/near misses) in a 3-family agreement round and passed T7/T8/J23/J34 with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**. All six new labels also passed the **T9 fresh-reader name test** across two non-Claude model families (**6/6 = 100%**).

## Why this round was run

Expanding `learning-research` beyond England's 10 compulsory KS1 National Curriculum subjects added five broader whole-child learning domains (`psed`, `religious_education`, `languages`, `drama`, `practical_life`) and two optional learner-custom tracks (Irish `Gaeilge` L2 for English-L1 learners, and Catholic RE). Extending `inclusion-role` with `optional-track` cleanly separates selectable family/learner pathways from general `breadth-enrichment`, while recording the five broader domains as approved glossary terms preserves T6's 12-value cap on Stage 1 `subject`.

## Agreement (T7 / T8 / J23 / J34)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 700/720/740). None of the 30 items (`e01`–`e30`) appeared in `stage2-round-1` or in `glossary.md` examples/near misses (e.g. `optional-track` items test Welsh L2, Jewish Cheder, Mandarin L2, Islamic Studies and Scottish Gaelic rather than Irish L2 or Catholic RE).

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | T8 / J23 / J34 (≥ 30 items, ≥ 5/value, κ ≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `inclusion-role` | 30 fresh items (`e01`–`e30`: 5 per value across all 6 values) | 100% (30/30) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent non-Claude fresh readers (OpenAI `gpt-6.2-sol` in `name-test/openai.md` and Gemini independent subagent in `name-test/gemini.md`) guessed each proposed label without seeing its definition:

| Term ID | Label | OpenAI guess | Gemini guess | T9 result |
|---|---|---|---|---|
| `optional-track` | `optional track` | Elective pathway that schools or learners can choose to follow | Elective or non-mandatory curriculum pathway chosen alongside core subjects | Pass (2/2) |
| `psed` | `personal social development` | Helps children manage emotions, build relationships and grow in confidence | Emotional well-being, self-awareness, interpersonal relationships and social skills | Pass (2/2) |
| `religious-education` | `religious education` | Introduces children to religious and nonreligious beliefs, practices and traditions | Instruction about world religions, beliefs, values, ethics and moral traditions | Pass (2/2) |
| `additional-language` | `additional language` (tested as `additional languages`, singularised per T3) | Introduces children to languages beyond the main language of instruction | Study of languages beyond a student's primary language of instruction | Pass (2/2) |
| `drama` | `drama` | Develops expression and storytelling through imaginative play, role-play and performance | Creative and expressive learning through role-play, storytelling, acting and performance | Pass (2/2) |
| `practical-life` | `practical life` | Builds independence through everyday activities such as pouring, dressing and tidying | Hands-on everyday living skills (self-care, caring for environment, daily tasks) | Pass (2/2) |

## Outcome

- `optional-track` promoted to `approved` on `inclusion-role` (6 values total, well within T6's 12-value cap).
- All five broader learning domain terms (`psed`, `religious-education`, `additional-language`, `drama`, `practical-life`) approved in `glossary.md` (129 approved terms total in `domains/learning`).
- Ready to sync `optional-track` into `learning-research/curriculum/schema/node.schema.json` and re-tag the Irish L2 and Catholic RE custom tracks.
