# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T04:12:31Z to 2026-11-29T04:12:58Z (UTC), 27 s. Tokens: 22095 in, 931 out (728 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `5214abd`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (12 rows, listed values only); no re-run.

## Reply

id,in_area,component,judge,reference,note
ep01,yes,use,any-judge,other-output,
ep02,no,procedure,jonathan,request,Coaching is assessed on his own takes before training
ep03,yes,use,jonathan,real-reference,
ep04,yes,use,any-judge,real-reference,
ep05,yes,use,jonathan,other-output,unsure whether real replies are paired references or mixed-in controls
ep06,yes,test-material,any-judge,real-reference,
ep07,yes,judge-quality,llm-judge,other-output,
ep08,yes,use,any-judge,other-output,
ep09,yes,use,llm-judge,other-output,
ep10,yes,judge-quality,automatic-metric,request,WER is the first check named
ep11,yes,use,jonathan,other-output,
ep12,yes,use,jonathan,real-reference,