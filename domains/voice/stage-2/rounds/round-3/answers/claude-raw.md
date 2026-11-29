# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T04:12:31Z to 2026-11-29T04:12:56Z (UTC), 25 s. Tokens: 9072 in, 2106 out (1640 thinking); list-price equivalent $0.11, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `5214abd`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (12 rows, listed values only); no re-run.

## Reply

```
id,in_area,component,judge,reference,note
ep01,no,use,any-judge,other-output,"generation comparison (fine-tune vs prompting); judge not named for the pairwise"
ep02,no,procedure,jonathan,request,"coaching is preparation; forced-choice style identification checked against the requested style"
ep03,no,use,jonathan,real-reference,"choosing a teacher model is generation; first decision rule is his pairwise choice vs real take"
ep04,no,use,any-judge,real-reference,"amount of synthetic data is generation; judge for the pairwise not named"
ep05,yes,use,jonathan,real-reference,"primary outcome; real replies mixed in"
ep06,yes,test-material,any-judge,real-reference,"unsure: first named is the held-out set, taken as held-out real data"
ep07,yes,judge-quality,llm-judge,other-output,
ep08,no,use,any-judge,other-output,"minutes of data per kind is preparation/generation; compared with the previous step"
ep09,yes,use,llm-judge,other-output,
ep10,yes,judge-quality,automatic-metric,request,"first named metric is WER, measured against the text"
ep11,no,use,jonathan,other-output,"example selection is generation; his pairwise choice between arms"
ep12,yes,use,jonathan,real-reference,
```
