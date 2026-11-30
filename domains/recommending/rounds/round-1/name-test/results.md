# Recommending stage 1, round 1: name test (T9) results

**In one line**: 46 of 61 labels pass (75%), short of the 80% target. OpenAI missed 7 and Gemini 13. Each of the
15 failing labels is relabelled with its ID kept, and round 2 tests them again.

**Readers**:
- GPT-6.2-Astra (`codex exec`, effort high).
- Gemini 3.8 Flash (thinking high, through strata-models; Antigravity's Gemini 4 was out of quota, see
  [`../README.md`](../README.md)).

Each reader got only [`prompt.md`](./prompt.md). Their replies are in `guesses-openai.md` and `guesses-gemini.md`.
Claude scored them on 2026-11-30. As in `learning`, a label passes when both guesses fit the entry's definition and
neither takes its near miss.

| Label | openai | gemini | What went wrong | New label (ID kept) |
|---|---|---|---|---|
| account | miss | miss | Both read it as a user or household account. | `descriptive account` |
| any | miss | miss | Both read it as a general wildcard, not a use. | `any use` |
| choice | pass | miss | Gemini gave both the engine's choice and the person's, which takes the near miss (select mode). | `person's choice` |
| confidence weight | pass | miss | Gemini read it as certainty in a predicted score, which is the near miss (predictive uncertainty). | `evidence weight` |
| evidence record | miss | miss | OpenAI read it as research evidence, which is the near miss. Gemini read it as a raw log entry. | `preference reading` |
| governance | miss | pass | OpenAI read it as the rules that set the engine's goals. This is the same miss as `learning`'s. | `compliance` |
| guardrail | miss | miss | Both read it as a hard rule, which is the near miss. | `guardrail metric` |
| logging policy | pass | miss | Gemini read it as a rule for what to record. | `behaviour policy` |
| media | pass | miss | Gemini read it as the audio and video files. | `media use` |
| observation | pass | miss | Gemini read it as a snapshot of features at a decision. | `raw event` |
| presentation mode | miss | miss | Both read it as the screen layout or how many options are shown, which is the near miss (selection mode). | `start mode` |
| proposal | miss | miss | Both read it as candidates that a retrieval stage proposes. | `our proposal` |
| select mode | miss | pass | OpenAI read it as the person picking from the options, which is the near miss (choice). | `single pick` |
| theory | pass | miss | Gemini read it as a conceptual framework. | `formal argument` |
| uniform random slice | pass | miss | Gemini read it as random traffic for exploration and training, which is the near miss. | `measurement slice` |

**The pattern**:
- Seven of the 15 misses are facet values. These were shown as bare words with no facet name, so short labels
  (`account`, `any`, `media`, `proposal`, `theory`) took their everyday sense.
- Six misses took the entry's own near miss. That means the near miss is real, and the label has to rule it out.

**Passes counted with a note**:
- `elearning`: Gemini read it as a subsystem, not a use.
- `fulfilment`: OpenAI read it as the person's hopes, which is close to `satisfaction`.
- `preference`: Gemini read it as a learned profile.
- `signals`: Gemini read it as raw telemetry.
- `area` values (`prediction`, `selection`): both readers read them as the thing itself (a prediction, a choice),
  not an area of the engine. This fits the definition.

**Where the relabels are**: they are applied in [`../../../glossary.md`](../../../glossary.md), each with a History
line and its old label kept as an alias.

**Not yet tested**: `evidence weight` puts back the word "evidence" that `preference reading` drops. Round 2 tests
whether readers take it for research support.
