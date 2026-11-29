# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:12:54Z (UTC), 41 s. Tokens: 11776 in, 3774 out (2940 thinking); list-price equivalent $0.16, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (30 rows, listed values only); no re-run.

## Reply

```
id,in_area,component,judge,reference,note
eh01,yes,test-material,automatic-metric,request,unsure: dataset/benchmark design; could be generation data
eh02,yes,test-material,any-judge,real-reference,
eh03,yes,judge-quality,automatic-metric,alone,
eh04,yes,judge-quality,automatic-metric,real-reference,
eh05,yes,test-material,automatic-metric,real-reference,
eh06,yes,test-material,automatic-metric,real-reference,unsure: benchmark task list with no judge details
eh07,yes,test-material,any-judge,real-reference,
eh08,yes,test-material,automatic-metric,real-reference,"unsure: first claim is a generation gain, point is leakage"
eh09,yes,judge-quality,automatic-metric,request,unsure: kept meaning measured against the input text
eh10,yes,judge-quality,automatic-metric,alone,
eh11,no,procedure,llm-judge,real-reference,unsure: critic in a generation loop
eh12,yes,use,automatic-metric,request,
eh13,yes,judge-quality,automatic-metric,alone,
eh14,yes,judge-quality,llm-judge,other-output,
eh15,no,use,listeners,alone,unsure: generation method with reported MOS
eh16,yes,procedure,llm-judge,other-output,
eh17,yes,procedure,listeners,other-output,
eh18,yes,judge-quality,llm-judge,other-output,
eh19,yes,judge-quality,llm-judge,other-output,
eh20,no,use,automatic-metric,request,unsure: metric used as a training reward
eh21,yes,procedure,llm-judge,other-output,
eh22,yes,procedure,automatic-metric,real-reference,
eh23,no,use,automatic-metric,real-reference,unsure: generation fine-tuning result
eh24,yes,procedure,listeners,alone,
eh25,no,test-material,listeners,request,unsure: about recording stimuli (preparation)
eh26,no,use,automatic-metric,real-reference,unsure: prompting result scored by a verifier
eh27,yes,procedure,any-judge,request,
eh28,no,use,listeners,real-reference,unsure: generation method
eh29,yes,procedure,listeners,alone,
eh30,no,use,automatic-metric,real-reference,unsure: generation method
```
