# Judge openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T04:58:02Z to 2026-11-29T04:58:30Z (UTC), 28 s. Tokens: 19488 in, 857 out (450 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `judge-prompt-2.md` (kit commit `ea90125`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (8 rows, listed values only); no re-run.

## Reply

id,faithful,plain,ambiguous,rewrite,note
r01,yes,yes,1,The log records the display order and how long Jonathan took to make each judgement.,This makes clear that the display order belongs to what he saw.
r02,no,no,2,"For each generated draft, the log records Jonathan's choice (A, B, tie or neither), the edited text he sent and whether his reason had to do with facts, audience, tone, style, length or taste.",The passage says the log records this for every draft. “For each pair” changes the unit and “reason class” reads like a field label.
r03,no,yes,1,"For the accent test, Jonathan judges pronunciations on a fixed British word list covering BATH/TRAP, LOT, non-rhotic r, T-glottalling and his own pronunciations from the PLS lexicon.",The passage names the list and the judge but does not say who produced the clips.
r04,no,yes,1,"A month later, Jonathan judges some of the same material again to see how consistent his choices are.",The passage says he repeats a subset but does not identify the items as pairs.
r05,yes,yes,1,,This describes the comparison with his real take. The passage also allows comparisons between system outputs.
r07,yes,yes,1,,The listeners do the scoring and his real take serves as the hidden reference.
r08,yes,yes,1,,The 50 sentences are used to check the audio judge against Jonathan's choices before it compares systems or checkpoints.
r09,yes,no,3,"To get the upper end of the authorship scale, compare Jonathan's held-out messages with his other messages in the same medium and recipient class, then use his correspondents' messages from the same threads for the lower end.",“The ceiling … compares” makes the reader work out that the comparison sets the ceiling.
