# Learning taxonomy stage 3d, round 1 (`progression-band` & `pacing-gate`): results

**In one line**: Stage 3d adds two cleanly separated progression/pacing terms — `progression-band` (an ordered cross-subject subdivision nested inside a coarse `progression-level`, grounded in England Development Matters' 3 bands, Birth to 5 Matters' 6 Ranges, Wales Progression Steps, Australian Curriculum bands and CEFR sub-levels) and `pacing-gate` (the runtime sequencing rule that prevents runaway progress in a single subject) — and disambiguates `progression-level` by removing its colliding `ability band` alias. Both new labels passed the **T9 fresh-reader name test** across 2 independent model families (**4/4 = 100%**), and a **25-item 5-way disambiguation test** (`progression-level`, `progression-band`, `progression`, `difficulty-step`, `pacing-gate`; 5 fresh unseen zero-leakage items per concept, independently shuffled) passed with **100% unanimous agreement (Cohen's κ = 1.00; 0 Unsorted; 0 disagreements)**.

## Agreement (5-way progression disambiguation: T7 / T8 / J23 / J34)

Two independent raters from two model families (Claude CLI and Gemini independent subagent; OpenAI Codex CLI hit usage cap until 03:26 UTC), each run with zero tools and zero web, using independently shuffled term and item orders generated directly from `glossary.md` (`make_prompts.py`, seeds 901/902). Scored directly with `python3 tools/kappa.py domains/learning/rounds/stage3d-round-1/answers/claude.csv domains/learning/rounds/stage3d-round-1/answers/gemini.csv`.

| Test | Sample | Unanimous | Cohen's κ (Claude–Gemini) | Unsorted / Splits | T8 / J23 / J34 |
|---|---|---|---|---|---|
| 5-way progression disambiguation (`progression-level`, `progression-band`, `progression`, `difficulty-step`, `pacing-gate`) | 25 fresh items (`p01`–`p25`: 5 per concept) | 100% (25/25) | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent fresh readers (Gemini independent subagent in `name-test/gemini.md` and Claude CLI in `name-test/claude.md`) guessed both proposed labels without seeing definitions: **4/4 = 100% pass** (`progression band` and `pacing gate`).

## Outcome

- Both Stage 3d terms (`progression-band`, `pacing-gate`) promoted to `approved` in `domains/learning/glossary.md` (**173 approved terms total**).
- `progression-level` disambiguated cleanly (removed colliding alias `ability band`, cross-referenced `progression-band` in Scope and Near miss).
- Ready to govern canonical cross-subject bands in `learning-research/curriculum/` and Flashtap's slimmed runtime bundle + `pacing-gate` scheduler.
