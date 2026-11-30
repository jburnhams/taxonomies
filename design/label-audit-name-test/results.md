# Paired name test: results

**In one line**: five of the six proposed labels win and are applied; "envelope" stays,
because readers took "context envelope" for the whole context.

Run 2026-11-30 on omarchy from kit commit `db02195`, each prompt in a fresh session from an
empty directory, no tools:

- Claude Opus 5.5: Claude Code 2.1.332, `claude -p --model opus --effort high`.
- GPT-6.2-Astra: codex-cli 0.172.0, reasoning effort high, web search off.
- Gemini 3.8 Flash (thinking high) through strata-models (`gemini-3.8-flash-api`), because
  Antigravity's `gemini-4-carbon-high` was out of quota (429, resets in about 67 h).

Graded by the building agent (Claude) against each definition: right 2, partly 1, wrong 0.
One model's call; the reason for each grade is in the table.

## Guesses

| Label | Claude | OpenAI | Gemini | Total |
|---|---|---|---|---|
| envelope | partly: wrapper round a message or call, not of loaded content | partly: wrapper round a prompt with metadata | partly: XML wrapper enclosing the agent's context | **3** |
| context envelope | wrong: everything given to the model on a call (the context window) | wrong: same | partly: a wrapper packaging prompts and history | **1** |
| mode | wrong: a design style (minimal, playful, dark) | wrong: how the agent approaches the task | wrong: light/dark, view/edit | **0** |
| screen mode | wrong: mobile/desktop, light/dark | wrong: browse/edit | wrong: fullscreen/modal, viewport | **0** |
| code | right: found by reading the source | right | right | **6** |
| source check | right | right | right | **6** |
| treatment | wrong: an experimental condition | wrong: the change tested | partly: a styling variation, but as an experiment | **1** |
| decoration level | right: how much ornament | right | right | **6** |
| wave | wrong: a batch of runs | wrong: a study round | wrong: a batch or iteration | **0** |
| tell wave | right: telltale AI patterns of one period | right | wrong: a ripple animation | **4** |
| preference | wrong: evaluation by pairwise judgements | right: his choices steer output | right: preference training, DPO | **4** |
| preference training | right | right | right | **6** |

## Choice (tie-breaker)

All three readers picked the new label for all six concepts, except OpenAI, which picked
"wave" over "tell wave".

## Outcome

| Old | New | Result | Applied |
|---|---|---|---|
| envelope | context envelope | old 3, new 1 | **no**: stays "envelope". The new label reads as the whole context, a worse miss. Back to the second-look list for a better word (for example "content wrapper") |
| mode | screen mode | 0 against 0; tie broken 3 of 3 for the new label | **yes**, under the rule, but neither label conveys "what the person on the screen is there to do". Stays on the second-look list ("screen purpose" is worth testing) |
| code | source check | 6 against 6; tie broken 3 of 3 | **yes** |
| treatment | decoration level | 1 against 6 | **yes** |
| wave | tell wave | 0 against 4 | **yes** |
| preference | preference training | 4 against 6 | **yes** |

The test is small: three readers, one guess each. It is enough to stop a relabel that
reads worse (envelope) and to back the clear wins; a tie is settled by a choice prompt
that favours the longer label, which is why `mode` stays flagged.
