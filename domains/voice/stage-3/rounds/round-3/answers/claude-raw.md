# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-28T16:34:50Z to 2026-11-28T16:35:33Z (UTC), 43 s. Tokens: 12951 in, 3942 out (3150 thinking); list-price equivalent $0.18, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `25e7aca`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

```
id,in_area,method,origin,note
gf01,yes,input,others-data,"unsure: style class texts are sentiment/emotion sets, not his"
gf02,yes,input,real-data,
gf03,yes,weights,real-data,
gf04,yes,weights,real-data,
gf05,no,input,others-data,"unsure: evaluation item, no method fits"
gf06,yes,data,synthetic-data,"unsure: editing by instruction could be input"
gf07,yes,weights,others-data,
gf08,yes,input,others-data,"unsure: prebuilt voices, not his clip; tags lean representation"
gf09,yes,input,real-data,
gf10,yes,data,synthetic-data,
gf11,yes,weights,real-data,
gf12,yes,input,real-data,
gf13,yes,architecture,real-data,
gf14,yes,data,mixed-data,"unsure: budget split across speakers, could be others-data"
gf15,yes,preference,real-data,"unsure: simulated GPT-4o users could make it others-data"
gf16,yes,input,real-data,
gf17,no,input,real-data,"evaluation harness; generation scripts are its first part"
gf18,yes,architecture,real-data,
gf19,yes,input,real-data,
gf20,yes,input,real-data,
gf21,yes,input,real-data,
gf22,yes,data,others-data,"unsure: pipeline could be preparation"
gf23,yes,input,real-data,
gf24,yes,weights,real-data,
gf25,yes,weights,real-data,
gf26,yes,input,real-data,
gf27,yes,input,real-data,
gf28,yes,weights,real-data,
gf29,yes,input,real-data,
gf30,yes,weights,real-data,
gf31,yes,data,others-data,
gf32,yes,architecture,real-data,
gf33,no,architecture,synthetic-data,"unsure: governance item, no method fits"
gf34,no,input,others-data,"unsure: evaluation item, no method fits"
gf35,yes,input,real-data,
gf36,yes,weights,real-data,
gf37,yes,weights,real-data,
gf38,yes,input,real-data,
gf39,yes,architecture,real-data,
gf40,yes,architecture,real-data,
```
