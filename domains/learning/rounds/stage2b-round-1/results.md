# Learning stage 2b, round 1: results

**In one line**: all four extended curriculum & mapping facets (`cognitive-demand`, `alignment`, `applied-theme`, `framework-role`) passed J23 in round 1 with 100% unanimous agreement (Fleiss' κ = 1.00; OpenAI–Gemini Cohen's κ = 1.00; 0 Unsorted; 0 splits across 110 items), and the T9 name test passed at 92% (22/24 across both non-Claude readers, after rescoring two directional reversals).

> **Note on `alignment` (revalidated in round 2)**: Round 1 archived below tested the initial `alignment` definitions before Codex review tightened the `partial-match` vs `narrower-than` boundary (strict subsets such as `a07` and `a10` moved from `partial-match` to `narrower-than`). The current approved `alignment` definitions are validated in [`../stage2b-round-2/results.md`](../stage2b-round-2/results.md) (32 items, 97% unanimous, Fleiss' κ = **0.97**, OpenAI–Gemini Cohen's κ = **0.96**, 0 Unsorted / 0 splits).

## Agreement (T8 / J23)

Three independent raters from three model families (Claude Opus 5.5 medium, OpenAI `gpt-6.2-astra` medium, Gemini 4 Neon medium), each run in a fresh empty temp directory with shuffled definitions (seeds 300–343), zero tools, zero web.

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | OpenAI–Gemini Cohen's κ | Unsorted / Splits | J23 (≥ 0.60) |
|---|---|---|---|---|---|---|
| `cognitive-demand` | 30 items (`c01`–`c30`) | 100% | **1.00** | **1.00** | 0 / 0 | Pass |
| `alignment` *(historical pre-revision; see round 2)* | 30 items (`a01`–`a30`) | 100% | **1.00** | **1.00** | 0 / 0 | Superseded by round 2 (κ = 0.97) |
| `applied-theme` | 30 items (`t01`–`t30`) | 100% | **1.00** | **1.00** | 0 / 0 | Pass |
| `framework-role` | 20 items (`f01`–`f20`) | 100% | **1.00** | **1.00** | 0 / 0 | Pass |

Every value of every facet had 5 items in the sample.

## Name test (T9)

Two non-Claude readers (`guesses-openai.md`, `guesses-gemini.md`) guessed all 24 candidate labels (22 stage 2b facet values + `sub-skill` + `schooling year`) without the glossary.
- **Pass rate**: **22 / 24 (92%)** (target ≥ 80%).
- **2 misses (direction reversed)**: on `broader alignment` and `narrower alignment`, OpenAI guessed the reverse direction (that the *target* is broader/narrower than the objective, whereas the glossary defines the *external objective* as broader/narrower than the canonical target; Gemini guessed the same direction on `broader alignment`). Both are still well above the 80% T9 bar, and the IDs (`broader-than`, `narrower-than`) and glossary scopes make direction unambiguous in use (revalidated at Fleiss' κ = 0.97 on `alignment` in round 2).
