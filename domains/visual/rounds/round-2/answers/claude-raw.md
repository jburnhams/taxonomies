# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-30T18:26:24Z to 2026-11-30T18:27:16Z (UTC), 51 s. Tokens: 15696 in, 5494 out (4492 thinking); list-price equivalent $0.23, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `bd7494a`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply

```
id,task,grounding,evidence,note
h01,generation,same-subject,benchmark,
h02,records,single-image,proposal,"unsure: storage of restoration layers vs restoration"
h03,restoration,same-capture,proposal,
h04,estimation,single-image,proposal,"unsure: our own inference outside a proposal heading; account possible"
h05,geometry,single-image,proposal,"unsure: grounding of an Open fetch list"
h06,estimation,single-image,account,
h07,generation,same-subject,proposal,
h08,restoration,same-subject,benchmark,
h09,records,none,proposal,
h10,restoration,single-image,account,
h11,generation,same-subject,account,
h12,restoration,single-image,benchmark,
h13,evaluation,single-image,proposal,
h14,evaluation,single-image,account,
h15,recognition,single-image,account,"unsure: numbers truncated from item"
h16,evaluation,single-image,benchmark,"unsure: 'equals RingNet' as measured result vs proposal"
h17,estimation,single-image,proposal,
h18,estimation,single-image,account,
h19,recognition,same-subject,proposal,
h20,geometry,single-image,benchmark,
h21,evaluation,single-image,benchmark,"unsure: grounding of human-judgement protocol"
h22,restoration,same-subject,proposal,
h23,restoration,single-image,benchmark,
h24,recognition,same-subject,account,"unsure: clustering as same-subject; numbers truncated"
h25,recognition,same-subject,proposal,
h26,estimation,single-image,proposal,
h27,geometry,same-capture,benchmark,
h28,recognition,same-subject,proposal,"unsure: dataset could serve evaluation"
h29,restoration,single-image,theory,
h30,restoration,same-subject,proposal,
h31,estimation,single-image,account,
h32,restoration,same-subject,proposal,
h33,restoration,same-capture,proposal,
h34,generation,same-subject,account,
h35,records,single-image,proposal,"unsure: storage vs dating task"
h36,records,none,proposal,
h37,generation,single-image,proposal,
h38,generation,same-subject,benchmark,"unsure: general image prompt; same-subject when used for identity"
h39,geometry,same-subject,proposal,
h40,recognition,single-image,proposal,
h41,restoration,single-image,proposal,
h42,recognition,same-subject,proposal,
h43,restoration,single-image,account,
h44,evaluation,single-image,account,
h45,records,none,account,
h46,restoration,single-image,proposal,
h47,evaluation,single-image,account,
h48,detection,single-image,proposal,
h49,restoration,single-image,proposal,
h50,records,single-image,proposal,"unsure: none vs single-image for capture typing"
```
