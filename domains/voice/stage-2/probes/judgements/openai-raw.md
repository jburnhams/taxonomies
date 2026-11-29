# Judge openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T04:50:17Z to 2026-11-29T04:50:44Z (UTC), 27 s. Tokens: 19560 in, 997 out (516 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `judge-prompt.md` (kit commit `f63cdf3`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (9 rows, listed values only); no re-run.

## Reply

id,faithful,plain,ambiguous,rewrite,note
d01,yes,yes,2,,Recording how long Jonathan took lets a reader distinguish a quick tie from a slow one. The draft leaves open what he was judging.
d02,no,yes,1,"For each pair of drafts the record includes Jonathan’s choice (A, B, tie or neither), the text he sent and the reason for the edit (facts, audience, tone, style, length or taste).",The passage says Jonathan makes the choice. It leaves open who tags the reason.
d03,no,yes,1,"Jonathan listens to how the system says words on a fixed British list, including BATH and LOT words, and judges the pronunciations himself.",The passage gives Jonathan the judging role but says nothing about marking each clip that differs.
d04,yes,yes,1,,Repeating some of the pairs a month later shows how often Jonathan makes the same choice.
d05,no,yes,1,"Jonathan hears each pair in both orders without knowing which clip is which, and picks the one that sounds more like him or calls a tie. ",The test includes pairs of system outputs. The passage neither calls his real take held out nor pairs it with every system clip.
d06,no,no,2,"To choose a teacher, the team considers Jonathan’s blind comparisons with his real take for each style, the accent test, calibrated similarity and WER alongside speaking rate.",The passage gives no most-wins rule and includes similarity and WER among the things considered.
d07,yes,yes,1,,The listeners who know his voice do the scoring. His real take is the hidden reference.
d08,no,yes,1,"Once its agreement with Jonathan’s choices has been checked on a fixed set of 50 sentences, an audio LLM can compare systems or checkpoints.",The passage gives no between-session schedule or both-orders rule and sets no exact-match requirement.
d09,yes,no,3,"The upper mark for the authorship score comes from comparing Jonathan’s held-out messages with his other messages in the same medium and to the same kind of recipient, and the lower mark comes from his correspondents’ messages in those same threads.",The two marks match the passage. The compressed wording makes the reader unpack which messages are compared.
