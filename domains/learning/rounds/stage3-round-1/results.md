# Learning taxonomy stage 3, round 1 (`pedagogical-purpose`, `scoring-mode` & exercise-layer terms): results

**In one line**: Stage 3 adds the exercise-layer vocabulary separating curriculum content (`curriculum/`), implementation-agnostic task blueprints (`exercise`, `exercise-variant`, `platform-capability`), and concrete software or physical builds (`exercise-implementation`), together with two 6-value facets (`pedagogical-purpose` and `scoring-mode`). Both facets passed T7/T8/J23/J34 across **30 fresh, unseen zero-leakage items** (5 per value on BOTH facets simultaneously, zero overlap with `glossary.md` examples/near misses, verified directly via `tools/kappa.py`) with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**. All 16 new labels also passed the **T9 fresh-reader name test** across two non-Claude model families (**16/16 = 100%**).

## Agreement (T7 / T8 / J23 / J34)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 800/820/840). Scored directly with `python3 tools/kappa.py domains/learning/rounds/stage3-round-1/answers/{claude,openai,gemini}.csv`.

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | T8 / J23 / J34 |
|---|---|---|---|---|---|---|---|---|
| `pedagogical-purpose` | 30 fresh items (`x01`–`x30`: 5 per value) | 100% (30/30) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |
| `scoring-mode` | 30 fresh items (`x01`–`x30`: 5 per value) | 100% (30/30) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent non-Claude fresh readers (OpenAI `gpt-6.2-sol` in `name-test/openai.md` and Gemini independent subagent in `name-test/gemini.md`) guessed all 16 proposed labels without seeing definitions: **16/16 = 100% pass** (all 4 exercise-layer terms + all 6 `pedagogical-purpose` labels + all 6 `scoring-mode` labels).

## Outcome

- All 16 Stage 3 terms (`exercise`, `exercise-variant`, `platform-capability`, `exercise-implementation`, 6 `pedagogical-purpose` values, 6 `scoring-mode` values) promoted to `approved` in `domains/learning/glossary.md` (**145 approved terms total**).
- `platform-capability` cleanly avoids any homonym collision with Stage 2 `applied-capability`.
- Ready to govern `learning-research/exercises/schema/` (`exercise.schema.json`, `implementation.schema.json`, `capabilities.json`).
