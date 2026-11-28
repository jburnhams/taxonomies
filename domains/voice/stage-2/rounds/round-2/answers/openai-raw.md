# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:13:00Z (UTC), 47 s. Tokens: 23739 in, 1529 out (923 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (30 rows, listed values only); no re-run.

## Reply

id,in_area,component,judge,reference,note
eh01,yes,test-material,any-judge,request,The prompts specify the styles represented in the benchmark.
eh02,yes,test-material,listeners,real-reference,The reader compares the draft with his writing in a matched context.
eh03,yes,judge-quality,automatic-metric,alone,
eh04,yes,judge-quality,automatic-metric,real-reference,
eh05,yes,test-material,automatic-metric,real-reference,Reusing the same essay compromises both the verification pairs and the imitation test.
eh06,yes,test-material,any-judge,real-reference,unsure because authorship verification is named without its test details
eh07,yes,test-material,any-judge,real-reference,
eh08,no,use,automatic-metric,real-reference,The main finding is the gain from retrieving the sender's past emails.
eh09,yes,judge-quality,automatic-metric,real-reference,The first metrics score preservation of the source text's meaning.
eh10,yes,judge-quality,automatic-metric,alone,
eh11,no,use,llm-judge,other-output,The critic chooses which draft goes into the next refinement round.
eh12,yes,use,automatic-metric,request,WER is the first diagnostic and checks the requested words.
eh13,yes,judge-quality,automatic-metric,alone,
eh14,yes,judge-quality,llm-judge,other-output,
eh15,no,use,listeners,alone,Listener MOS compares the naturalness achieved with different amounts of adaptation speech.
eh16,yes,procedure,llm-judge,other-output,
eh17,yes,procedure,listeners,other-output,
eh18,yes,judge-quality,llm-judge,other-output,
eh19,yes,judge-quality,llm-judge,other-output,
eh20,no,use,automatic-metric,request,Whisper WER is the first training reward named.
eh21,yes,judge-quality,llm-judge,other-output,
eh22,yes,procedure,automatic-metric,real-reference,
eh23,no,use,automatic-metric,real-reference,Accent similarity measures the gain from fine-tuning.
eh24,yes,procedure,listeners,alone,ACR is the first rating procedure named.
eh25,no,test-material,listeners,request,The finding concerns who can record expressive stimuli. Listeners identify the intended emotion.
eh26,no,use,automatic-metric,real-reference,Verifier pass rates measure how well imitation works with different prompt examples.
eh27,yes,procedure,listeners,request,
eh28,no,use,listeners,real-reference,unsure because the augmentation result gives a style similarity score without specifying the judge or reference
eh29,yes,procedure,listeners,alone,
eh30,no,use,automatic-metric,real-reference,The authorship embedding scores each rewrite against the target author's style.
