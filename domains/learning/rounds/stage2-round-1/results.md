# Learning stage 2, round 1: results

**In one line**: all four stage 2 curriculum facets passed J23 on the first round (Fleiss' κ 0.82–1.00; OpenAI–Gemini Cohen's κ 0.85–1.00; zero Unsorted; zero three-way splits), and the T9 name test passed at 94% (31/33), flagging one label (`curriculum leaf` -> `node note`) that both readers read as a tree leaf rather than a linked prose document.

## Agreement (T8 / J23)

Three independent raters from three model families (Claude Opus 5.5 medium, OpenAI `gpt-6.2-astra` medium, Gemini 4 Neon medium), each run in a fresh empty temp directory with shuffled facet values and definitions (seeds 201–203 / 211–213), zero tools, zero web.

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | OpenAI–Gemini Cohen's κ | Unsorted | Splits | J23 (≥ 0.60) |
|---|---|---|---|---|---|---|---|
| `inclusion-role` | 35 nodes (`n01`–`n35`) | 100% | **1.00** | **1.00** | 0 | 0 | Pass |
| `knowledge-form` | 35 nodes (`n01`–`n35`) | 86% | **0.88** | **0.85** | 0 | 0 | Pass |
| `teachability` | 35 nodes (`n01`–`n35`) | 83% | **0.82** | **0.87** | 0 | 0 | Pass |
| `relation` | 35 edges (`e01`–`e35`) | 100% | **1.00** | **1.00** | 0 | 0 | Pass |

Every value of every facet received at least 5 items in the sample (5–7 per value).

### Minor boundary disagreements (none blocking)
- `knowledge-form` (5/35 non-unanimous, all 2–1): `n05` (extended narrative writing: procedural vs disciplinary), `n07` (comparison vocabulary: factual vs conceptual), `n15` & `n24` (bar models / financial decision-making: conceptual vs procedural), `n32` (letter mirror discrimination: factual vs procedural).
- `teachability` (6/35 non-unanimous, all 2–1): `n03`, `n04`, `n20`, `n22`, `n24`, `n33` — all reflect nodes that genuinely span two media (our JSON schema allows an array of `teachability` values on a node, while the single-label rating test forced one primary medium).

## Name test (T9)

Two non-Claude readers (`guesses-openai.md`, `guesses-gemini.md`) guessed all 33 stage 2 candidate labels from the label alone.
- **Pass rate**: **31 / 33 (94%)** (target ≥ 80%).
- **Miss (both readers)**: `curriculum leaf` — both OpenAI and Gemini guessed "smallest granular node at the bottom of a curriculum tree", whereas the concept is a linked Markdown prose and reference document attached to any node. **Action**: relabelled to **`node note`** (ID `curriculum-leaf` unchanged; `curriculum leaf, prose leaf` kept as aliases).
- **Partial miss (one reader)**: `confounder link` — OpenAI nailed it; Gemini guessed surface confusion between concepts. Edge rating agreement on `confounded-by` was 100% (κ = 1.00), so label kept.

## Competency questions 14–20 (T10)

All seven stage 2 competency questions in `scope.md` are answered directly by `facets.md` and `glossary.md`:
- Q14 (structural hierarchy): `sub-subject`, `strand`, `sub-strand`, `big-idea`, `topic`, `skill`.
- Q15 (statutory vs guidance vs enrichment): `inclusion-role` facet (`statutory-core`, `official-guidance`, `depth-enrichment`, `breadth-enrichment`, `prerequisite-bridge`).
- Q16 (knowledge form): `knowledge-form` facet (`factual`, `conceptual`, `procedural`, `disciplinary`, `metacognitive`).
- Q17 (graph edge semantics): `relation` facet (`prerequisite-strong`, `facilitates`, `part-of`, `spirals-into`, `cross-link`, `confounded-by`, `misconception-of`).
- Q18 (software vs practical vs adult): `teachability` facet (`digital-interactive`, `hands-on-practical`, `adult-mediated`, `extended-creation`).
- Q19 (multi-framework alignment): `curriculum-mapping` + `progression-level` decoupled from statutory `key-stage`.
- Q20 (prose and references): `node note` (`curriculum-leaf`) linked by path from canonical JSON nodes.
