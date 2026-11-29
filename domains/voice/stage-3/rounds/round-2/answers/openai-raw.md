# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:12:57Z (UTC), 44 s. Tokens: 24578 in, 1647 out (1130 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

id,in_area,method,origin,note
gh01,yes,input,real-data,unsure whose examples supply the style controls
gh02,no,input,real-data,The bake-off standardises reference clips across teachers
gh03,yes,input,real-data,
gh04,yes,data,mixed-data,
gh05,no,data,others-data,The pipeline cleans and filters found recordings
gh06,yes,input,real-data,
gh07,yes,data,mixed-data,
gh08,yes,data,real-data,
gh09,yes,preference,real-data,The likelihood gain scores examples for retriever training
gh10,yes,architecture,others-data,
gh11,yes,input,real-data,
gh12,no,weights,others-data,
gh13,yes,input,real-data,
gh14,yes,data,synthetic-data,
gh15,no,input,real-data,
gh16,yes,input,real-data,
gh17,no,input,real-data,The comparison tests whether models act on remembered preferences
gh18,yes,architecture,others-data,
gh19,yes,weights,real-data,
gh20,yes,preference,others-data,
gh21,no,input,others-data,The finding concerns how EmotionML categories encode arousal
gh22,yes,weights,real-data,
gh23,no,data,synthetic-data,
gh24,yes,weights,real-data,
gh25,yes,preference,real-data,
gh26,yes,weights,real-data,
gh27,yes,weights,real-data,
gh28,yes,preference,real-data,unsure who supplied the samples or preferences
gh29,yes,input,real-data,
gh30,yes,data,synthetic-data,The filters decide which teacher audio enters training
gh31,yes,data,synthetic-data,
gh32,yes,architecture,real-data,
gh33,yes,data,synthetic-data,
gh34,no,data,others-data,The corpus builders segment and check existing recordings
gh35,yes,data,synthetic-data,The model-generated captions supply the training labels
gh36,yes,data,synthetic-data,
gh37,no,weights,real-data,unsure whose private examples would be used
gh38,yes,architecture,others-data,unsure whose speech supplies the token training data
gh39,yes,architecture,real-data,unsure whose recordings train the student's duration model
gh40,yes,input,real-data,
