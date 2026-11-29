# Voice stage-3, round 4: probe items for `mixed-data` (M9)

**In one line**: the same three raters sort 9 probe items quoted from voice-research's
design docs, because `origin`'s value `mixed-data` had only 3 test items over rounds 1-3
(M3 asks for five). Following M9 ([method v1.1](../../../../../design/method-v1.1.md)), quoting
came first; it gave 3 `mixed-data` items, enough with rounds 1-3, so none were written.

- `items.csv`: `gp01`-`gp09` from `voice-design/spoken.md`, `written.md`, `experiments.md` and
  `inputs/personal_expressive_voice_spec.md` at voice-research `5af9937` (unchanged at
  `6cf28a5`), outside the stage-3 population. Quoted as written (table cells joined with
  "Arms:" and "Decides by:", links cut to their text). Three are about mixing data
  (D8, S5, spec §8.4); six are near misses (preference on his choices, the bake-off,
  filtering synthetic clips). Shuffled with seed 20261129.
- `prompt-{claude,openai,gemini}.md`: `python3 domains/voice/make_stage_prompts.py stage-3 round-4`.
- `answers/<rater>.csv` and `answers/<rater>-raw.md`.

Picked by hand, so the result is **indicative** (M9 step 4); the stage's pass rests on round 3.
