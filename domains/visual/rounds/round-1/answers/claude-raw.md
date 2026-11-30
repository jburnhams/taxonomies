# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-30T17:51:42Z to 2026-11-30T17:52:35Z (UTC), 52 s. Tokens: 14887 in, 5380 out (4275 thinking); list-price equivalent $0.22, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `2ce156e`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply

```
id,task,grounding,evidence,note
r01,restoration,single-image,benchmark,
r02,estimation,none,account,"unsure: first point is a citation correction on an age dataset"
r03,estimation,single-image,account,
r04,restoration,single-image,account,
r05,detection,single-image,benchmark,
r06,restoration,single-image,proposal,
r07,restoration,same-capture,theory,"unsure: aliasing cap is derived; some parts may be measured"
r08,recognition,same-subject,proposal,
r09,estimation,single-image,proposal,
r10,restoration,single-image,account,
r11,estimation,same-subject,benchmark,
r12,evaluation,same-subject,proposal,
r13,restoration,same-subject,proposal,"unsure: states size and timing read in a source, but these do not support the choice"
r14,generation,none,account,"unsure: generic adapter method; repo use is personal adapters"
r15,estimation,single-image,proposal,
r16,estimation,single-image,account,
r17,restoration,same-subject,proposal,
r18,estimation,single-image,proposal,
r19,estimation,same-subject,account,
r20,recognition,same-subject,proposal,
r21,estimation,single-image,proposal,"unsure: unread source, but item is an Open note"
r22,restoration,single-image,account,
r23,restoration,same-subject,account,
r24,geometry,none,proposal,
r25,evaluation,single-image,account,"unsure: grounding of a hallucination metric against truth"
r26,geometry,single-image,proposal,
r27,evaluation,same-subject,proposal,
r28,restoration,same-subject,account,
r29,evaluation,single-image,proposal,"unsure: FFHQ-Ref has references, but detection scores one output"
r30,restoration,same-subject,benchmark,
r31,restoration,single-image,benchmark,"unsure: could be evaluation, since DEX is the metric"
r32,recognition,single-image,account,"unsure: about the training data of a child recogniser"
r33,records,none,account,
r34,generation,single-image,account,
r35,generation,same-subject,proposal,
r36,estimation,same-subject,proposal,
r37,geometry,single-image,benchmark,"unsure: generic features; result stated without a number"
r38,recognition,single-image,proposal,"unsure: face quality could be detection"
r39,evaluation,same-subject,account,
r40,restoration,same-subject,benchmark,
r41,restoration,same-subject,proposal,
r42,estimation,single-image,account,
r43,evaluation,same-subject,benchmark,"unsure: first result is a restorer cost, but the point is about metrics"
r44,records,none,proposal,"unsure: process rule with no task fit"
r45,restoration,single-image,theory,"unsure: decision cites the perception-distortion theorem"
r46,evaluation,single-image,proposal,
r47,generation,same-subject,benchmark,
r48,geometry,same-subject,proposal,
r49,evaluation,same-subject,proposal,"unsure: a reporting rule for geometry; sibling margin uses relatives"
r50,generation,same-subject,account,
```
