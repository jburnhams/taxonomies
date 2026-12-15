# Recommending stage 3 (media), round 2: results

**In one line**: on 48 fresh sentences, three raters agree on `grain` (Fleiss' κ 0.97) and `surface` (1.00), the two non-Claude raters at 0.95 and 1.00, and every value has at least five items. The name test passes once `coverage` is relabelled.

Gemini 4 Neon wrote the sentences from [`writer-prompt.md`](./writer-prompt.md), which describes the app in plain words with no label or definition (Codex, the stage 2 writer, was over its usage limit); shuffled with seed 4403 into `items.csv`. Raters: Claude Opus 5.5, Gemini 4 Neon high (the model that wrote them, one reason to read the agreement with care) and `gpt-6-luna` through OpenCode's Go plan.

| Facet | Unanimous | Fleiss' κ | OpenAI-Gemini Cohen's κ | Splits |
|---|---|---|---|---|
| `grain` | 96% | 0.97 | 0.95 | 0 |
| `surface` | 100% | 1.00 | 1.00 | 0 |

Agreed items per value: `grain` work-collection 9, work-part 9, work-version 10, creator 10, media-work 10; `surface` creator-page 6, up-next 6, home-page 6, continue-list 5, related-list 5, theme-page 5, search-results 6, every-surface 9. Two `grain` disagreements (`f07`, `f41`), each one rater against two.

A fourth rater, GLM-5.3 (OpenCode's Go plan, through strata-models; family `zhipu`), gives 0.97 and 1.00 across four; `f07` becomes a 2-2 split between `work-part` and `creator` (a per-channel toggle). No rater found a no-fit item.

## Name test (T9)

Gemini 4 Neon and `gpt-6-luna` (and GLM-5.3 as a third, which read `coverage` as the share of a work consumed) guessed all 25 labels from the label alone; key ideas were written first ([`name-test/keys.md`](./name-test/keys.md)). 24 of 25 carry the key idea for both readers. `coverage` does not: both read it as how much of the catalogue the recommendations reach, the field's usual meaning. Retests ([`name-test/retest/`](./name-test/retest/), key idea written first): "share seen" missed with both (a share of the catalogue shown; something shared with them); "portion played" passed with one; "fraction of a work played" passed with both. The label is now `fraction of a work played` (ID `coverage` kept). Result: 25 of 25 after the relabel, from 24 of 25 (96%) before.

**Limits**: the sentences are cleaner than real documents (round 1 is the quoted test), and the same model wrote them and rated them.
