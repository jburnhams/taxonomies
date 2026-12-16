# Review of the 181 unreviewed learning candidates (2026-12-14)

**In one line**: every `candidate` term was name-tested (T9) by fresh readers from Claude, Gemini and OpenCode; 23 labels that read badly alone were relabelled (the old label kept as an alias), the sorting probes found no term whose definition fails, and five new terms from issues #179-#183 were added and tested.

**In plain words**: we asked three model families what each label means with no definition shown. With the
taxonomy's own framing (learning apps) a third of the labels were misread because the bare word has another meaning there
("face" a flashcard side, "vertex" a graph node). When told it is a primary-school word, nearly all were read right, so the concepts are fine and
the words collide. We tested clearer labels and kept the ones that read clearly. Then we wrote probe items and had the raters sort them with the
definitions in view: they agreed almost everywhere, and the few splits are listed for review.

## What was reviewed

The 181 `candidate` entries of [`glossary.md`](../../glossary.md) before this branch (179 "Subject terms of art" and 2 structure terms), plus 5 new candidates from issues #179-#183. Jonathan's naming principle was applied: prefer the clear, widely known term that needs no context, and make ambiguous labels aliases.

## Raters (and what could not be used)

- **Claude**: `claude-sonnet-5-5` (readers and sorter) and `claude-opus-5-5` (writes key ideas, scores guesses) through `claude -p`, in a new empty directory.
- **Gemini**: Gemini 4 Neon and Carbon (High) through `agy` for name tests and the easy round, and through the Gemini API (`gemini-4-neon`, `gemini-4-carbon`) for the hard round, after Jonathan asked for the API. The paid key was first over its monthly cap (429), then worked, then returned 429 again part-way: the hard round has Gemini API readings for 5 of 12 clusters only (listed in `classify-summary-hard.json`).
- **OpenCode**: `iceman-contributor-free-opencode-api` through strata-models' chat endpoint, from Jonathan's "also use opencode".
- **A free group** (strata-models `free`, mostly OpenCode-served Muse Ember and NVIDIA Nemotron) read the first name test and the alternative labels; the model for each reading is in the `.jsonl`.
- **OpenAI: none.** The Codex plan hit its usage limit (until 19 Dec) and Jonathan said to use Gemini, Claude and OpenCode. So **no OpenAI family is in the set**, and the three families are Claude, Gemini and OpenCode (M4 wants three; the fourth, OpenAI, is missing and the report does not claim it).
- Deviations: `agy` has no tools-off switch and its settings and memory cannot be turned off (recorded in each `*.run.json`); API and strata-models calls send only the prompt. No `round.json`, so `tools/check_round.py` skips this round (it is legacy-style); the per-reader run records, prompts and answers are kept for anyone to re-score.

## Name test (T9)

Key ideas for all 181 terms were written (by Claude Opus from each definition and near miss) and committed **before any guess was read** (`keyideas/`). One label per fresh session, no definitions. Each guess scored clear, partial or missed against the key idea by Claude Opus with the reader hidden and the order shuffled (a judgement; guesses are stored, so Jonathan can re-score).

| Framing | Readings (Claude, Gemini Neon, OpenCode) | clear | partial | missed | Labels missed by 2+ readers | Labels clear for all three |
|---|---|---|---|---|---|---|
| A: "taxonomy about learning and education: curricula, skills, adaptive learning apps" (as stage 3d) | 495 (OpenCode 165 of 181) | 303 | 92 | 100 | 32 | 77 |
| B: "a term used in teaching children aged 4 to 11" | 543 | 498 | 40 | 5 | 2 | 154 |

Framing B is clear for 92%: the **concepts are nameable**. Framing A's misses are collisions with other senses (a learner archetype for "omnivore", a graph node for "vertex"), and are a real risk where agents read these labels next to flashcards, graphs and app code.

### Alternatives and what was changed

For 29 labels missed by two or more readers in A, alternative labels were written and read the same way (Claude, Gemini Neon, free group; `t9/alt-a-*.jsonl`, `t9/alt-a-scores.json`). A relabel was adopted when the alternative was clear for both Claude and Gemini and at least two of three readers, and the original was clear for at most one (`t9/alt-b-scores.json`: the 23 adopted labels were also read in framing B by Claude and Gemini, all clear or partial). 23 were adopted (table in the changelog and J8 item 15). Not adopted:

- `block diagram` ("block graph", "block chart", "stacked block chart" all read worse or equal), `parameter scale` ("parameter ladder", "difficulty ladder of a skill" only partial), `direction`, `array`, `temperature`: no label beat the current one, so they stay with a note (disposition: kept, rename wanted if a better word turns up).
- `omnivore`, `herbivore`, `carnivore`, `deciduous`, `evergreen`, `equator`, `ocean`: misread only under framing A, one dominant meaning, kept.
- `face of a shape` read **partial** for all three (flat surface only; the definition includes curved ones). It was kept because the bare label was missed 3/3 and it matches `edge of a shape`; Jonathan may prefer "surface of a shape".

### New terms from the open issues

Five issues were found open (#179-#183). Entries were drafted as candidates; labels were read in both framings by Claude, Gemini Neon and OpenCode with their alternatives (`t9/newterms-*.json`): "lesson" missed by all three in both framings (a class period), "spoken lesson" partial 3/3 in A, so **`spoken lesson`** with "lesson" as an alias; "claim" missed 3/3 in A, "key claim" partial 3/3 in both, so **`key claim`**; `story` (partial 3/3), `read-aloud text` (clear 3/3 in B) and `diagram brief` (mixed) keep the asked words. These are product-specific compounds, so partial is the realistic ceiling for a label read alone.

## Probe items and the sorting rounds (indicative, M9)

Items were drafted by a writer from each cluster's definitions (about 3 targets and 1 near miss per term for the easy pass; 2 targets and 2 near misses per term, terse and without cue words, for the hard pass), then filtered mechanically: no label or alias in an item, and no run of 4 or more words shared with any definition, scope, example or near miss (`filter_items.py`; dropped items are in `dropped-*.json`). Easy-pass writer: Gemini 4 Neon; hard-pass writer: Claude Opus. 12 clusters of 2 to 21 terms; raters sort each item into one term of its cluster or `none`, definitions in view, each rater with its own shuffle.

| Pass | Items | Per-rater agreement with the writer's term | Fleiss kappa, clusters |
|---|---|---|---|
| Easy | 707 | 94% to 100% | 0.96 to 1.00 (10 items missed by at least one rater) |
| Hard | 656 | Claude 82% to 100%, Gemini 90% to 100%, OpenCode 86% to 100% | 0.87 to 0.99 where 3+ raters (`classify-summary-hard.json`) |

The easy pass saturates, so it shows the definitions are usable and not that they are sharp; the hard pass is the informative one. Where a **majority** of raters sorted a hard item away from the writer's term, 21 of 656 items, most are the writer's gold being arguable. The ones that point at a real boundary (all in [`classify-disagreements-hard.json`](./classify-disagreements-hard.json)):

- `shape-edge` and `vertex` against `polygon` and `two-dimensional-shape`: items about counting the sides or tips of a drawn 2-D shape went to `polygon` for two of three raters.
- `divisor` against `remainder` (and `numerator` against `fraction`): an item asking which number the remainder must be smaller than, or where the 3 goes in 3 ÷ 4, went to the concept being asked about, not the one asked for.
- `odd-number` against `even-number`, `equals-sign` against `equation`: items built on a twist (is 0 odd; a chained "5 + 3 = 8 + 4 = 12") were sorted by topic.
- `concave-polygon` and `convex-polygon`: a star outline's inward tips went to `concave-polygon` as intended, but "no tips pointing inwards" on a doorframe went to `convex-polygon` and not `rectangle`.

None of these changed a definition in this branch: the probes are indicative, items are one writer's, and the data-and-patterns hard cluster has only 20 items (the writer returned few), so that cluster is thin. They are listed for learning-research and Jonathan.

## Files

`keyideas/`, `t9/` (readings, per-reader run record `*.run.json`, scores), `items/` and `items-hard/` (drafts, kept items, dropped items), `classify/` and `classify-hard/` (prompt, answer, run record per rater and cluster), `classify-summary*.json`, `classify-disagreements*.json`, `scripts/` (the code that produced all of it; `candidates.json` is the 181 candidates as they stood).

## Needs Jonathan's veto or decision

1. **J8 item 15**: the 23 relabels (reversible: old label stays an alias). Particularly `left-right direction` ("left and right" read best but a label may not contain "and"), `face of a shape` (partial), `money owed` (for `debt`) and `number zero`.
2. **J8 item 16**: `spoken lesson` and `key claim` over the asked "lesson" and "claim".
3. Whether to spend time on a better label for `block diagram` and `parameter scale` (no tested alternative beat them).
4. OpenAI is missing as a judge until the Codex plan resets (19 Dec) or a key exists; say if you want a rerun then.
