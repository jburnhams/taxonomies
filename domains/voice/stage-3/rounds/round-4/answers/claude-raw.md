# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T04:29:04Z to 2026-11-29T04:29:19Z (UTC), 15 s. Tokens: 8469 in, 1120 out (770 thinking); list-price equivalent $0.09, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `f7ebf5f`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (9 rows, listed values only); no re-run.

## Reply

```
id,in_area,method,origin,note
gp01,yes,data,synthetic-data,"filtering synthetic clips out of the training pool, not checks on his takes"
gp02,yes,input,real-data,"unsure: learning from his edits, but the result is a preference sentence retrieved at run time with no training"
gp03,yes,preference,real-data,"unsure: both clips are generated, but the signal is his own choices"
gp04,yes,preference,real-data,"experiment comparing generation methods; first arm is DPO on his choices"
gp05,yes,data,mixed-data,amount of synthetic data next to real data
gp06,yes,data,mixed-data,real vs synthetic vs mixed weighting
gp07,yes,input,real-data,"unsure: the bake-off list includes fine-tuned teachers, but the revision is about instruction plus a cloned voice"
gp08,yes,preference,real-data,
gp09,yes,data,mixed-data,real-to-synthetic ratio and a real-only final fine-tune
```
