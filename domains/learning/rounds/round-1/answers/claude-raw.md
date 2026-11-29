# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T18:29:28Z to 2026-11-29T18:30:28Z (UTC), 60 s. Tokens: 15232 in, 6093 out (4874 thinking); list-price equivalent $0.24, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `12acbe3`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (45 rows, listed values only); no re-run.

## Reply

```
id,area,subject,authority,population,note
r01,content,literacy,guidance,early-years,"unsure: population inferred from phases, no age label shown"
r02,assessment,literacy,statute,school-age,
r03,instruction,literacy,research,early-years,
r04,content,oral-language,review,unstated,"unsure: area (predictor of comprehension); no learners named"
r05,content,literacy,statute,mixed-age,
r06,learner-model,maths,proposal,early-years,
r07,sequencing,cross-subject,research,unstated,"unsure: learners' own study choice; ""people"" not a population label"
r08,instruction,literacy,review,unstated,
r09,assessment,cross-subject,statute,early-years,
r10,sequencing,cross-subject,review,unstated,"unsure: authority, Doroudi synthesises 41 studies"
r11,assessment,cross-subject,research,unstated,
r12,content,maths,statute,early-years,
r13,practice,cross-subject,review,unstated,"unsure: area, practice effects cited in evaluation doc"
r14,engagement,cross-subject,research,unstated,
r15,content,maths,statute,unstated,"unsure: authority, cross-reference to several curricula"
r16,content,maths,guidance,early-years,"unsure: subject, numeracy named first of several"
r17,content,literacy,statute,early-years,
r18,content,maths,guidance,mixed-age,"unsure: authority, draft curriculum not yet binding"
r19,instruction,cross-subject,review,mixed-age,
r20,assessment,maths,statute,school-age,
r21,content,maths,guidance,early-years,"unsure: subject, numeracy named first"
r22,instruction,maths,review,school-age,"unsure: area, could be practice (fact retrieval)"
r23,assessment,cross-subject,guidance,unstated,"unsure: authority, mix of benchmarks and drafts"
r24,evaluation,cross-subject,review,unstated,"unsure: ""children"" without stage label"
r25,instruction,cross-subject,review,unstated,
r26,instruction,maths,review,mixed-age,
r27,content,maths,proposal,unstated,
r28,content,cross-subject,guidance,mixed-age,"unsure: authority, government policy response not law"
r29,instruction,literacy,guidance,unstated,
r30,instruction,literacy,guidance,unstated,"unsure: authority, Wales draft"
r31,evaluation,maths,research,mixed-age,
r32,governance,cross-subject,guidance,early-years,
r33,content,maths,review,early-years,"unsure: area and population, predicts later maths"
r34,assessment,cross-subject,proposal,unstated,
r35,sequencing,cross-subject,research,unstated,
r36,instruction,oral-language,proposal,unstated,"unsure: area, could be engagement (adult's part)"
r37,evaluation,cross-subject,review,mixed-age,
r38,content,maths,statute,early-years,
r39,assessment,cross-subject,research,unstated,
r40,learner-model,cross-subject,research,unstated,"unsure: authority, source not named"
r41,instruction,literacy,review,mixed-age,
r42,learner-model,cross-subject,research,unstated,
r43,content,literacy,statute,mixed-age,
r44,instruction,oral-language,proposal,unstated,"unsure: area, could be practice (recurrence)"
r45,sequencing,cross-subject,research,adult,
```
