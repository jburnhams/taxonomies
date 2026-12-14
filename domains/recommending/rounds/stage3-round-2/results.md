# Recommending stage 3 (media), round 2: results

**In one line**: on 48 fresh sentences, two raters agree on every item (`grain` and `surface`, Cohen's κ 1.00), and every value has at least five items. One label, `coverage`, was relabelled `share seen` after the name test. Adoption waits for the OpenAI rater (Codex, over its usage limit until 2026-12-19).

Gemini 4 Neon wrote the sentences from [`writer-prompt.md`](./writer-prompt.md), which describes the app in plain words with no label or definition (Codex, the stage 2 writer, was over its limit); shuffled with seed 4403 into `items.csv`. Raters: Claude Opus 5.5 and Gemini 4 Neon high, the same model that wrote them, which is one reason to read 1.00 with care.

Agreed items per value: `grain` work-collection 9, work-part 9, work-version 10, creator 10, media-work 10; `surface` creator-page 6, up-next 6, home-page 6, continue-list 5, related-list 5, theme-page 5, search-results 6, every-surface 9.

## Name test (T9), one reader so far

Gemini 4 Neon guessed all 25 labels from the label alone; key ideas were written first ([`name-test/keys.md`](./name-test/keys.md)). 24 of 25 carry the key idea. `coverage` does not: Gemini read it as how much of the catalogue the recommendations reach, the field's usual meaning. It is relabelled `share seen` (ID kept). The second reader (OpenAI) is still to come, and `share seen` is not yet retested.

## Still to do (from 2026-12-19, when Codex is back)

Run `prompt-openai.md` for each round with `tools/run_rater.py cli codex`, then `tools/kappa.py` on all three, the name test with OpenAI, and a retest of `share seen`; adopt if J23 and T9 hold.
