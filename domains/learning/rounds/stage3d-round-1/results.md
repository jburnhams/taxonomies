# Learning taxonomy stage 3d, round 1 (`progression-band`, `pacing-gate`; `progression-level` revised): results

**In one line**: the two new terms and the revised `progression-level` were checked in two ways. A 5-way classification check with definitions in view found the boundaries workable: **three model families** each matched the intended term on all 25 items. A name test with no definitions in view found a **real naming problem**: no reader placed a `progression band` inside a `progression level`, and when the two labels were shown together **both** readers (Claude and OpenAI) put them the wrong way round. `pacing gate` and `progression level` read clearly. The evidence in this file is validated mechanically (`python3 tools/check_round.py domains/learning/rounds/stage3d-round-1` reads the manifest `round.json`): run records, prompt and answer hashes, subagent transcripts, counts. The name-test scores themselves are the drafting agent's judgements, which the tool records but cannot check; the guesses are stored so they can be re-scored.

**T9 clear: 4/6**

## Decision for Jonathan

`progression band` stays approved and in use (option A, 2026-12-03), with its disposition recorded in `round.json` as `rename-recommended`. With two families now agreeing it is inverted, the case for acting is stronger. Two ways to close it, both needing a retest by two families:

- **Relabel to `progression sub-level`** (it is already an alias, and CEFR sub-levels are the precedent): the nesting is then in the name. Ripple: the label in the glossary and docs; the field names `band` and `bandId` in `learning-research` and `bands` in `strata-python` can stay as code words or follow (G6).
- **Keep the label and add a near miss** that says a band is the *smaller* piece ("a range of several levels, such as levels 3 to 5, is the reverse nesting") and retest.

## Run settings (M6)

Every run below has a record in `runs/` (CLI and version, model, effort, date, isolation, prompt hash, and for subagents a saved transcript of their tool calls). Each CLI's own system prompt could not be removed. The Claude CLI loads the user's settings and memory by default (a probe on 2026-12-03 showed it answering from them), so every Claude run passed `--setting-sources ''`. The Codex CLI also loads the user's `~/.codex/AGENTS.md` by default, and a probe showed it still does after `--ignore-user-config --ignore-rules -c project_doc_max_bytes=0`; no supported switch removes it, so that is a recorded deviation, not a fix. Web search was disabled for Codex.

| Reader | Tool and version | Model | Effort | Date (UTC) | Isolation |
|---|---|---|---|---|---|
| Claude: 25-item check, 3 labels, contrastive | `2.1.334 (Claude Code)` through `tools/run_rater.py` | `claude-sonnet-5-5` | unset (CLI default; the CLI does not report it) | 2026-12-03 01:37 | new empty directory, tools off, no session saved, user settings and memory not loaded, no MCP servers, slash commands off |
| OpenAI: 25-item check, 3 labels, contrastive | `codex-cli 0.172.0` through `tools/run_rater.py` | `gpt-6.2-sol` | none (reported by the CLI) | 2026-12-03 09:45 | new empty directory, read-only sandbox, no session saved, user config and project docs ignored, web search off. **Deviations**: no tools-off switch exists; the user's `~/.codex/AGENTS.md` is still loaded (its content is about repo workflow) |
| Gemini: 25-item check (run 1, on the rewritten items) | antigravity subagent (research type) | Model `flash` was requested; the exact id is not in the transcript | not exposed | 2026-12-03 00:33 | not isolated: read-only file and search tools and the workspace were available; told not to use them. The saved transcript shows 0 tool calls other than its reply |
| Gemini: `progression level` reader (run 0) | as above | as above | not exposed | 2026-12-03 00:29 | as above; prompt text reconstructed from the invoking message (not saved as a file then). **Supplementary**: its guess had been read before the key idea was written, so it is not counted |
| Gemini: paired reader, `progression band` and `pacing gate` together (run 0) | as above | as above | not exposed | 2026-12-03 00:21 | as above, and **supplementary**: it saw two labels in one session, which breaks the one-label-per-session rule, and its guesses had been read before the key idea was written, so its two readings are kept as evidence but not counted |

Not run: **fresh Gemini readers** (the subagent quota is exhausted for about five days; not worked around), so Gemini has no counted reading of any label; each label is covered by Claude and OpenAI.

A first, unrecorded Claude run of the 25 items was made from a non-empty directory with the user's settings loaded (`answers/claude-run0-unrecorded.csv`). The isolated run above gives **identical answers on all 25 items**, so that deviation did not change the result.

## Supplementary boundary check

Three model families, but not a T8 round: the five terms are not one facet and the sample is 25 items, under the 30 a formal test needs. Its job is to show the five progression terms can be told apart once their definitions are in view.

| Sample | Unanimous | Fleiss' κ (3 families) | Matching the intended term | Longest run of words copied from the definitions |
|---|---|---|---|---|
| 25 items (`p01` to `p25`, 5 per term, order shuffled per reader) | 25/25 | 1.00 | Claude 25/25, Gemini 25/25, OpenAI 25/25 | 3 words |

The word-overlap check finds copying; it cannot show that an item does not cue its term in other words. CodeRabbit's review of the merged round found paraphrased wording of that kind in four items, which were rewritten before the final runs; the items are not claimed to be free of cueing.

## Name test (T9), no definitions shown

Each counted reading is one label to one fresh reader, scored by the drafting agent against a `key_idea` written down before the guess was read. The Gemini guesses had been read earlier, so they are shown for reference and not counted (`round.json`, `rubric_blind`).

| Label | Key idea the name should carry | Claude | OpenAI | Gemini |
|---|---|---|---|---|
| progression band | a finer subdivision inside a progression level | partial: "a defined range or level grouping along a learning pathway" | missed: "a range of nearby skill levels grouped into one stage" (the band holds levels) | not counted (paired reader: partial, "a tier, level, or range along a curriculum or skill continuum") |
| progression level | a stage of a learner's overall progression | clear | clear | not counted (clear: "a ranked stage or tier along a learning pathway") |
| pacing gate | a checkpoint that holds a learner back until a condition is met | clear | clear | not counted (paired reader: clear) |

## Contrastive name test

Shown `progression level`, `progression band` and `pacing gate` together with no definitions, and asked how the first two relate:

- Claude: *"a progression band is the coarser grouping that contains several finer-grained progression levels."*
- OpenAI: *"I'd expect progression levels to be finer-grained, with several levels grouped into one progression band."*

Both are the reverse of the glossary, and both are scored `missed`. Two families, so the finding does not depend on one model's habits. (Gemini could not read this one: quota.)

## Outcome

- `progression-band`, `pacing-gate` and the revised `progression-level` stay `approved` as merged in #88; `progression-band` carries the disposition above until Jonathan decides.
- Process changes proposed as M10 in `design/method-v1.1.md` came from this round's review findings; this file is checked by `tools/check_round.py`.
