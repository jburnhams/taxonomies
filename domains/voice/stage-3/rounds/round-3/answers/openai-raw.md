# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-28T16:34:50Z to 2026-11-28T16:35:28Z (UTC), 38 s. Tokens: 24513 in, 1243 out (643 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `25e7aca`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

id,in_area,method,origin,note
gf01,yes,input,others-data,The vector comes from style-class texts and is applied at generation time
gf02,yes,input,real-data,The WAV reference supplies his voice
gf03,yes,weights,real-data,
gf04,yes,weights,real-data,
gf05,no,preference,others-data,unsure closest method is listener scoring used only for evaluation
gf06,yes,input,synthetic-data,Instruction-guided editing is named first and the model learns the edits from synthetic speech pairs
gf07,yes,weights,others-data,
gf08,yes,input,others-data,unsure the style string steers an API voice whose source is cut off
gf09,yes,input,real-data,
gf10,yes,data,synthetic-data,
gf11,yes,weights,real-data,
gf12,yes,input,real-data,
gf13,yes,architecture,real-data,
gf14,yes,data,others-data,Acquisition selects among speakers in a multispeaker corpus
gf15,yes,preference,others-data,The reward head learns from pairwise clicks about generic traits
gf16,yes,input,real-data,
gf17,yes,input,real-data,Few-shot generation is the first use of the harness
gf18,yes,architecture,real-data,
gf19,yes,input,real-data,Inline instructions steer a cloned voice
gf20,yes,input,real-data,
gf21,no,input,real-data,The conclusion calls for checking whether the output follows remembered preferences
gf22,no,data,others-data,The pipeline prepares recordings from other speakers
gf23,yes,input,real-data,The writer reuses an editable recipient profile
gf24,yes,weights,real-data,
gf25,yes,weights,real-data,unsure whether the LoRA trains across authors or on the target author's examples
gf26,yes,input,real-data,
gf27,yes,input,real-data,
gf28,yes,weights,real-data,
gf29,yes,input,real-data,
gf30,yes,weights,real-data,
gf31,yes,data,others-data,The item describes the actors' original expressive recordings
gf32,yes,architecture,real-data,
gf33,no,architecture,synthetic-data,unsure closest method is the watermark encoder and detector design
gf34,no,preference,others-data,unsure closest method is listener scoring used only for evaluation
gf35,yes,input,real-data,
gf36,yes,weights,real-data,
gf37,yes,weights,real-data,The optimiser trains an adapter on the prompt clip
gf38,yes,input,real-data,
gf39,yes,architecture,real-data,
gf40,yes,architecture,real-data,The first comparison changes the speaker encoder
