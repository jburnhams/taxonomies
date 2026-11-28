# Voice stage 3 (generation), round 3: results

**In one line**: both facets pass J23 on 36 fresh in-area items. `method` scores Fleiss'
κ 0.97 (non-Claude pair 1.00) and `origin` 0.77 (pair 0.73), up from 0.71 and 0.59. The
"judge the method as used for Jonathan" rule held on the model papers, with no test-corpus
misreading left. `mixed-data` is thin: 3 test items over three rounds.

Run on omarchy on 2026-11-28 from kit `25e7aca`, with answers in `f8a5c79`. Gemini took
11 minutes, the others under a minute.

## In the area

`in_area`: 90% unanimous, Fleiss' κ 0.68 (openai-gemini 0.77), lower than rounds 1 and 2
(0.91, 0.90). 36 of 40 are in the area; 4 are out (`gf05, gf22, gf33, gf34`). The four
split items (`gf08, gf17, gf21, gf22`) each have a majority.

## Scores (`tools/kappa.py --where in_area=yes`, 36 items)

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini | J23 |
|---|---|---|---|---|---|---|
| method | 97% | 0.97 | 0.96 | 0.96 | 1.00 | pass |
| origin | 89% | 0.77 | 0.84 | 0.72 | 0.73 | pass |

## Disagreements (claude / openai / gemini → majority, M5)

- `gf06` method: data / input / input → input (Step-Audio-EditX edits a clip by instruction)
- `gf01` origin: others-data / others-data / real-data → others-data (style vectors averaged
  over many texts of one style class)
- `gf06` origin: synthetic-data / synthetic-data / real-data → synthetic-data
- `gf14` origin: mixed-data / others-data / others-data → others-data (active learning over
  many speakers)
- `gf15` origin: real-data / others-data / real-data → real-data (T-POP: about 20 of his clicks)

## Values covered (majority values)

| Facet | Round 3 | Rounds 1-3 (99 items) |
|---|---|---|
| method | input 17, weights 10, architecture 5, data 3, preference 1 | input 40, weights 21, data 17, architecture 14, preference 7 |
| origin | real-data 29, others-data 5, synthetic-data 2 | real-data 67, others-data 17, synthetic-data 12, mixed-data 3 |

The rule changes were tested in round 3, which had no `mixed-data` item. Its 3 items, all
in rounds 1 and 2, had a majority each. No change is made; it is listed with stage 2's
thin values for Jonathan.
