# Learning taxonomy stage 3d, round 1 (`progression-band` & `pacing-gate`): results

**In one line**: Stage 3d adds two non-facet structural terms — `progression-band` (an ordered cross-subject subdivision nested inside a coarse `progression-level`, grounded in England Development Matters' 3 bands, Birth to 5 Matters' 6 Ranges, Wales Progression Steps, Australian Curriculum bands and CEFR sub-levels) and `pacing-gate` (the runtime sequencing rule that prevents runaway progress in a single subject) — and disambiguates `progression-level` by removing its colliding `ability band` alias. All three added/revised labels (`progression band`, `pacing gate`, `progression level`) passed the **T9 fresh-reader name test** across 2 independent model families (**6/6 = 100%**). As a supplementary boundary check (not a formal T8/J23 facet round, since these are non-facet structural terms and OpenAI Codex CLI was rate-limited until 03:26 UTC), a **25-item 5-way disambiguation check** (`progression-level`, `progression-band`, `progression`, `difficulty-step`, `pacing-gate`; 5 fresh unseen zero-leakage items per concept, independently shuffled) achieved **100% unanimous agreement (Cohen's κ = 1.00; 0 Unsorted; 0 disagreements)** between Claude and Gemini.

## Supplementary 2-family boundary check (5-way progression disambiguation)

Because `progression-band` and `pacing-gate` are non-facet structural terms (not a new facet), they do not require a formal 3-family T8/J23 facet round. To verify sharp boundaries against existing progression terms anyway, two independent raters from two model families (Claude CLI and Gemini independent subagent; OpenAI Codex CLI hit usage cap until 03:26 UTC) each classified 25 fresh unseen items with zero tools and zero web, using independently shuffled term and item orders generated from the frozen round-1 definitions snapshot (`definitions-snapshot.json`, `make_prompts.py`, seeds 901/902). Scored directly with `python3 tools/kappa.py domains/learning/rounds/stage3d-round-1/answers/claude.csv domains/learning/rounds/stage3d-round-1/answers/gemini.csv`.

| Check | Sample | Unanimous | Cohen's κ (Claude–Gemini) | Unsorted / Splits |
|---|---|---|---|---|
| 5-way progression disambiguation (`progression-level`, `progression-band`, `progression`, `difficulty-step`, `pacing-gate`) | 25 fresh items (`p01`–`p25`: 5 per concept) | 100% (25/25) | **1.00** | 0 / 0 |

## Fresh-reader name test (T9 / M8)

Two independent fresh readers (Gemini independent subagent in `name-test/gemini.md` and Claude CLI in `name-test/claude.md`) guessed all three added or revised labels (`progression band`, `pacing gate`, `progression level`) without seeing definitions: **6/6 = 100% pass**.

## Outcome

- Both Stage 3d non-facet terms (`progression-band`, `pacing-gate`) promoted to `approved` in `domains/learning/glossary.md` (**173 approved terms total**).
- `progression-level` disambiguated cleanly (removed colliding alias `ability band`, cross-referenced `progression-band` in Scope and Near miss, re-tested under T9/M8).
- Ready to govern canonical cross-subject bands in `learning-research/curriculum/` and Flashtap's slimmed runtime bundle + `pacing-gate` scheduler.
