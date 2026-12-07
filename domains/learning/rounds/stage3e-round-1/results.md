# Learning taxonomy stage 3e, round 1 (relabel `progression band` to `progression sub-level`): results

**In one line**: the new label passes every rule fixed in [`preregistration.md`](./preregistration.md) before any
reader saw it. Alone, all three families read `progression sub-level` as a finer step inside a level, and shown with
`progression level` all three put the sub-level inside the level; in stage 3d both counted readers had put
`progression band` above it. With the renamed definitions in view, all three families again matched the intended term on all 25 items. The label changes; the ID
`progression-band` stays (G4) and `progression band` becomes an alias. The evidence is checked by
`python3 tools/check_round.py domains/learning/rounds/stage3e-round-1`; the name-test scores are the drafting agent's
judgements against key ideas written first, and the guesses are stored so they can be re-scored.

**T9 clear: 6/6** single-label readings (`progression sub-level` 3/3, `pacing gate` 3/3), and **3/3** contrastive readings.

## How it was run, and what was rerun

The relabel, the pre-registration, the name tests and a first classification run were made on 2026-12-03 and left
uncommitted. Meanwhile #95 reworded `progression-band`'s scope (its exclusions name `difficulty-step` as "a single item
template's setting" and add `parameter-scale`; no boundary moved). Merging the two changed the scope the raters see, so
the definitions were snapshotted again from the merged glossary and the three classification raters were run again on
2026-12-07. The first run's prompts, answers and run records are kept in [`superseded-run-1203/`](./superseded-run-1203/):
there, too, all three families matched the intended term on 25 of 25 items. The name tests show labels only, no
definitions, so the merge does not touch them and they were not rerun.

## Run settings (M6)

Every run has a record in `runs/`. Each CLI's own system prompt could not be removed; the Gemini calls sent no system
instruction. The Claude CLI ran with `--setting-sources ''`. The Codex CLI still loads the user's `~/.codex/AGENTS.md`
(no supported switch removes it; its content is about repo workflow) and has no tools-off switch: recorded deviations.

| Reader | Tool and version | Model | Effort | Date (UTC) |
|---|---|---|---|---|
| Claude: name tests | `2.1.335 (Claude Code)` through `tools/run_rater.py` | `claude-sonnet-5-5` | unset (CLI default) | 2026-12-03 13:24 |
| OpenAI: name tests | `codex-cli 0.172.0` through `tools/run_rater.py` | `gpt-6.2-sol` | none (reported by the CLI) | 2026-12-03 13:24 |
| Gemini: name tests | Google AI Studio generateContent `v1beta` through `tools/run_rater.py` | `gemini-3.8-flash` | default | 2026-12-03 13:24, paid key (Jonathan's permission, 2026-12-03) |
| All three: `pacing gate` name test | as for the 25-item check | as for the 25-item check | as above | 2026-12-07 18:30 (Gemini on the paid key) |
| Claude: 25-item check | `2.1.337 (Claude Code)` | `claude-sonnet-5-5` | unset (CLI default) | 2026-12-07 07:29 |
| OpenAI: 25-item check | `codex-cli 0.174.0` | `gpt-6.2-sol` | none (reported by the CLI) | 2026-12-07 07:29 |
| Gemini: 25-item check | Google AI Studio generateContent `v1beta` | `gemini-3.8-flash` | default | 2026-12-07 18:30, paid key (Jonathan's permission, 2026-12-07; the free key timed out at 07:29) |

## Name test (T9), no definitions shown

One label to one fresh reader each, scored against the key idea in `preregistration.md`: *a finer subdivision inside a
progression level*.

| Reader | Guess | Score |
|---|---|---|
| Claude | "A smaller step or tier within a larger progression level, used to break a stage of a learning path (e.g., "Level 3") into finer-grained increments, such as 3.1, 3.2, 3.3." | clear |
| OpenAI | "A smaller stage within a learning level that marks a learner's progress toward the next level." | clear |
| Gemini | "A granular step or tier within a broader stage of a learning pathway, used to track incremental progress and skill mastery." | clear |

Stage 3d, for `progression band`: Claude partial, OpenAI missed.

`pacing gate` keeps its label but its definition's wording changed, so it was name-tested again (M8) on 2026-12-07,
against *a checkpoint that holds a learner back until a condition is met*: Claude, OpenAI and Gemini all clear. This
reading was added after the pre-registration, which only used `pacing gate` in the contrastive set.

## Contrastive name test

Shown `progression level`, `progression sub-level` and `pacing gate` together, with no definitions, and asked how the
first two relate:

- Claude: *"a sub-level being a finer-grained unit inside a progression level, so one level contains several sub-levels."*
- OpenAI: *"I'd expect progression sub-levels to be finer-grained steps nested within a progression level."*
- Gemini: *"A progression sub-level is nested inside a progression level, functioning as a finer-grained division."*

All three are the right way round (stage 3d: both counted readers inverted it). All three read `pacing gate` as a
checkpoint that holds a learner back until a condition is met, as in stage 3d.

## Supplementary boundary check

The same 25 items as stage 3d (`p01` to `p25`, 5 per term), the five progression terms' definitions as now merged,
order shuffled per reader (seeds 911 to 913). Not a T8 round: the five terms are not one facet and 25 items is under 30.

| Sample | Unanimous | Fleiss' κ (3 families) | Matching the intended term |
|---|---|---|---|
| 25 items | 25/25 | 1.00 | Claude 25/25, OpenAI 25/25, Gemini 25/25 |

The word-overlap check finds copying; it cannot show that an item does not cue its term in other words.

## Outcome against the pass rule

1. Single-label name test: 3/3 clear. **Pass.**
2. Contrastive: 3/3 place the sub-level inside the level. **Pass.**
3. Classification retest: 25/25 for every reader, unanimous 25/25, κ 1.00. **Pass.**
4. Word overlap and `tools/check_round.py`: pass.

So `progression-band` is relabelled `progression sub-level` (approved, as before). `pacing-gate`'s definition now says
"sub-level" for "band" and gains the alias `sub-level gate`. Code words (`band`, `bandId` in learning-research, `bands`
in strata-python) can stay as code identifiers or follow later (G6); nothing here renames them.
