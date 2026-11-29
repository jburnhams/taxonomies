# Voice stage-2, round 3: probe items for the `jonathan` value (M9)

**In one line**: the same three raters sort 12 probe items, quoted from voice-research's
design docs, so that the `judge` value `jonathan` (and the thin `component` value `use`) is
tested at least once (spec T8: every value used).

Jonathan chose this on 2026-11-29 (decision card: "Write probe items first"), after round 2
found that no test item used `jonathan`: its three items were in the build set and the
evaluation population (122 items) was fully drawn.

- `items.csv`: 12 items, `ep01`-`ep12`, from `voice-design/spoken.md`, `written.md` and
  `experiments.md` at voice-research `5af9937` (unchanged at `6cf28a5`). Each is a design
  decision or experiment row quoted as written; table cells are joined with "Arms:" and
  "Decides by:", and links are reduced to their text. Chosen by hand for naming who judges or
  what a result decides, so the set is **not a random draw**, and shuffled with seed 20261129.
  The design docs were outside the stage-2 population, so no item was seen while building.
- `prompt-{claude,openai,gemini}.md`: `python3 domains/voice/make_stage_prompts.py stage-2 round-3`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`.

Because the items were picked, the result is **indicative** for the values it covers, not a
pass on its own; the stage's pass rests on rounds 1 and 2.
