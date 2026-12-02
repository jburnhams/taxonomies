# Learning taxonomy stage 2c, round 1 (`framework-role` extension & T9 name test): results

**In one line**: after adding `independent-curriculum` as a 5th value on `framework-role` (and sharpening `guidance-framework` to exclude independent pedagogical/published curricula), `framework-role` was revalidated across **30 fresh, previously untested held-out items** spanning all 5 values (6 per value, zero overlap with `stage2b-round-1/items-frameworks.csv`) in a 3-family agreement round and passed T8/J23 with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**. The accompanying **T9 fresh-reader name test** across two non-Claude families caught two genuine label ambiguities — `everyday conflict` (0/2, read as interpersonal child disagreements) and `parameter scope` (0/2, read as configuration/application scope) — both of which were relabelled (`everyday meaning clash` and `objective parameter bound`, IDs unchanged) and passed **2/2** on fresh-reader retest (**5/5 = 100%** final T9 pass).

## Why this round was run

Adding seven alternative and non-national frameworks in `learning-research` (Montessori Foundation, Beast Academy, IB PYP, Waldorf/Steiner, UNESCO GPF, TIMSS 2023, PIRLS 2026) exposed a gap in the 4-value `framework-role` facet: complete non-national pedagogical and published curricula had been temporarily forced into `guidance-framework` alongside official/intergovernmental standards (DfE Ready-to-Progress, Scotland Benchmarks, US NGSS, UNESCO GPF). Adding `independent-curriculum` separates those two roles cleanly. Four additional curriculum-architecture and literacy terms (`parameter-scope`, `everyday-conflict`, `phoneme-manipulation`, `morphology`) were tested via T9 fresh-reader guesses before approval (`design/growth.md` R3/J28).

## Agreement (T8 / J23)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 500/520/540). None of the 30 items (`f01`–`f30`) appeared in `stage2b-round-1/items-frameworks.csv` or in any `framework-role` scope/example/near-miss note in `glossary.md` (T7 held-out check).

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | T8 / J23 (≥ 30 held-out items, κ ≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `framework-role` | 30 fresh items (`f01`–`f30`, 6 per value) | 100% (30/30) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent non-Claude fresh readers (OpenAI `gpt-6.2-sol` in `name-test/openai.md` and Gemini independent subagent in `name-test/gemini.md`) guessed each proposed label without seeing its definition:

| Term ID | Initial label | OpenAI guess | Gemini guess | Initial T9 | Action & retest |
|---|---|---|---|---|---|
| `independent-curriculum` | `independent curriculum` | Standalone curriculum taught on its own | Standalone curriculum not aligned to national standard | Pass (2/2) | Keep |
| `parameter-scope` | `parameter scope` | Which parts of curriculum/activities a setting applies to | Boundary at which a learning parameter applies (per learner/skill/system) | **Fail (0/2)** | **Relabelled to `objective parameter bound`** -> retest (`openai-retest-param.md`, `gemini-retest-param.md`): **Pass (2/2)** |
| `everyday-conflict` | `everyday conflict` | Common disagreements children face (turn-taking) | Interpersonal disagreements in SEL (sharing/turn-taking) | **Fail (0/2)** | **Relabelled to `everyday meaning clash`** -> retest (`openai-retest.md`, `gemini-retest.md`): **Pass (2/2)** |
| `phoneme-manipulation` | `phoneme manipulation` | Adding, removing, swapping sounds in spoken words | Adding, deleting, substituting speech sounds in spoken words | Pass (2/2) | Keep |
| `morphology` | `morphology` | Meaningful word parts (roots, prefixes, suffixes) | Meaningful word parts (roots, prefixes, suffixes) | Pass (2/2) | Keep |

## Key boundary checks

- **`f01`–`f06`** (New Zealand Te Mātaiaho, Finland EDUFI, Ireland Primary Maths, Wales CfW, Ontario Maths, Northern Ireland CCEA): **3/3 unanimous** `national-curriculum`.
- **`f07`–`f12`** (OECD Learning Compass 2030, Birth to 5 Matters, Australia EYLF, US Head Start ELOF, Singapore NEL, NCTM Principles & Standards) vs **`f13`–`f18`** (Singapore Math Dimensions Math, Saxon Math, Core Knowledge Sequence, Reggio Emilia, International Primary Curriculum IPC, Charlotte Mason AmblesideOnline): **3/3 unanimous** `guidance-framework` on `f07`–`f12` and `independent-curriculum` on `f13`–`f18`.
- **`f19`–`f24`** (OECD PISA, US NAEP, Australia NAPLAN, England KS1 Reading, England KS2 GPS, EGRA): **3/3 unanimous** `assessment-framework`.
- **`f25`–`f30`** (IXL, DoodleMaths, Reading Eggs, Sumdog, Century Tech, Teach Your Monster to Read): **3/3 unanimous** `app-content`.
