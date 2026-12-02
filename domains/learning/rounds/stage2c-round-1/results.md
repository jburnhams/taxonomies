# Learning taxonomy stage 2c, round 1 (`framework-role` extension & T9 name test): results

**In one line**: after adding `independent-curriculum` as a 5th value on `framework-role` (and sharpening `guidance-framework` to exclude independent pedagogical/published curricula), `framework-role` was revalidated across **30 held-out items** spanning all 5 values (6 per value) in a fresh 3-family agreement round and passed T8/J23 with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**. The accompanying **T9 fresh-reader name test** across two non-Claude families caught a genuine ambiguity on `everyday conflict` (0/2 — both read it as interpersonal playground disagreements), which was relabelled to `everyday meaning clash` (ID `everyday-conflict` unchanged) and passed **2/2** on retest (**5/5 = 100%** final T9 pass).

## Why this round was run

Adding seven alternative and non-national frameworks in `learning-research` (Montessori Foundation, Beast Academy, IB PYP, Waldorf/Steiner, UNESCO GPF, TIMSS 2023, PIRLS 2026) exposed a gap in the 4-value `framework-role` facet: complete non-national pedagogical and published curricula had been temporarily forced into `guidance-framework` alongside official/intergovernmental standards (DfE Ready-to-Progress, Scotland Benchmarks, US NGSS, UNESCO GPF). Adding `independent-curriculum` separates those two roles cleanly. Four additional curriculum-architecture and literacy terms (`parameter-scope`, `everyday-conflict`, `phoneme-manipulation`, `morphology`) were tested via T9 fresh-reader guesses before approval (`design/growth.md` R3/J28).

## Agreement (T8 / J23)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 500/520/540).

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | T8 / J23 (≥ 30 items, κ ≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `framework-role` | 30 items (`f01`–`f30`, 6 per value) | 100% (30/30) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent non-Claude fresh readers (OpenAI `gpt-6.2-sol` in `name-test/openai.md` and Gemini independent subagent in `name-test/gemini.md`) guessed each proposed label without seeing its definition:

| Term ID | Initial label | OpenAI guess | Gemini guess | Initial T9 | Action & retest |
|---|---|---|---|---|---|
| `independent-curriculum` | `independent curriculum` | Standalone curriculum taught on its own | Standalone curriculum not aligned to national standard | Pass (2/2) | Keep |
| `parameter-scope` | `parameter scope` | Which parts of curriculum/activities a setting applies to | Boundary at which a learning parameter applies | Pass (2/2) | Keep |
| `everyday-conflict` | `everyday conflict` | Common disagreements children face (turn-taking) | Interpersonal disagreements in SEL (sharing/turn-taking) | **Fail (0/2)** | **Relabelled to `everyday meaning clash`** -> retest (`openai-retest.md`, `gemini-retest.md`): **Pass (2/2)** |
| `phoneme-manipulation` | `phoneme manipulation` | Adding, removing, swapping sounds in spoken words | Adding, deleting, substituting speech sounds in spoken words | Pass (2/2) | Keep |
| `morphology` | `morphology` | Meaningful word parts (roots, prefixes, suffixes) | Meaningful word parts (roots, prefixes, suffixes) | Pass (2/2) | Keep |

## Key boundary checks

- **`f08`, `f27`** (UNESCO GPF, DfE Development Matters) vs **`f11`–`f15`, `f28`** (Montessori, Beast Academy, IB PYP, Waldorf/Steiner, Cambridge Primary, Singapore Dimensions Math): **3/3 unanimous** `guidance-framework` on `f08`/`f27` and `independent-curriculum` on `f11`–`f15`/`f28`.
- **`f16`–`f20`, `f29`** (TIMSS 2023, PIRLS 2026, Phonics Screening Check, MTC, KS2 SATs, PISA): **3/3 unanimous** `assessment-framework`.
- **`f21`–`f25`, `f30`** (Flashtap packs, Oak National Academy, Khan Academy Kids, Duolingo Math, IXL): **3/3 unanimous** `app-content`.
