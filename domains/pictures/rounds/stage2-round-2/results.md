# Pictures stage 2, round 2: splitting `household-office` and `play-celebration`: results

**In one line**: on Jonathan's request ("household is different from office, and toys are very different from medals"), the two weakest round-1 groups became seven, giving sixteen `subject-group` values; three families agree with Fleiss' kappa 0.92 on 96 fresh names, and all seven new labels read clearly to two fresh readers once `home` and `office` were relabelled.

## What changed

- `household-office` (119 pictures) became `home` (40), `office` (61) and `money` (9, a third group because coins and banknotes fit neither). `play-celebration` (88) became `sport` (29), `toy-game` (27), `award` (10) and `party-festival` (26). The other nine values keep their definitions; `clothing` (54) and `tool-device` (127) took a few items from the split groups.
- The 207 concepts in the two old groups were relabelled by Claude CLI `2.1.353 (Claude Code)` (`claude-sonnet-5-5`) and OpenAI Codex CLI `codex-cli 0.179.0` (`gpt-6.3-astra`) from short definitions (`groups.py`, `draft-prompt.md`): they agreed on 188; the drafting agent decided the other 19 (`apply.py`, `ADJ`).
- Sixteen values break spec T6 (about a dozen). The nine kinds of made object now have a parent, `made-thing`, which is not rated: the facet's top level has eight values and raters and `concepts.csv` use the sixteen leaves (spec S5, a missing level).

## Agreement (T7 / T8)

96 names (six per value, at random from the final labels, none a glossary example), classified by three families from the frozen definitions in `definitions-snapshot.json`:

| Facet | Sample | Unanimous | Fleiss' kappa | Claude-OpenAI | Claude-Gemini | OpenAI-Gemini | Unsorted | Matching intended (Claude / OpenAI / Gemini) |
|---|---|---|---|---|---|---|---|---|
| `subject-group` | 96 fresh items, 6 per value | 87/96 (91%) | **0.92** | 0.90 | 0.92 | 0.94 | 3 (all OpenAI: `bone`, `brick`, `coffin`) | 89 / 88 / 90 |

Raters: Claude CLI `2.1.353 (Claude Code)` (`claude-sonnet-5-5`), OpenAI Codex CLI `codex-cli 0.179.0` (`gpt-6.3-astra`) and Gemini through the API (`gemini-3.8-flash`), each through `tools/run_rater.py` with its run record in `runs/`; the CLI's own built-in system prompt cannot be removed (M6). The Codex CLI could not turn tools off and still loaded the user's `~/.codex/AGENTS.md`; both are recorded as deviations in `runs/openai.json` and `runs/draft-openai.json`. The Gemini run is the cleanest (API call: no system prompt, tools, files or memory). The Gemini run used the **paid** key (one call, which Jonathan allowed on 2026-12-20 after the free quota was spent); strata-models' ledger does not see a direct call. **T8 passes** (three families, 96 items, at least 5 per value, kappa 0.92 against the 0.6 floor) and T7 holds (3 Unsorted of 96, the limit being 3).
Three-way splits: `p27`, `p53` and `p57`, which are the items OpenAI called Unsorted or the other two disagreed on. The other disagreements are on edge items: `alarm clock` (time or home), `sled` (sport or toy-game), `closed umbrella` (home or clothing), `brick` and `coffin`.

## Name test (T9)

Seven new labels read by Claude and OpenAI with no definition, one label per fresh session, scored against the key ideas in `name-test/PREREGISTRATION.md`:

| Label | Score |
|---|---|
| money, sport, toy game, award, party festival | clear from both readers (10/10) |
| home | partial from both: read as a house, a dwelling (`disposition: renamed`) |
| office | partial from both: read as a workplace (`disposition: renamed`) |
| household item (new label for id `home`) | clear from both |
| office item (new label for id `office`) | clear from both |

The two retests are in the manifest and the ids stay (spec G4). The definitions were rewritten for the new labels ("A household item is a subject group of concepts that are everyday things of a house") before the agreement round above, so the round saw them. **T9 clear: 14/18 counted readings**, which includes the four partial readings of the superseded labels; the labels in use read clear 14/14.

## Not claimed

- No T10 or T11. Everything stays `candidate`.
- Round 1's two retired values (`household-office`, `play-celebration`) were tested there; its results stand as a record and are not edited.
- `made-thing` is a parent no picture is sorted into; it has not been agreement-tested.
- A `tool-device` against `office` or `home` boundary still produces most disagreements (an artist palette, a brick).

`../../concepts.csv` holds the sixteen-value labels for all 902 concepts.
