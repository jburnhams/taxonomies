# Judge openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-29T05:09:29Z to 2026-11-29T05:09:52Z (UTC), 23 s. Tokens: 19245 in, 656 out (420 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `judge-prompt-3.md` (kit commit `be43aee`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (5 rows, listed values only); no re-run.

## Reply

id,faithful,plain,ambiguous,rewrite,note
n01,yes,no,1,"Jonathan chooses which of two replies he would rather send without knowing where they came from, can answer “tie” or “neither”, and sometimes sees one of his real replies in the pair.","Jonathan clearly makes the choice, but “one arm” makes a simple comparison sound technical."
n02,yes,yes,1,,The timing and purpose of the repeat are both explicit.
n03,yes,yes,1,,The technical terms name features on the word list and the sentence says who listens and judges.
n04,no,yes,2,"To check the LLM judges, the researchers compare their choices with human labels on pairs of replies, one written by Jonathan and one generated.","The passage specifies how the judges are checked, but “before they are used” adds a timing rule."
n05,yes,no,2,"Alongside the main test, the repo reports word error rate using the en-GB normaliser.","“WER is reported” leaves the reader to unpack the acronym to see what is being measured."
