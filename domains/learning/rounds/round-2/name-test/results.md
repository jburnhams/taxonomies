# Learning stage 1, round 2: name test (T9) results

**In one line**: 5 of the 8 labels pass. Across the glossary, 51 of 54 labels pass (94%, target
80%). One relabel from round 1 is reverted, because the new label did worse than the old one.

Readers: GPT-6.2-Astra and Gemini 4 Carbon High, as in round 1. Their replies are in
`guesses-openai.md` and `guesses-gemini.md`. Claude scored them on 2026-11-29.

| Label | openai | gemini | Outcome |
|---|---|---|---|
| affect | pass | pass | |
| test | pass | pass | |
| probe | pass | pass | |
| older pupil | pass | pass | Round 1's relabel holds. |
| evidence review | pass | pass | Round 1's relabel holds. Gemini read it as a part of the work, but as synthesising studies. |
| compliance | pass | miss | Gemini read it as a level of bindingness, the `statute` sense. **Kept**: "governance" missed with both readers. |
| early childhood | miss | pass | OpenAI stopped at the start of primary school. **Kept**: "early years" missed with both. |
| primary research | miss | miss | Both read it as Flashtap's own playtests. **Reverted** to "research", which missed with one reader in round 1. |

Three labels still miss with one reader: `compliance`, `early childhood` and `research`. In
each case their definitions and near misses decide the reading. No better label came out of
two tries.
