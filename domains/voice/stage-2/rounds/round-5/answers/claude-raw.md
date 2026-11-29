# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T05:09:29Z to 2026-11-29T05:09:43Z (UTC), 14 s. Tokens: 7953 in, 829 out (592 thinking); list-price equivalent $0.08, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `be43aee`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (5 rows, listed values only); no re-run.

## Reply

```
id,in_area,component,judge,reference,note
ex01,yes,judge-quality,llm-judge,real-reference,
ex02,yes,test-material,jonathan,request,"fixed word list is what is judged; the list is what was asked"
ex03,yes,procedure,jonathan,real-reference,"pairwise between drafts, but his real replies are an arm, so taken as the primary test against his real writing; other-output also arguable"
ex04,yes,procedure,automatic-metric,request,"WER against the text asked for; reporting and normaliser rule, not use"
ex05,yes,judge-quality,jonathan,alone,"test-retest consistency of him as judge; item names no comparison"
```
