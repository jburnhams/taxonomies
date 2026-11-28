# Rater gemini: raw reply

- **CLI**: Antigravity `agy` 1.5.19, `agy -p "<prompt>" --output-format json --print-timeout 1800s --disable-slash-commands --sandbox --model gemini-4-carbon-high`.
- **Model**: `gemini-4-carbon-high` (Gemini 4 Carbon, High). No MCP servers configured; 1 turn.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:30:49Z (UTC), 1116 s. Tokens: 16717 in, 80762 out (80217 thinking), on the Google AI plan.
- **Not removable**: Antigravity's own system prompt.
- Prompt: the whole of `prompt-gemini.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

id,in_area,method,origin,note
gh01,yes,input,real-data,
gh02,no,input,real-data,
gh03,yes,input,real-data,
gh04,yes,data,mixed-data,
gh05,no,data,others-data,
gh06,yes,architecture,others-data,
gh07,yes,data,mixed-data,
gh08,yes,data,real-data,
gh09,yes,input,real-data,
gh10,yes,architecture,real-data,
gh11,yes,input,real-data,
gh12,no,weights,real-data,
gh13,yes,input,real-data,
gh14,yes,data,synthetic-data,
gh15,no,input,real-data,
gh16,yes,input,real-data,
gh17,yes,input,real-data,
gh18,yes,architecture,real-data,
gh19,yes,weights,real-data,
gh20,yes,preference,synthetic-data,
gh21,no,input,others-data,
gh22,yes,weights,real-data,
gh23,no,data,synthetic-data,unsure: test cases and judge not voice generation
gh24,yes,weights,real-data,
gh25,yes,preference,real-data,
gh26,yes,weights,real-data,
gh27,yes,weights,real-data,
gh28,yes,preference,real-data,
gh29,yes,input,real-data,
gh30,yes,data,synthetic-data,
gh31,yes,data,synthetic-data,
gh32,yes,architecture,real-data,
gh33,yes,data,synthetic-data,
gh34,no,data,others-data,
gh35,yes,data,others-data,
gh36,yes,data,synthetic-data,
gh37,no,weights,real-data,
gh38,yes,input,real-data,
gh39,yes,architecture,real-data,
gh40,yes,weights,others-data,
