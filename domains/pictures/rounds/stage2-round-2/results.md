# Pictures stage 2, round 2: splitting `household-office` and `play-celebration`: results

**In one line**: on Jonathan's request ("household is different from office, and toys are very different from medals"), the two weakest round-1 groups became seven, giving sixteen `subject-group` values; two families (Claude, OpenAI) agree with Cohen's kappa 0.90 on 96 fresh names, and all seven new labels read clearly to two fresh readers once `home` and `office` were relabelled.

## What changed

- `household-office` (119 pictures) became `home` (40), `office` (61) and `money` (9, a third group because coins and banknotes fit neither). `play-celebration` (88) became `sport` (29), `toy-game` (27), `award` (10) and `party-festival` (26). The other nine values keep their definitions; `clothing` (54) and `tool-device` (127) took a few items from the split groups.
- The 207 concepts in the two old groups were relabelled by Claude CLI `2.1.353 (Claude Code)` (`claude-sonnet-5-5`) and OpenAI Codex CLI `codex-cli 0.179.0` (`gpt-6.3-astra`) from short definitions (`groups.py`, `draft-prompt.md`): they agreed on 188; the drafting agent decided the other 19 (`apply.py`, `ADJ`).
- Sixteen values break spec T6 (about a dozen). The nine kinds of made object now have a parent, `made-thing`, which is not rated: the facet's top level has eight values and raters and `concepts.csv` use the sixteen leaves (spec S5, a missing level).

## Agreement (supplementary: two families)

96 names (six per value, at random from the final labels, none a glossary example), classified from the frozen definitions in `definitions-snapshot.json`:

| Facet | Sample | Unanimous | Cohen's kappa (Claude-OpenAI) | Unsorted | Matching intended (Claude / OpenAI) |
|---|---|---|---|---|---|
| `subject-group` | 96 fresh items, 6 per value | 87/96 (91%) | **0.90** | 3 (OpenAI: `bone`, `brick`, `coffin`) | 89 / 88 |

Raters: Claude CLI `2.1.353 (Claude Code)` and OpenAI Codex CLI `codex-cli 0.179.0`, each through `tools/run_rater.py` with its run record in `runs/`; the CLI's own built-in system prompt cannot be removed (M6). **This is not a T8 pass**: T8 needs three families, and the third (Gemini) was not available. Its free-tier quota was spent, the OpenCode route to Gemini 4 timed out twice and the Cloudflare route has no credit. The paid Gemini key was not used (the owner has not said to). Rerun when the free quota returns: `python3 tools/run_rater.py api gemini prompt-gemini.md ...` in this folder, then change the check to `facet-agreement`.
The disagreements are on edge items: `alarm clock` (time or home), `sled` (sport or toy-game), `closed umbrella` (home or clothing), `brick` and `coffin`.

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

- No T8 pass (two families), no T10 or T11. Everything stays `candidate`.
- Round 1's two retired values (`household-office`, `play-celebration`) were tested there; its results stand as a record and are not edited.
- `made-thing` is a parent no picture is sorted into; it has not been agreement-tested.
- A `tool-device` against `office` or `home` boundary still produces most disagreements (an artist palette, a brick).

`../../concepts.csv` holds the sixteen-value labels for all 902 concepts.
