# Rater gemini: raw reply

- **CLI**: Antigravity `agy` 1.5.19, `agy -p "<prompt>" --output-format json --print-timeout 1800s --disable-slash-commands --sandbox --model gemini-4-carbon-high`.
- **Model**: `gemini-4-carbon-high` (Gemini 4 Carbon, High). No MCP servers configured; 1 turn.
- **Run**: 2026-11-28T16:12:13Z to 2026-11-28T16:25:32Z (UTC), 799 s. Tokens: 15820 in, 61054 out (60525 thinking), on the Google AI plan.
- **Not removable**: Antigravity's own system prompt.
- Prompt: the whole of `prompt-gemini.md` (kit commit `7afbf27`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys and proxy variables removed from the environment (billed to the plan), no proxy.
- CSV well formed on the first run (30 rows, listed values only); no re-run.

## Reply

id,in_area,component,judge,reference,note
eh01,no,test-material,any-judge,alone,
eh02,yes,test-material,any-judge,real-reference,
eh03,yes,judge-quality,automatic-metric,alone,
eh04,yes,judge-quality,automatic-metric,real-reference,
eh05,yes,test-material,automatic-metric,real-reference,
eh06,yes,test-material,automatic-metric,real-reference,unsure component: task titles only
eh07,yes,test-material,any-judge,real-reference,
eh08,yes,test-material,automatic-metric,real-reference,
eh09,yes,judge-quality,automatic-metric,request,
eh10,yes,judge-quality,automatic-metric,alone,
eh11,no,use,llm-judge,real-reference,
eh12,yes,use,automatic-metric,request,
eh13,yes,judge-quality,automatic-metric,alone,
eh14,yes,judge-quality,llm-judge,other-output,
eh15,no,use,listeners,alone,
eh16,yes,procedure,llm-judge,other-output,
eh17,yes,procedure,listeners,other-output,
eh18,yes,judge-quality,llm-judge,other-output,
eh19,yes,judge-quality,llm-judge,other-output,
eh20,no,use,automatic-metric,request,
eh21,yes,judge-quality,llm-judge,other-output,
eh22,yes,procedure,automatic-metric,real-reference,
eh23,no,use,automatic-metric,real-reference,
eh24,yes,procedure,listeners,alone,
eh25,no,test-material,listeners,request,
eh26,no,use,automatic-metric,real-reference,
eh27,yes,procedure,listeners,request,
eh28,no,use,listeners,real-reference,
eh29,yes,procedure,listeners,alone,
eh30,no,use,automatic-metric,real-reference,
