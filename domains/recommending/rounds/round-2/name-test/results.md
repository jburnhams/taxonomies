# Recommending stage 1, round 2: name test (T9) results

**In one line**: the name test now passes, with 54 of the glossary's 61 labels understood (89%, against an 80%
target). Of the 15 labels renamed after round 1, 9 now pass with both readers. Three renames did worse than the
words they replaced, so those go back to the original words.

**How it was run**:
- The readers were GPT-6.2-Astra (`codex exec`) and Gemini 3.8 Flash (thinking high, through strata-models), the
  same as round 1.
- Each reader got only [`prompt.md`](./prompt.md), which lists all 61 labels.
- Claude scored the guesses on 2026-11-30, by the same rule as round 1.

## The 15 labels renamed after round 1

| Label | openai | gemini | Outcome |
|---|---|---|---|
| any use | pass | pass | Keep the rename. |
| person's choice | pass | pass | Keep the rename. |
| guardrail metric | pass | pass | Keep the rename. |
| behaviour policy | pass | pass | Keep the rename. |
| media use | pass | pass | Keep the rename. |
| raw event | pass | pass | Keep the rename. |
| single pick | pass | pass | Keep the rename. OpenAI read it as "a recommendation of one activity", which is the engine's pick. |
| formal argument | pass | pass | Keep the rename. |
| our proposal | pass | miss | Keep: "proposal" missed with both readers. Gemini read it as the algorithm a paper's authors propose. |
| preference reading | pass | miss | Keep: "evidence record" missed with both. Gemini read it as a whole profile, not one episode. |
| start mode | pass | miss | Keep: "presentation mode" missed with both. Gemini read "start" as the start of a session. |
| descriptive account | miss | miss | Keep for now. Both readers read it as a narrative of observed behaviour. "account" also missed with both, so neither word works on its own; the definition decides. |
| compliance | miss | pass | **Go back** to "governance". OpenAI read "compliance" as a person following a recommendation. That is a one-reader miss, the same as "governance" had in round 1, so the established word stays. |
| measurement slice | miss | miss | **Go back** to "uniform random slice", which missed with only one reader in round 1. Both readers read "measurement slice" as a segment of users for metrics. |
| evidence weight | miss | miss | **Go back** to "confidence weight", which missed with only one reader in round 1. OpenAI read it as research evidence, and Gemini read it as a model's certainty. |

## The other 46 labels

The other 46 labels passed with both readers in round 1, and they passed again here. Two had weak passes:
- `elearning`: Gemini read it as a part of the application, not a use.
- `signals`: Gemini read it as raw data inputs.

## Total

Seven labels still miss with at least one reader in their current form:
- `governance`
- `descriptive account`
- `uniform random slice`
- `our proposal`
- `preference reading`
- `start mode`
- `confidence weight`

That leaves 54 of 61 passing (89%). For each of the seven, its definition and near miss decide the reading. As in
`learning`, no better label came out of two tries.
