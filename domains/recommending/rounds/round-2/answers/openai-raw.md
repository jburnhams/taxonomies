# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-30T11:23:01Z to 2026-11-30T11:24:37Z (UTC), 96 s. Tokens: 25925 in, 2707 out (2135 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `1868d58`, seed 72), copied alone, read-only, into a fresh empty directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply (verbatim)

```
id,area,use,evidence,note
h01,prediction,any,proposal,
h02,exploration,any,proposal,
h03,prediction,any,offline-data,
h04,planning,elearning,live-test,unsure whether the policy comparison was live
h05,selection,any,offline-data,
h06,values,elearning,proposal,
h07,prediction,media,offline-data,
h08,evaluation,any,proposal,
h09,exploration,any,account,
h10,evaluation,any,offline-data,
h11,prediction,media,proposal,
h12,signals,media,proposal,
h13,governance,elearning,proposal,
h14,records,any,proposal,
h15,prediction,any,proposal,
h16,prediction,any,offline-data,unsure how the real-data comparison was run
h17,planning,elearning,proposal,
h18,values,any,account,
h19,signals,any,offline-data,
h20,values,any,proposal,
h21,representation,any,offline-data,
h22,governance,elearning,proposal,
h23,evaluation,any,offline-data,
h24,prediction,any,live-test,
h25,representation,media,proposal,
h26,representation,media,proposal,unsure which catalogue the correction affects
h27,prediction,any,account,unsure how the deployed ranker was tested
h28,signals,media,proposal,
h29,representation,media,proposal,
h30,evaluation,elearning,proposal,
h31,selection,any,proposal,
h32,signals,any,proposal,
h33,prediction,any,offline-data,
h34,prediction,elearning,proposal,
h35,selection,elearning,proposal,
h36,exploration,any,live-test,
h37,selection,any,proposal,
h38,prediction,any,offline-data,
h39,prediction,any,live-test,
h40,signals,media,account,
h41,evaluation,any,account,
h42,evaluation,elearning,proposal,
h43,evaluation,any,offline-data,
h44,prediction,any,account,
h45,governance,elearning,small-study,
h46,representation,media,account,
h47,representation,media,proposal,
h48,exploration,any,simulation,unsure how the decay rate was tested
h49,planning,any,offline-data,unsure how the policy trained on logs was evaluated
h50,evaluation,any,proposal,
```
