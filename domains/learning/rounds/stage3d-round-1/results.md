# Learning taxonomy stage 3d, round 1 (`progression-band`, `pacing-gate`; `progression-level` revised): results

**In one line**: the two new terms and the revised `progression-level` were checked in two ways. A 5-way classification check with definitions in view found the boundaries workable (25 of 25 items matched the intended term for both readers). A name test with no definitions in view found a **real naming problem**: no reader placed a `progression band` inside a `progression level`, and when the two labels were shown together the reader put them the wrong way round. `pacing gate` and `progression level` read clearly. The checks in this file are mechanical (`python3 tools/check_round.py domains/learning/rounds/stage3d-round-1`) and read the manifest `round.json`.

**T9 clear: 4/6**

## Decision for Jonathan

`progression band` stays approved and in use (option A, 2026-12-03), with its disposition recorded in `round.json` as `rename-recommended`. Two ways to close it, both needing a retest by two families:

- **Relabel to `progression sub-level`** (it is already an alias, and CEFR sub-levels are the precedent): the nesting is then in the name. Ripple: the label in the glossary and docs; the field names `band` and `bandId` in `learning-research` and `bands` in `strata-python` can stay as code words or follow (G6).
- **Keep the label and add a near miss** that says a band is the *smaller* piece ("a range of several levels, such as levels 3 to 5, is the reverse nesting") and retest.

## Run settings (M6)

Every run below has a record in `runs/` (CLI and version, model, effort, date, isolation, prompt hash). The CLI's own system prompt cannot be removed; the Claude CLI also loads the user's settings and memory by default (a probe on 2026-12-03 showed it answering from them), so every Claude run here passed `--setting-sources ''`.

| Reader | Tool and version | Model | Effort | Date (UTC) | Isolation |
|---|---|---|---|---|---|
| Claude, 25-item check and 4 name-test readers | `2.1.334 (Claude Code)` through `tools/run_rater.py` | `claude-sonnet-5-5` | unset (CLI default; the CLI does not report it) | 2026-12-03 01:37 | new empty directory, tools off, no session saved, user settings and memory not loaded, no MCP servers, slash commands off |
| Gemini, 25-item check (run 1, on the rewritten items) | antigravity subagent (research type) | Model `flash` was requested; the exact id is not in the transcript | not exposed | 2026-12-03 00:33 | not isolated: the subagent had read-only file and search tools and the workspace; told not to use them. Its transcript shows 0 tool calls other than its reply |
| Gemini, 2 name-test readers (run 0) | antigravity subagent (research type) | as above | not exposed | 2026-12-03 00:21 to 00:29 | as above; prompt text reconstructed from the invoking message (not saved as a file then) |

Not run: **OpenAI** (the Codex CLI is at its usage limit until about 03:26 UTC) and **fresh Gemini readers** (the subagent quota is exhausted for about five days). Neither limit was worked around.

A first, unrecorded Claude run of the 25 items was made from a non-empty directory with the user's settings loaded (`answers/claude-run0-unrecorded.csv`). The isolated run above gives **identical answers on all 25 items**, so that deviation did not change the result.

## Supplementary 2-family boundary check

Not a T8 round: it has two model families, not three, and the terms are not a facet. Its job is to show the five progression terms can be told apart once their definitions are in view.

| Sample | Unanimous | Cohen's κ (Claude, Gemini) | Matching the intended term | Longest run of words copied from the definitions |
|---|---|---|---|---|
| 25 items (`p01` to `p25`, 5 per term, order shuffled per reader) | 25/25 | 1.00 | Claude 25/25, Gemini 25/25 | 3 words |

The word-overlap check finds copying; it cannot show that an item does not cue its term in other words. CodeRabbit's review of the merged round found paraphrased wording of that kind in four items, which were rewritten before the final runs; the items are not claimed to be free of cueing.

## Name test (T9), no definitions shown

Each label went to a fresh reader on its own. `key_idea` was written down before the guesses were read; the drafting agent scored them (the Gemini guesses had been read earlier, so for them the rubric is not blind: `round.json` `t9_meta`).

| Label | Key idea the name should carry | Claude | Gemini |
|---|---|---|---|
| progression band | a finer subdivision inside a progression level | partial: "a defined range or level grouping along a learning pathway" | partial: "a tier, level, or range along a curriculum or skill continuum" |
| progression level | a stage of a learner's overall progression | clear | clear |
| pacing gate | a checkpoint that holds a learner back until a condition is met | clear | clear |

## Contrastive name test

Shown `progression level`, `progression band` and `pacing gate` together with no definitions, and asked how the first two relate, the Claude reader answered: *"a progression band is the coarser grouping that contains several finer-grained progression levels."* That is the reverse of the glossary, and it is scored `missed`. One family only: the second reader is pending (see above).

## Outcome

- `progression-band`, `pacing-gate` and the revised `progression-level` stay `approved` as merged in #88; `progression-band` carries the disposition above until Jonathan decides.
- Process changes proposed as M10 in `design/method-v1.1.md` came from this round's review findings; this file is the first to be checked by `tools/check_round.py`.
