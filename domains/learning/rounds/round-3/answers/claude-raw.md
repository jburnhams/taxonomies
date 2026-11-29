# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T19:46:53Z to 2026-11-29T19:47:46Z (UTC), 53 s. Tokens: 13800 in, 4906 out (4024 thinking); list-price equivalent $0.20, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `1e2b363`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (37 rows, listed values only); no re-run.

## Reply

```
id,area,subject,authority,population,note
q01,content,science,statute,mixed-age,
q02,content,science,statute,school-age,
q03,assessment,science,statute,school-age,
q04,content,science,statute,school-age,
q05,content,science,statute,early-years,"unsure: CfE is non-statutory in law; only Early level named"
q06,content,science,statute,school-age,
q07,content,science,statute,mixed-age,
q08,content,science,statute,mixed-age,"unsure: progression steps, no ages named"
q09,instruction,science,review,mixed-age,
q10,instruction,science,review,school-age,
q11,instruction,science,review,mixed-age,"unsure: pupils' phase not stated"
q12,content,oral-language,guidance,mixed-age,"unsure: commission policy case, not a synthesis"
q13,learner-model,cross-subject,research,unstated,
q14,content,science,guidance,mixed-age,"unsure: expert-group framework; could be research"
q15,instruction,cross-subject,research,unstated,
q16,instruction,cross-subject,research,unstated,
q17,content,oral-language,statute,school-age,
q18,content,oral-language,guidance,mixed-age,
q19,instruction,cross-subject,review,mixed-age,"unsure: names science and vocabulary"
q20,content,oral-language,proposal,school-age,
q21,content,science,statute,early-years,
q22,assessment,science,statute,school-age,
q23,content,science,statute,school-age,
q24,content,science,guidance,mixed-age,"unsure: official review not yet law"
q25,assessment,science,review,unstated,
q26,assessment,science,review,unstated,
q27,assessment,science,review,mixed-age,
q28,instruction,cross-subject,guidance,unstated,"unsure: about children's preconceptions; could be learner-model"
q29,instruction,cross-subject,review,mixed-age,"unsure: names science and vocabulary"
q30,assessment,science,review,unstated,
q31,instruction,science,guidance,unstated,"unsure: synthesises several sources"
q32,content,science,proposal,early-years,
q33,assessment,cross-subject,proposal,unstated,
q34,sequencing,cross-subject,proposal,unstated,
q35,content,cross-subject,proposal,unstated,"unsure: science vocabulary, two subjects"
q36,instruction,science,proposal,unstated,
q37,instruction,science,proposal,unstated,"unsure: adult's part could be engagement"
```
