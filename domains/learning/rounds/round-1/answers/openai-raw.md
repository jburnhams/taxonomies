# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T18:29:28Z to 2026-11-29T18:30:25Z (UTC), 57 s. Tokens: 26043 in, 2066 out (1328 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `12acbe3`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (45 rows, listed values only); no re-run.

## Reply

id,area,subject,authority,population,note
r01,content,literacy,guidance,unstated,
r02,assessment,literacy,statute,school-age,
r03,instruction,literacy,research,early-years,
r04,content,oral-language,review,unstated,unsure vocabulary is presented as a precursor to comprehension
r05,content,literacy,statute,mixed-age,
r06,learner-model,maths,proposal,early-years,
r07,sequencing,cross-subject,research,unstated,unsure learners choose their own study order
r08,instruction,literacy,review,unstated,
r09,assessment,maths,statute,early-years,
r10,sequencing,cross-subject,review,unstated,
r11,assessment,cross-subject,research,unstated,
r12,content,maths,statute,early-years,
r13,practice,cross-subject,review,unstated,
r14,engagement,cross-subject,research,unstated,
r15,content,maths,statute,early-years,unsure binding status of compared curricula is unstated
r16,content,maths,guidance,early-years,
r17,content,literacy,statute,early-years,
r18,content,maths,guidance,mixed-age,unsure closest fit for an official draft curriculum
r19,instruction,cross-subject,review,mixed-age,
r20,assessment,maths,statute,school-age,
r21,content,maths,guidance,early-years,
r22,practice,maths,review,school-age,
r23,assessment,maths,guidance,unstated,
r24,evaluation,maths,review,unstated,
r25,instruction,cross-subject,review,unstated,
r26,instruction,maths,review,mixed-age,
r27,assessment,maths,proposal,early-years,
r28,content,maths,guidance,mixed-age,unsure government response announces future curriculum changes
r29,instruction,literacy,guidance,unstated,
r30,instruction,literacy,guidance,unstated,
r31,evaluation,maths,research,mixed-age,
r32,governance,cross-subject,guidance,early-years,
r33,content,maths,review,early-years,
r34,assessment,cross-subject,proposal,unstated,
r35,sequencing,cross-subject,research,unstated,
r36,instruction,oral-language,proposal,unstated,
r37,evaluation,cross-subject,review,mixed-age,
r38,content,maths,statute,early-years,unsure binding status of Australian objectives is unstated
r39,assessment,cross-subject,research,unstated,
r40,learner-model,cross-subject,research,unstated,unsure KLI is the first identifiable source
r41,instruction,literacy,review,mixed-age,
r42,learner-model,cross-subject,research,unstated,
r43,content,literacy,statute,mixed-age,unsure national syllabus is presented without explicit binding status
r44,instruction,oral-language,proposal,unstated,
r45,sequencing,oral-language,research,adult,unsure adult population inferred from Mechanical Turk
