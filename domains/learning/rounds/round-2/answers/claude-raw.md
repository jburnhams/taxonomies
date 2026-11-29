# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T18:53:57Z to 2026-11-29T18:54:52Z (UTC), 55 s. Tokens: 15344 in, 5606 out (4540 thinking); list-price equivalent $0.23, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `4f40985`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (45 rows, listed values only); no re-run.

## Reply

```
id,area,subject,authority,population,note
h01,evaluation,cross-subject,proposal,unstated,
h02,content,maths,research,mixed-age,"unsure: predictive correlation, closest to which early content matters"
h03,sequencing,literacy,proposal,unstated,
h04,content,cross-subject,guidance,unstated,"unsure: official review, not a synthesis of studies"
h05,content,cross-subject,statute,early-years,
h06,sequencing,cross-subject,proposal,unstated,
h07,learner-model,cross-subject,research,unstated,
h08,content,cross-subject,proposal,early-years,
h09,engagement,cross-subject,review,mixed-age,
h10,learner-model,cross-subject,research,unstated,
h11,instruction,maths,review,early-years,
h12,content,cross-subject,guidance,early-years,
h13,content,maths,guidance,mixed-age,
h14,assessment,cross-subject,research,unstated,
h15,content,literacy,statute,mixed-age,"unsure: US state-adopted standards, do not bind Flashtap"
h16,sequencing,cross-subject,research,unstated,
h17,sequencing,cross-subject,research,unstated,
h18,content,maths,research,early-years,
h19,content,literacy,guidance,mixed-age,
h20,content,maths,research,early-years,
h21,content,cross-subject,statute,mixed-age,
h22,practice,literacy,statute,mixed-age,
h23,instruction,cross-subject,research,unstated,
h24,sequencing,cross-subject,research,adult,
h25,instruction,cross-subject,review,early-years,
h26,sequencing,cross-subject,proposal,unstated,
h27,content,cross-subject,guidance,early-years,
h28,instruction,maths,review,mixed-age,"unsure: names maths only as a subgroup"
h29,sequencing,cross-subject,research,unstated,
h30,assessment,cross-subject,guidance,mixed-age,
h31,governance,cross-subject,review,unstated,
h32,practice,cross-subject,review,unstated,"unsure: classrooms named, no ages"
h33,content,maths,statute,early-years,
h34,content,maths,guidance,early-years,
h35,governance,cross-subject,proposal,unstated,
h36,instruction,cross-subject,guidance,early-years,
h37,engagement,cross-subject,research,unstated,"unsure: app quality scores, could be evaluation"
h38,content,cross-subject,guidance,early-years,"unsure: marketing page, no content listed"
h39,engagement,cross-subject,proposal,unstated,
h40,governance,cross-subject,statute,unstated,
h41,instruction,literacy,guidance,mixed-age,
h42,evaluation,cross-subject,review,unstated,
h43,assessment,maths,statute,unstated,"unsure: shapes and counting imply maths without naming it"
h44,instruction,cross-subject,research,school-age,
h45,evaluation,cross-subject,review,unstated,
```
