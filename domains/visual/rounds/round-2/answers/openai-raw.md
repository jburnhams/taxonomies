# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-30T18:26:24Z to 2026-11-30T18:27:22Z (UTC), 58 s. Tokens: 26264 in, 2343 out (1738 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `bd7494a`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply

id,task,grounding,evidence,note
h01,generation,single-image,benchmark,
h02,records,single-image,proposal,
h03,restoration,same-capture,proposal,
h04,estimation,single-image,account,
h05,geometry,single-image,proposal,unsure how many images the first named method uses
h06,estimation,single-image,account,
h07,evaluation,same-subject,proposal,
h08,restoration,same-subject,benchmark,
h09,records,none,proposal,
h10,restoration,single-image,account,The score changes guidance and sampling during restoration
h11,generation,same-subject,account,
h12,restoration,single-image,benchmark,
h13,evaluation,single-image,proposal,
h14,evaluation,single-image,account,
h15,recognition,single-image,account,
h16,geometry,single-image,benchmark,The correction reports that the mean face equalled RingNet on NoW
h17,estimation,single-image,proposal,
h18,estimation,single-image,account,
h19,evaluation,same-subject,proposal,
h20,geometry,single-image,benchmark,
h21,evaluation,single-image,benchmark,
h22,restoration,same-subject,proposal,
h23,restoration,single-image,benchmark,
h24,recognition,same-subject,account,
h25,recognition,same-subject,proposal,
h26,estimation,single-image,benchmark,The correction quotes a four-year dating result
h27,geometry,same-capture,benchmark,
h28,recognition,same-subject,proposal,
h29,restoration,single-image,theory,
h30,restoration,same-subject,proposal,
h31,estimation,single-image,account,
h32,restoration,same-subject,proposal,
h33,restoration,same-capture,proposal,
h34,generation,single-image,account,
h35,records,none,proposal,
h36,evaluation,none,proposal,
h37,generation,single-image,proposal,
h38,generation,single-image,benchmark,
h39,evaluation,same-subject,proposal,
h40,recognition,single-image,proposal,
h41,restoration,single-image,proposal,
h42,recognition,same-subject,proposal,
h43,restoration,single-image,account,
h44,evaluation,single-image,account,
h45,records,none,account,
h46,restoration,single-image,proposal,
h47,evaluation,single-image,benchmark,The item reports comparative agreement with human judgments
h48,detection,single-image,proposal,
h49,evaluation,single-image,proposal,
h50,records,none,proposal,
