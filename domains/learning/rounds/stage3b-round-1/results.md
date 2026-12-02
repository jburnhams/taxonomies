# Stage 3b Round 1 Results (`feedback-style`, `social-mode`, `learning-setting`)

- **Date**: 2026-12-02
- **Items**: 32 unseen zero-leakage exercise delivery scenarios (`items-delivery.csv`, >= 5 items per value on every value of all 3 facets per J34/M9: `feedback-style` min=6, `social-mode` min=6, `learning-setting` min=5)
- **Shuffling (T8)**: Facet value lists and item order independently shuffled per rater with reproducible seeds (`claude=301`, `openai=302`, `gemini=303`) in `make_prompts.py`.
- **Raters**: Claude (`sonnet`), OpenAI Codex (`gpt-6.2-sol`), Gemini (`research` subagent)
- **Scoring command**: `python3 tools/kappa.py domains/learning/rounds/stage3b-round-1/answers/claude.csv domains/learning/rounds/stage3b-round-1/answers/openai.csv domains/learning/rounds/stage3b-round-1/answers/gemini.csv`

## Inter-rater reliability (T7 / T8 / J23 / J34)

| Facet | Unanimous | Fleiss' κ | claude-openai | claude-gemini | openai-gemini |
|---|---:|---:|---:|---:|---:|
| `feedback-style` | 100% (32/32) | 1.00 | 1.00 | 1.00 | 1.00 |
| `social-mode` | 100% (32/32) | 1.00 | 1.00 | 1.00 | 1.00 |
| `learning-setting` | 100% (32/32) | 1.00 | 1.00 | 1.00 | 1.00 |

## Fresh-reader name test (T9)

- **Readers**: OpenAI Codex (`name-test/openai.md`) and Gemini (`name-test/gemini.md`), given only the 14 term names with no definitions.
- **Result**: **28/28 (100%)** accurate first-read interpretations across all 14 terms.

## Outcome

All three Stage 3b facets (`feedback-style`, `social-mode`, `learning-setting` — 14 terms) pass T7, T8, T9, J23 and J34 cleanly and are approved (subject to Jonathan veto).
