# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:13:00Z (UTC), 47 s. Tokens: 13111 in, 4605 out (3642 thinking); list-price equivalent $0.19, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

```
id,in_area,method,origin,note
gh01,yes,input,real-data,"unsure: survey of control strategies; its one experiment is evaluation"
gh02,no,input,real-data,"unsure: inputs to a teacher bake-off, i.e. a test"
gh03,yes,input,real-data,"unsure: opens with retirement and licence status"
gh04,yes,data,mixed-data,
gh05,yes,data,others-data,"unsure: found-data filtering is close to preparation; licence point is governance"
gh06,yes,input,real-data,"unsure: reference encoder could be architecture"
gh07,yes,data,mixed-data,
gh08,yes,data,real-data,
gh09,yes,input,real-data,
gh10,yes,architecture,real-data,"unsure: origin, since the item gives LJ Speech/VCTK results"
gh11,yes,input,real-data,
gh12,no,weights,real-data,"unsure: privacy (governance); Enron corpus could be others-data"
gh13,yes,input,real-data,
gh14,yes,data,synthetic-data,
gh15,no,input,real-data,evaluation
gh16,yes,input,real-data,
gh17,yes,input,real-data,
gh18,yes,architecture,real-data,
gh19,yes,weights,real-data,
gh20,yes,preference,others-data,"unsure: generic AI-judge rewards on LibriSpeech text"
gh21,no,architecture,others-data,"unsure: EmotionML markup is representation"
gh22,yes,weights,real-data,
gh23,no,input,synthetic-data,"unsure: benchmark (evaluation) with LLM-made test cases"
gh24,yes,weights,real-data,
gh25,yes,preference,real-data,
gh26,yes,weights,real-data,
gh27,yes,weights,real-data,
gh28,yes,preference,real-data,"unsure: pairs of model samples chosen by him"
gh29,yes,input,real-data,
gh30,yes,data,synthetic-data,"unsure: filtering teacher audio out of the pool"
gh31,yes,data,synthetic-data,
gh32,yes,architecture,real-data,
gh33,yes,data,synthetic-data,
gh34,no,data,others-data,"unsure: corpus cleaning is close to preparation"
gh35,yes,data,others-data,"unsure: captions are machine-made"
gh36,yes,data,synthetic-data,
gh37,no,weights,real-data,"governance (privacy)"
gh38,yes,architecture,real-data,"unsure: inference-time search is the main result"
gh39,yes,architecture,real-data,
gh40,yes,input,real-data,"unsure: the fine-tuning on 50 other speakers would be weights/others-data"
```
