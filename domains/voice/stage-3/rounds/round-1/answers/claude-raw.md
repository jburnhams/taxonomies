# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-28T15:39:48Z to 2026-11-28T15:40:49Z (UTC), 61 s. Tokens: 12968 in, 5769 out (4878 thinking); list-price equivalent $0.21, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `5ef928e`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

```
id,in_area,method,origin,note
gr01,yes,input,real-data,"unsure: model README, origin assumes his reference clip"
gr02,yes,preference,others-data,
gr03,no,input,synthetic-data,evaluation: similarity vs listeners
gr04,no,input,synthetic-data,governance: authorship and ownership
gr05,no,data,synthetic-data,evaluation: probing MOS predictors
gr06,yes,input,real-data,
gr07,yes,preference,real-data,
gr08,no,data,others-data,representation: style vocabulary
gr09,yes,data,synthetic-data,
gr10,yes,architecture,others-data,
gr11,no,preference,others-data,evaluation: trained judge
gr12,no,input,real-data,evaluation: measures for teacher bake-off
gr13,yes,input,others-data,
gr14,yes,input,real-data,"unsure: evidence is from others' accented speakers"
gr15,yes,architecture,others-data,
gr16,yes,input,real-data,"unsure: benchmark, but finding is about reference length"
gr17,no,data,real-data,preparation: per-take features
gr18,no,input,others-data,representation: SSML
gr19,yes,preference,others-data,"unsure: takes may be synthetic"
gr20,yes,data,synthetic-data,
gr21,yes,data,others-data,
gr22,yes,input,others-data,
gr23,yes,input,real-data,"unsure: learning from edits, but via retrieval with no training"
gr24,yes,weights,others-data,
gr25,yes,input,real-data,
gr26,no,input,synthetic-data,governance: licences
gr27,yes,weights,real-data,"unsure: initial-state tuning counted as weights"
gr28,yes,input,real-data,"unsure: baselines for the test matrix, could be evaluation"
gr29,yes,input,real-data,"unsure: benchmark, but finding is about prompting"
gr30,yes,input,real-data,
gr31,yes,data,synthetic-data,
gr32,yes,data,mixed-data,
gr33,yes,input,real-data,
gr34,yes,weights,real-data,
gr35,yes,weights,synthetic-data,
gr36,yes,weights,real-data,
gr37,yes,weights,others-data,
gr38,yes,architecture,real-data,"unsure: single-speaker corpus treated as target's own"
gr39,yes,input,real-data,
gr40,yes,architecture,synthetic-data,"unsure: student spec, could be weights or operations"
```
