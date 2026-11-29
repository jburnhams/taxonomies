# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T20:52:18Z to 2026-11-29T20:52:43Z (UTC), 25 s. Tokens: 24304 in, 979 out (411 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `7531e38`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (32 rows, listed values only); no re-run.

## Reply

id,area,subject,authority,population,note
w10,engagement,cross-subject,review,unstated,unsure whether effects pool studies
w30,sequencing,cross-subject,research,unstated,
w12,engagement,cross-subject,proposal,unstated,children's ages unspecified
w32,engagement,cross-subject,research,unstated,
w27,engagement,cross-subject,review,mixed-age,
w16,governance,cross-subject,statute,unstated,
w09,engagement,cross-subject,review,mixed-age,
w18,governance,cross-subject,guidance,early-years,
w17,governance,cross-subject,guidance,unstated,
w21,engagement,cross-subject,proposal,unstated,child's age unspecified
w15,instruction,cross-subject,review,early-years,unsure whether pre-readers were studied directly
w14,governance,cross-subject,statute,unstated,
w20,engagement,cross-subject,research,unstated,
w26,sequencing,cross-subject,research,adult,
w31,instruction,cross-subject,research,unstated,
w03,practice,cross-subject,review,unstated,unsure whether comparison pools studies
w19,governance,cross-subject,review,unstated,unsure whether figures come from a synthesis
w22,engagement,cross-subject,review,unstated,unsure whether adult-support finding pools studies
w04,practice,maths,research,school-age,
w06,sequencing,cross-subject,research,unstated,
w29,engagement,cross-subject,research,unstated,next-day activity measures return to play
w05,learner-model,cross-subject,research,unstated,
w23,practice,cross-subject,research,adult,
w01,practice,cross-subject,review,unstated,
w11,engagement,cross-subject,research,early-years,
w13,instruction,cross-subject,review,unstated,
w08,sequencing,cross-subject,review,unstated,
w25,practice,cross-subject,research,adult,unsure because art has no subject value
w24,practice,cross-subject,research,adult,
w07,instruction,cross-subject,research,unstated,unsure whether feedback finding pools studies
w28,practice,cross-subject,review,mixed-age,
w02,practice,cross-subject,review,unstated,
