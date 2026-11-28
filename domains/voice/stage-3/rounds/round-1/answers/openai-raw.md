# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-28T15:39:48Z to 2026-11-28T15:40:36Z (UTC), 48 s. Tokens: 24488 in, 1429 out (775 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `5ef928e`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

id,in_area,method,origin,note
gr01,yes,architecture,others-data,unsure whose recordings supply the separate prompts
gr02,yes,preference,others-data,
gr03,no,preference,synthetic-data,unsure closest method is listener preference on teacher output
gr04,no,data,synthetic-data,unsure closest method is data because the ownership finding concerns generated text
gr05,no,data,synthetic-data,unsure closest method is data because errors were injected into test utterances
gr06,yes,input,real-data,unsure whose reference clip the planned bake-off uses
gr07,yes,weights,mixed-data,Fine-tuning on texts comes first and the later pairs combine real and generated text
gr08,no,input,others-data,unsure closest method is supplying the style tags as input
gr09,yes,data,synthetic-data,
gr10,yes,architecture,others-data,unsure whose recordings trained the style tokens
gr11,no,preference,synthetic-data,unsure closest method is preference because annotators judge pairs of generated clips
gr12,no,preference,real-data,unsure closest method is preference because his blind choices serve as a measure
gr13,yes,input,others-data,
gr14,yes,input,others-data,
gr15,yes,architecture,others-data,unsure whose speech the vocoders use
gr16,yes,input,others-data,
gr17,no,data,real-data,unsure closest method is data because the point concerns features stored for each take
gr18,no,input,others-data,unsure closest method is passing style markup to preset voices
gr19,yes,preference,others-data,
gr20,yes,data,synthetic-data,
gr21,yes,data,others-data,
gr22,yes,input,others-data,
gr23,yes,input,real-data,The model retrieves preferences inferred from his edits at run time
gr24,yes,weights,others-data,
gr25,yes,input,others-data,unsure whose timbre and emotion references supplied the test
gr26,no,data,synthetic-data,unsure closest method concerns using licensed teacher outputs as training data
gr27,yes,weights,others-data,
gr28,no,input,real-data,The point selects few-shot prompting as an evaluation baseline
gr29,yes,input,others-data,The first finding measures how much prompting improves author similarity
gr30,yes,input,others-data,unsure whose reference recording the Base model uses
gr31,yes,data,synthetic-data,
gr32,yes,data,others-data,
gr33,yes,input,mixed-data,
gr34,yes,weights,real-data,unsure whose few texts supply the local training
gr35,yes,weights,synthetic-data,
gr36,yes,weights,others-data,
gr37,yes,weights,others-data,
gr38,yes,architecture,others-data,
gr39,yes,input,others-data,
gr40,no,architecture,synthetic-data,unsure local size and runtime appear central alongside the prosody finding
