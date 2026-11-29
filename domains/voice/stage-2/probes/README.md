# Voice stage 2: written probe items for `jonathan` (M9 steps 2-3)

**In one line**: the quoted probes (round 3) put only 2 in-area items on the `judge` value
`jonathan`, so 9 drafts are written here (6 on it, 3 near misses: `listeners`, `llm-judge`,
`automatic-metric`), scored by two judges from other families, revised once, and shortlisted
for a probe round (round 4).

- `drafts.csv`: `id`, `kind` (`target` or `near`; not shown to judges or raters), the draft,
  what it cites in voice-research `5af9937`, and the passage it rests on. Drafted by Claude.
- `judge-prompt.md`: the drafts with their passages, and three questions (faithful, plain,
  ambiguous) plus an optional rewrite. The judges are not shown the facets or values.
- `judgements/openai.csv`, `judgements/gemini.csv` (and `-raw.md`): GPT-6.2-Astra and Gemini
  4 Carbon High, run as M6.
- `shortlist.md`: what was kept, revised or dropped, and why.
