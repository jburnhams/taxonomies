# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-30T06:55:50Z to 2026-11-30T06:56:39Z (UTC), 49 s. Tokens: 14763 in, 4637 out (3802 thinking); list-price equivalent $0.21, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `79471b2`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply

```
id,area,use,evidence,note
r01,records,media,account,"unsure: a dataset licence, could be governance"
r02,selection,any,offline-data,"unsure: position effects could be signals"
r03,prediction,any,offline-data,
r04,evaluation,any,account,
r05,governance,elearning,proposal,
r06,values,any,account,
r07,evaluation,any,simulation,
r08,evaluation,any,proposal,
r09,signals,any,proposal,
r10,prediction,any,live-test,
r11,signals,any,offline-data,
r12,evaluation,any,offline-data,"unsure: off-policy learning, not only evaluation"
r13,values,any,account,
r14,records,elearning,proposal,
r15,evaluation,elearning,simulation,"unsure: could be exploration"
r16,selection,elearning,proposal,"unsure: rest arm, could be governance or prediction"
r17,records,any,account,
r18,governance,elearning,proposal,
r19,exploration,any,simulation,
r20,selection,any,theory,
r21,selection,any,offline-data,
r22,selection,any,account,
r23,selection,any,proposal,
r24,exploration,any,proposal,
r25,governance,elearning,proposal,
r26,evaluation,any,offline-data,
r27,values,any,account,
r28,planning,elearning,proposal,
r29,prediction,any,offline-data,"unsure: censoring could be signals"
r30,prediction,media,proposal,
r31,governance,elearning,account,
r32,signals,media,account,
r33,values,media,proposal,
r34,exploration,elearning,small-study,
r35,prediction,any,offline-data,
r36,prediction,any,live-test,
r37,signals,any,proposal,"unsure: citation correction, no area of its own"
r38,prediction,media,account,
r39,planning,any,theory,
r40,prediction,any,proposal,
r41,evaluation,any,offline-data,"unsure: logger support, could be exploration"
r42,values,any,proposal,
r43,exploration,any,simulation,
r44,values,media,proposal,
r45,representation,any,offline-data,
r46,exploration,any,theory,
r47,values,any,account,
r48,prediction,elearning,proposal,
r49,evaluation,any,offline-data,"unsure: off-policy learning, not only evaluation"
r50,governance,elearning,account,
```
