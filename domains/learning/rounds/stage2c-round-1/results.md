# Learning taxonomy stage 2c, round 1 (`framework-role` extension): results

**In one line**: after adding `independent-curriculum` as a 5th value on `framework-role` (and sharpening `guidance-framework` to exclude independent pedagogical/published curricula), `framework-role` was revalidated across 25 items spanning all 5 values in a fresh 3-family agreement round and passed J23 with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**.

## Why this round was run

Adding seven alternative and non-national frameworks in `learning-research` (Montessori Foundation, Beast Academy, IB PYP, Waldorf/Steiner, UNESCO GPF, TIMSS 2023, PIRLS 2026) exposed a gap in the 4-value `framework-role` facet: complete non-national pedagogical and published curricula had been temporarily forced into `guidance-framework` alongside official/intergovernmental standards (DfE Ready-to-Progress, Scotland Benchmarks, US NGSS, UNESCO GPF). Adding `independent-curriculum` separates those two roles cleanly.

## Agreement (T8 / J23)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 500/520/540).

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | J23 (≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `framework-role` | 25 items (`f01`–`f25`, 5 per value) | 100% (25/25) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Key boundary checks

- **`f08`** (UNESCO GPF, intergovernmental minimum proficiency reference) vs **`f11`–`f15`** (Montessori, Beast Academy, IB PYP, Waldorf/Steiner, Cambridge Primary): **3/3 unanimous** `guidance-framework` on `f08` and `independent-curriculum` on `f11`–`f15`.
- **`f16`–`f20`** (TIMSS 2023, PIRLS 2026, Phonics Screening Check, MTC, KS2 SATs): **3/3 unanimous** `assessment-framework`.
- **`f21`–`f25`** (Flashtap packs, Oak National Academy, Khan Academy Kids, Duolingo Math): **3/3 unanimous** `app-content`.
