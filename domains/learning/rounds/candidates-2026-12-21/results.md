# Name test of the new learning and agents candidates (2026-12-21)

**In one line**: the 16 labels added or untested since the 2026-12-14 review were read alone by three reader families; the two new shapes and four of the six new agents terms read clearly, the template terms read only roughly, and no label was changed.

**In plain words**: we gave fresh readers just the label, with no definition, and scored what they guessed against a key idea written first. The two shapes (`quadrilateral`, `pentagon`) read clearly. The app-architecture words (`template role`, `template revision`, `template overlay`) read roughly or wrongly, because they name this repo's own parts; three other labels for `template role` did no better, so the label stays. The agents terms mostly read right; `artifact starter` replaces the bare "starter", which readers took for a template or a prompt.

## What was tested

- Learning, 2 new candidates (#207, #208) and the 8 template-architecture candidates added 2026-12-20 (the `candidates-2026-12-14` review predates them), in frame a (the taxonomy's own framing, as in stage 3d) and frame b ("a term used in teaching children aged 4 to 11").
- Agents, 6 new candidates (#195-#198, #203, #204) in a third frame (c): "AI agents: models that act with tools, the harnesses that run them, prompts, and the checks and controls around them", plus three alternatives for the bare "starter".
- Not tested here: the 181 candidates reviewed on 2026-12-14 ([`../candidates-2026-12-14/results.md`](../candidates-2026-12-14/results.md)); no sorting probes (these are terms, not facet values, so no value lacks items).

## Raters

Claude `claude-sonnet-5-5` (readers) and `claude-opus-5-5` (key ideas written before the guesses, and scorer, reader hidden, order shuffled; a judgement), Gemini Neon (High) through `agy`, and OpenCode through the strata-models chat endpoint. No OpenAI reader (the Codex plan was not used). M4 asks for three families; the three here are Claude, Gemini and OpenCode, but the OpenCode readings come from a strata-models free-group route that picks the model and does not name its maker, so that third family is a route, not a confirmed maker, and a re-run could use a different model under the same name. `agy` has no tools-off switch and its settings and memory cannot be turned off; the others send only the prompt. Not a `round.json` round (legacy style, like the 2026-12-14 review). **Evidence kept:** each reading's guess, model, date and prompt hash (`t9/guesses.json`), with the prompts rebuilt from the scripts in `t9/prompts.json` (every hash checked). **Not kept:** per-reading run records and raw answers, and the scorer's raw reply, because the runner stored only the parsed result; the scores cannot be re-derived from a stored scorer reply, only re-scored by running the scorer again on the stored guesses. Isolation was as described above (an empty directory, tools off for Claude, API calls for OpenCode) but is not recorded per reading. Guesses: [`t9/guesses.json`](./t9/guesses.json); scores: [`t9/scores.json`](./t9/scores.json); scripts: [`scripts/`](./scripts/) (`lib.py` has the model names updated for the current `agy`).

## Result (Claude, Gemini Neon, OpenCode)

| Label | Frame a / c | Frame b |
|---|---|---|
| quadrilateral | clear, clear, clear | clear, clear, clear |
| pentagon | partial, clear, clear | clear, clear, clear |
| item generator | partial, partial, partial | partial, partial, partial |
| template revision | partial, partial, missed | missed, missed, missed |
| template input | clear, clear, missed | missed, missed, missed |
| word list | partial, partial, partial | partial, partial, partial |
| scaffolding stage | partial, clear, partial | partial, partial, partial |
| template role | missed, clear, missed | missed, missed, missed |
| template overlay | partial, partial, partial | missed, missed, missed |
| parametric manipulative | partial, partial, partial | partial, partial, partial |
| artifact | clear, clear, partial | |
| artifact revision | clear, partial, partial | |
| starter | partial, partial, partial | |
| artifact starter | partial, partial, partial | |
| starting artifact | partial, partial, partial | |
| first-draft source | partial, clear, partial | |
| acceptance policy | clear, clear, partial | |
| kill switch | partial, partial, partial | |
| effort level | clear, clear, clear | |

(Order in each cell: Claude, Gemini Neon, OpenCode.)

## What changed and what did not

- **No relabel.** `template role` was missed by two readers (they took a person's role), so three alternatives were read the same way ([`t9/alt-template-role-scores.json`](./t9/alt-template-role-scores.json)): `template scheduling role` (missed, clear, missed), `template use` (missed 3 of 3), `template purpose` (partial, clear, partial). The 2026-12-14 bar (clear for Claude and Gemini and at least two of three) was met by none, so the label stays; Jonathan may prefer `template purpose`, which read best but also collides with the facet `pedagogical-purpose`.
- The `template-` labels were missed by all three in the primary-school frame; that frame does not apply to app architecture, and frame a is the one that counts.
- `kill switch` is partial for everyone because all three took it for halting an agent; the entry's scope says it turns off a decision path. The word is established, so it stays.
- `artifact starter` is the agents label for the asker's "starter" (J8 item 14, agents glossary).
