# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-28T15:39:48Z to 2026-11-28T15:40:34Z (UTC), 46 s. Tokens: 13269 in, 4360 out (3173 thinking); list-price equivalent $0.19, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `5ef928e`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

```
id,in_area,component,judge,reference,note
er01,no,use,automatic-metric,real-reference,"unsure: generation method; component nominal"
er02,yes,judge-quality,automatic-metric,real-reference,
er03,no,use,listeners,alone,"unsure: generation (vocoder); component nominal"
er04,yes,judge-quality,automatic-metric,alone,
er05,yes,use,llm-judge,request,"unsure: reference is the facts to convey, perturbation set built from his real mail"
er06,yes,judge-quality,automatic-metric,real-reference,
er07,no,test-material,automatic-metric,real-reference,"unsure: about which examples the generator gets; could be leakage"
er08,yes,procedure,listeners,alone,
er09,no,test-material,automatic-metric,request,"unsure: corpus curation, preparation/generation"
er10,yes,test-material,any-judge,real-reference,
er11,no,use,automatic-metric,request,"unsure: generation model; component nominal"
er12,yes,procedure,listeners,real-reference,"unsure: reference not stated"
er13,yes,procedure,listeners,real-reference,
er14,yes,judge-quality,automatic-metric,alone,
er15,no,use,automatic-metric,request,"unsure: generation model; component nominal"
er16,no,use,automatic-metric,request,"unsure: training method; benchmarks only"
er17,yes,judge-quality,automatic-metric,alone,
er18,no,test-material,automatic-metric,real-reference,"unsure: prompt choice for generation"
er19,yes,judge-quality,listeners,alone,
er20,yes,judge-quality,automatic-metric,real-reference,
er21,no,use,automatic-metric,real-reference,"unsure: generation method; component nominal"
er22,yes,judge-quality,llm-judge,other-output,
er23,no,use,automatic-metric,request,"unsure: training rewards, generation"
er24,yes,procedure,automatic-metric,real-reference,"unsure: could be use; reference is his sent version"
er25,yes,judge-quality,automatic-metric,request,
er26,no,test-material,automatic-metric,real-reference,"unsure: benchmark, but point is reference-clip length for cloning"
er27,yes,procedure,listeners,real-reference,
er28,no,use,automatic-metric,request,"unsure: synthetic-data ASR training"
er29,yes,procedure,listeners,alone,
er30,yes,judge-quality,automatic-metric,alone,
er31,no,use,automatic-metric,request,"unsure: generation model; component nominal"
er32,yes,judge-quality,automatic-metric,real-reference,
er33,yes,judge-quality,automatic-metric,real-reference,
er34,yes,judge-quality,automatic-metric,real-reference,
er35,no,use,listeners,alone,"unsure: generation model; component nominal"
er36,no,use,listeners,alone,"unsure: generation method; component nominal"
er37,yes,use,automatic-metric,real-reference,"unsure: result read against calibrated floor; could be generation or judge-quality"
er38,no,use,automatic-metric,real-reference,"unsure: fine-tuning finding, generation"
er39,yes,test-material,any-judge,real-reference,
er40,no,use,listeners,alone,"unsure: generation (vocoder); component nominal"
```
