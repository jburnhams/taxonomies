# Learning stage 1, round 1: name test (T9) results

**In one line**: 46 of 51 labels pass (90%, target 80%). OpenAI got 48 right and Gemini
46. All five misses are facet values whose everyday word means something else in a research
repo, so each one is relabelled with its ID kept.

Readers: GPT-6.2-Astra (`codex exec`) and Gemini 4 Carbon High (`agy -p`), each given only
[`prompt.md`](./prompt.md) in an empty folder. Their replies are in `guesses-openai.md` and
`guesses-gemini.md`. Claude scored them on 2026-11-29. A guess passes when it fits the
entry's definition and does not take the near miss.

| Label | openai | gemini | What went wrong, and the fix |
|---|---|---|---|
| governance | miss | miss | Both read it as the repo's own decision rules. **Relabel** `compliance` (ID `governance`), with governance, safety and privacy as aliases. |
| review | miss | miss | Both read it as checking work again. **Relabel** `evidence review` (ID `review`), with review as an alias. |
| early years | miss | miss | Both stopped at Reception (England's EYFS, about birth to five), not the end of KS1. **Relabel** `early childhood` (ID `early-years`), with early years as an alias. This also clears its T3 plural flag. |
| research | pass | miss | Gemini read it as the repo's own research work. **Relabel** `primary research` (ID `research`). |
| school age | pass | miss | Gemini read it as ages 5 to 18, which takes in KS1. **Relabel** `older pupil` (ID `school-age`), with school age as an alias. |

`safety and privacy` was tried first for `governance` and failed T3 because it has an "and";
`compliance` covers the entry's definition (the rules an app for children must keep).

Every other label passed with both readers. That includes the three pairs harvest marked as
easy to confuse: `mastery learning` against `teaching for mastery`, `item` against
`item template`, and `learner` against `grown-up`. Some correct guesses went past their
entry's scope, and they still count as passes:
- `content` was read as the material in rounds (pictures, words). The scope includes packs, but a guess should also give the order of what is learned.
- `evaluation` was read by Gemini as also covering how well models perform.
- `distractor` was read by OpenAI as "plausible", which leaves out the misconception the entry names.

The relabels are applied in [`../../../glossary.md`](../../../glossary.md) (History lines).
They are only tested again in round 2.
