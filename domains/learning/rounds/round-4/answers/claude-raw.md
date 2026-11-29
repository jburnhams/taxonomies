# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T20:52:18Z to 2026-11-29T20:53:13Z (UTC), 55 s. Tokens: 12409 in, 5445 out (4593 thinking); list-price equivalent $0.20, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `7531e38`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (32 rows, listed values only); no re-run.

## Reply

```
id,area,subject,authority,population,note
w10,engagement,cross-subject,review,unstated,"unsure: source kind not stated, pooled effects suggest a meta-analysis"
w30,sequencing,cross-subject,research,unstated,
w12,engagement,cross-subject,proposal,unstated,
w32,engagement,cross-subject,research,unstated,
w27,engagement,cross-subject,review,mixed-age,"unsure: source not named, age-split effects suggest a meta-analysis"
w16,governance,cross-subject,statute,unstated,
w09,engagement,cross-subject,review,mixed-age,
w18,governance,cross-subject,guidance,early-years,
w17,governance,cross-subject,guidance,unstated,"unsure: WCAG is a technical standard, binding only where law adopts it"
w21,engagement,cross-subject,proposal,unstated,
w15,instruction,cross-subject,review,early-years,"unsure: pre-readers named as target, evidence learners not named"
w14,governance,cross-subject,statute,unstated,
w20,engagement,cross-subject,research,unstated,
w26,sequencing,cross-subject,research,adult,
w31,instruction,cross-subject,research,unstated,
w03,practice,cross-subject,research,unstated,"unsure: source kind not stated"
w19,governance,cross-subject,research,unstated,"unsure: report surveys, not clearly one study or a synthesis"
w22,engagement,literacy,review,unstated,"unsure: GraphoGame implies literacy but names no subject, source kind not stated"
w04,practice,maths,research,school-age,
w06,sequencing,cross-subject,research,unstated,
w29,evaluation,cross-subject,research,unstated,"unsure: deployed A/B effect of a forgetting model, could be learner-model"
w05,learner-model,cross-subject,research,unstated,
w23,practice,cross-subject,research,adult,
w01,practice,cross-subject,review,unstated,
w11,engagement,cross-subject,research,early-years,
w13,instruction,cross-subject,review,unstated,
w08,sequencing,cross-subject,review,unstated,
w25,practice,cross-subject,research,adult,
w24,practice,cross-subject,research,adult,
w07,instruction,cross-subject,research,unstated,
w28,practice,cross-subject,review,mixed-age,
w02,practice,cross-subject,review,unstated,
```
