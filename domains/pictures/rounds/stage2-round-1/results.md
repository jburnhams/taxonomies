# Pictures stage 2, round 1: subject-group (eleven values) and the multi-sense names: results

**In one line**: flashtap's five picture groups were split into eleven `subject-group` values, all 902 concepts were labelled by two model families (96% agreement before any decision), and a fresh sample of 66 names was labelled by three families with Fleiss' kappa 0.94; nine of the eleven labels read clearly to two fresh readers, two need a better name.

> **Update 2026-12-20, same day**: `household-office` and `play-celebration` were split in [`stage2-round-2`](../stage2-round-2/results.md) (Jonathan's request); the sixteen-value result is there. This report is left as the record of round 1.

## What was done

1. **Draft** (2026-12-20): the 902 concept names (read from the live Etch database after `etch import flashtap`; `../../concepts-snapshot.csv`) went in batches of 150 to two model families, Claude (`claude-sonnet-5-5` through the Claude CLI) and Gemini (`gemini-3.8-flash` through the API), each asked for a subject group, another common sense of the name and any other listed name that is the same thing. The two agreed on 864 of 902 groups; the drafting agent decided the other 38 (`build.py`, `ADJ`).
2. **Agreement round (T7/T8)**: 66 names (six per value, at random from the final labels, none an example or near miss in the glossary) classified by three families from the frozen definitions (`definitions-snapshot.json`, Definition, Scope and Near miss):

| Facet | Sample | Unanimous | Fleiss' kappa | Claude-OpenAI | Claude-Gemini | OpenAI-Gemini | Unsorted | Matching intended (Claude / OpenAI / Gemini) |
|---|---|---|---|---|---|---|---|---|
| `subject-group` | 66 fresh items, 6 per value | 61/66 (92%) | **0.94** | 0.93 | 0.97 | 0.92 | 0 | 63 / 62 / 61 |

   Raters: Claude CLI `2.1.353 (Claude Code)` (`claude-sonnet-5-5`), OpenAI Codex CLI `codex-cli 0.179.0` (`gpt-6.3-astra`), Gemini API (`gemini-3.8-flash`), each through `tools/run_rater.py` with its run record in `runs/`. The CLI's own built-in system prompt cannot be removed (M6). The Codex CLI cannot turn tools off and still loads the user's `~/.codex/AGENTS.md` (recorded as a deviation in its run record).
   The five items the raters did not agree on are `folding hand fan` and `musical score` (household-office against another value), `fuel pump` (place or tool-device), `brick` and `skateboard` (play-celebration or vehicle). All three raters also put `shopping cart` in `household-office` against the intended `vehicle`: a shared miss, not a disagreement. A first run on a different 66-name sample, with definitions typed in the prompt before they were written into the glossary, gave kappa 0.98; it was discarded because the raters had not seen the glossary's own wording, and the sample was redrawn.
3. **Name test (T9)**: each of the eleven new labels was read, with no definition and one label per fresh session, by Claude and OpenAI (Gemini's free API timed out on most labels, so its readings were dropped). Scored against the key ideas in `name-test/PREREGISTRATION.md`, written before any guess:

| Label | Score |
|---|---|
| animal, plant, sky weather, food, place, vehicle, clothing, tool device, time | clear from both readers (9/9) |
| household office | partial from both: read as a home-office workspace |
| play celebration | partial from both: read as people playing or celebrating |

   **T9 clear: 18/22.** Both partial labels are marked `rename-recommended` in `round.json` (try `home and office item` and `game and party item`); the ids stay (spec G4) and a rename is Jonathan's choice after a retest.
4. **Multi-sense names**: both families flagged 39 of the 902 names as having another common sense; 30 are written up as concept entries in `glossary.md` (six from stage 1, 24 new) with the Etch heading in each entry's Warrant and in `concepts.csv` (for example `bat (animal)`, `kite (toy)`). A further 61 were flagged by one family only and are not entries yet (they are mostly weak senses such as `turkey` the country); they are listed in `drafts.json` for a later pass.
5. **Near-duplicate pairs**: the two families named 37 pairs, 8 of them both times, of names that are the same thing with a different picture or spelling (`aeroplane` and `airplane`, `grape` and `grapes`, `seedling` and `sprout`). They are recorded in `concepts.csv` (`same_as_ids`) and **not merged**: whether a concept has one picture or two is Etch's decision, not the taxonomy's.

## Caveats found in review

- **Gold labels are not independent.** The `intended` value of each sampled item is the label from the two drafting families (Claude, Gemini), so for items they did not disagree on, their "matching intended" counts a model agreeing with its own earlier answer, and the Claude-Gemini kappa is flattered. OpenAI is the only rater independent of the drafts. The agreement figure is still evidence about the definitions, but it is not a score of correctness.
- **The drafters worked from looser descriptions than the frozen definitions** (`draft-prompt-*.md` against `definitions-snapshot.json`): the draft text put road furniture such as traffic lights under `vehicle`, listed seaweed and bamboo under `plant` and cutlery under `food`. After review, `fuel pump`, `horizontal traffic light` and `vertical traffic light` were moved from `vehicle` to `place` to match the published definition; no other label was changed.
- **Draft raw transcripts are not committed.** They held session metadata; `drafts.json` is the committed record of what the drafters answered, and the draft run records' `raw_file` and `answer_file` entries point at files that are not in the repository.
- **The scripts in this folder are a record, not a pipeline.** Later rounds changed the glossary and `concepts.csv`, so they cannot be rerun to reproduce round 1 (see `README.md` here).

## What this does not claim

- Every entry stays `candidate`: T10 (competency questions answered) and T11 are not done, and the two weak labels need a retest.
- No facet other than `subject-group` was looked for. Audience and look are still design words, not facets of a concept.
- The 902 concepts are in `concepts.csv`, not as 902 glossary entries: only names with a decision to record have an entry.
- The labelling is by language models reading names, not images. A picture that shows something other than its name (a `joker` drawn as a jester) is labelled by its name.

## Files

`concepts-snapshot.csv` (what Etch held), `concepts.csv` (the result), `rounds/stage2-round-1/` (`drafts.json`, `build.py`, `senses.py`, `apply_glossary.py`, `make_prompts.py`, prompts, answers, runs, `round.json`, `kappa.txt`).
