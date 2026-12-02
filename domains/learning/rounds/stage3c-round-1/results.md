# Stage 3c Round 1 Results (`interaction-mechanic`)

- **Date**: 2026-12-02
- **Items**: 36 unseen zero-leakage exercise scenarios (`items-mechanic.csv`, 3 per value across all 12 values)
- **Raters**: Claude (`sonnet`), OpenAI Codex (`gpt-6.2-sol`), and Gemini (`research` subagent)
- **Scoring command**: `python3 tools/kappa.py domains/learning/rounds/stage3c-round-1/answers/claude.csv domains/learning/rounds/stage3c-round-1/answers/openai.csv domains/learning/rounds/stage3c-round-1/answers/gemini.csv`

## Inter-rater reliability (T7 / T8 / J23 / J34)

| Facet | Unanimous | Fleiss' κ | claude-openai | claude-gemini | openai-gemini |
|---|---:|---:|---:|---:|---:|
| `interaction-mechanic` | 100% (36/36) | 1.00 | 1.00 | 1.00 | 1.00 |

## Fresh-reader name test (T9)

- **Readers**: Claude (`haiku`, `name-test/claude.md`), OpenAI Codex (`gpt-6.2-sol`, `name-test/openai.md`), and Gemini (`name-test/gemini.md`), given only the 12 T3-clean term names with no definitions.
- **Result**: **36/36 (100%)** accurate first-read interpretations across all 12 terms and all 3 families.

## Outcome

All 12 `interaction-mechanic` values pass T1–T9, J23 and J34 cleanly with 3-family unanimous agreement and are approved (subject to Jonathan veto).
