# Stage 3e, round 1: relabel `progression band` to `progression sub-level`: pre-registration

Written 2026-12-03 13:2x UTC, **before any reader has seen the label `progression sub-level`**, so the rubric and the pass rule cannot be fitted to the guesses.

**Why a rename at all**: stage 3d found that readers of `progression band` do not place a band inside a level, and both contrastive readers (Claude, OpenAI) put it the wrong way round (`stage3d-round-1/results.md`). Jonathan prefers `progression sub-level` as clearer (2026-12-03). By spec N6 and G4 a rename needs a reason stronger than taste: here the reason is reader evidence, so the new label has to earn it with a retest. The ID `progression-band` stays (G4: a rename changes the label, the ID stays); the old label becomes an alias.

## What each reading is scored against

| Label | Key idea the name should carry |
|---|---|
| progression sub-level | a finer subdivision inside a progression level (a slice of a stage, smaller than a level) |
| progression level (contrastive only) | a stage of a learner's overall progression, the larger of the two |
| pacing gate (contrastive only) | a checkpoint that holds a learner back until a condition is met |

Score: `clear` if the guess says the sub-level is part of, inside, or finer than a level; `partial` if it says only that it is a stage, range or tier without any nesting; `missed` if it puts the sub-level above, or equal to, a level or says something unrelated.

## Pass rule (fixed now)

The relabel goes ahead only if **all** of these hold:

1. **Single-label name test**: every counted reader of `progression sub-level` (Claude, OpenAI, Gemini; one label per fresh session) scores `clear`. A `partial` from any family fails it: the old label already got `partial` and `missed`, so `partial` is not an improvement.
2. **Contrastive test** (`progression level`, `progression sub-level`, `pacing gate` together, no definitions): every counted reader places the sub-level inside or below the level. One inversion fails it.
3. **Classification retest** on the 25 items with the renamed definitions, three families: every reader matches the intended term on at least 24 of 25 items, and the readers agree on at least 24 of 25 (κ at least 0.9).
4. The word-overlap check passes and `tools/check_round.py` passes on the round.

If any fails, the label is **not** changed and the result is reported, with the next candidate name for Jonathan to pick.

## Readers

Claude CLI (isolated), OpenAI Codex CLI (isolated as far as it allows), and Gemini through the Generative Language API on the free-tier key (no system prompt, no tools, no memory: cleaner than either CLI). All through `tools/run_rater.py`, so each has a run record. Gemini subagents are not used.
