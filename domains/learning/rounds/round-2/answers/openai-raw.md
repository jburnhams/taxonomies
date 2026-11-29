# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T18:53:57Z to 2026-11-29T18:54:50Z (UTC), 53 s. Tokens: 26159 in, 2016 out (1282 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `4f40985`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (45 rows, listed values only); no re-run.

## Reply

id,area,subject,authority,population,note
h01,evaluation,cross-subject,proposal,unstated,
h02,content,maths,research,mixed-age,unsure predictive link suggests which skills to prioritise
h03,sequencing,literacy,proposal,unstated,
h04,content,cross-subject,guidance,unstated,
h05,assessment,cross-subject,statute,early-years,
h06,sequencing,cross-subject,proposal,unstated,
h07,learner-model,cross-subject,research,unstated,
h08,content,cross-subject,proposal,early-years,
h09,engagement,cross-subject,review,mixed-age,
h10,learner-model,cross-subject,research,unstated,
h11,instruction,maths,review,early-years,
h12,content,cross-subject,guidance,unstated,
h13,content,maths,guidance,mixed-age,
h14,assessment,cross-subject,research,unstated,
h15,content,literacy,statute,mixed-age,unsure binding status of the standards
h16,sequencing,cross-subject,research,unstated,
h17,sequencing,cross-subject,research,unstated,
h18,content,maths,research,early-years,
h19,content,literacy,guidance,mixed-age,unsure age span of Early and First levels
h20,content,maths,research,unstated,
h21,content,cross-subject,statute,mixed-age,
h22,practice,literacy,statute,unstated,
h23,instruction,cross-subject,research,unstated,
h24,sequencing,cross-subject,research,adult,unsure adult status inferred from Mechanical Turk
h25,instruction,cross-subject,review,early-years,
h26,sequencing,cross-subject,proposal,unstated,
h27,content,cross-subject,guidance,early-years,
h28,instruction,maths,review,mixed-age,
h29,sequencing,cross-subject,research,unstated,
h30,assessment,cross-subject,guidance,mixed-age,
h31,governance,cross-subject,review,unstated,
h32,practice,cross-subject,review,unstated,
h33,content,maths,statute,early-years,unsure binding status of the Singapore syllabus
h34,content,maths,guidance,early-years,
h35,governance,cross-subject,proposal,unstated,
h36,instruction,cross-subject,guidance,early-years,
h37,engagement,cross-subject,research,unstated,
h38,instruction,cross-subject,guidance,early-years,unsure programme marketing page
h39,engagement,cross-subject,proposal,unstated,
h40,governance,cross-subject,statute,unstated,
h41,instruction,literacy,guidance,mixed-age,
h42,evaluation,cross-subject,review,unstated,
h43,assessment,maths,statute,unstated,unsure binding status of the cited NI curriculum provision
h44,instruction,cross-subject,research,school-age,
h45,evaluation,maths,review,mixed-age,
