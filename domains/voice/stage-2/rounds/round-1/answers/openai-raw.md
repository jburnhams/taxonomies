# Rater openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-28T15:39:48Z to 2026-11-28T15:40:32Z (UTC), 44 s. Tokens: 24710 in, 1382 out (570 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-openai.md` (kit commit `5ef928e`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (40 rows, listed values only); no re-run.

## Reply

id,in_area,component,judge,reference,note
er01,no,use,automatic-metric,real-reference,Speaker similarity measures the gain from adaptation.
er02,yes,judge-quality,automatic-metric,real-reference,
er03,no,use,listeners,alone,MOS measures the vocoder's performance.
er04,yes,judge-quality,automatic-metric,alone,
er05,yes,use,llm-judge,request,The gate checks whether the draft preserves the intended facts.
er06,yes,judge-quality,automatic-metric,real-reference,
er07,no,test-material,automatic-metric,real-reference,unsure whether topic matching also applies to the test set. The stated effect is on imitation.
er08,yes,procedure,listeners,alone,ACR is the first test named.
er09,no,test-material,automatic-metric,real-reference,The transcript check filters real training sentences.
er10,yes,test-material,any-judge,real-reference,
er11,no,use,automatic-metric,request,WER scores the words spoken by the student.
er12,yes,procedure,listeners,alone,unsure whether clips are rated singly. The protocol specifies listeners but leaves the reference open.
er13,yes,procedure,listeners,real-reference,
er14,yes,judge-quality,automatic-metric,alone,
er15,no,use,automatic-metric,request,WER is the first score reported for the cloning model.
er16,no,use,any-judge,other-output,unsure which judges or references the benchmarks use. The comparison is between fine-tuning methods.
er17,yes,judge-quality,automatic-metric,alone,
er18,no,test-material,automatic-metric,real-reference,unsure which judge measures emotion strength. The real clip is selected as a generation prompt.
er19,yes,judge-quality,listeners,alone,
er20,yes,judge-quality,automatic-metric,real-reference,
er21,no,use,automatic-metric,real-reference,ECAPA similarity checks speaker identity after emotion control.
er22,yes,judge-quality,llm-judge,other-output,
er23,no,use,automatic-metric,request,unsure whether metric disagreement is the main point. CER is the first outcome of reward training.
er24,yes,procedure,automatic-metric,real-reference,Edit distance compares the draft with the version the author sends.
er25,yes,judge-quality,automatic-metric,request,Normalisation determines which word errors WER can reveal.
er26,yes,test-material,automatic-metric,real-reference,
er27,yes,procedure,listeners,real-reference,Humans are named first and the example includes the real author's text.
er28,no,use,automatic-metric,request,WER compares the student and teacher on transcription.
er29,yes,procedure,listeners,alone,unsure whether ratings used a reference. The item gives panel sizes and rating counts.
er30,yes,judge-quality,automatic-metric,alone,
er31,no,use,automatic-metric,request,WER is the first score reported for the model.
er32,yes,judge-quality,automatic-metric,real-reference,
er33,yes,judge-quality,automatic-metric,real-reference,
er34,yes,judge-quality,automatic-metric,real-reference,
er35,no,use,listeners,alone,MOS is the first score reported for the architecture.
er36,no,use,listeners,alone,MOS supports the comparison of adaptation methods.
er37,yes,use,automatic-metric,real-reference,The human floor sets a benchmark for interpreting the prompting gain.
er38,no,use,automatic-metric,real-reference,Speaker similarity is the first reported effect of fine-tuning.
er39,yes,test-material,any-judge,real-reference,
er40,no,use,listeners,alone,MOS supports the quality claim for the vocoder.
