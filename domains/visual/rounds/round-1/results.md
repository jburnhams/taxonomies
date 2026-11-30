# Visual stage 1, round 1: results

**In one line**: all three facets pass J23. Fleiss' κ is 0.83 on `task`, 0.78 on `grounding` and 0.66 on
`evidence`; the openai-gemini pair scores 0.78, 0.79 and 0.62. Two items have no majority on one facet each and go
to **Unsorted** (T7). The name test passes at 92% ([name-test/results.md](./name-test/results.md)), and the four
labels that failed are relabelled.

**How it was run**: on omarchy on 2026-11-30, kit `2ce156e`, answers `128dd80` and `8de96af`. The raters were:
- Claude Opus 5.5 (`claude -p`, effort high).
- GPT-6.2-Astra (`codex exec`, effort high, read-only).
- Gemini 3.8 Flash (thinking high, through strata-models on the paid key, by Jonathan's choice on 2026-11-30;
  Antigravity was out of quota). A first call with `max_tokens` 32,000 spent all of it thinking and returned no
  CSV; the rerun at 64,000 finished. Gemini cost $0.34 in all, the unused call included.

Run details are at the top of each `answers/<rater>-raw.md`. All three CSVs had 50 well-formed rows.

## Scores (`tools/kappa.py`, 50 items; [kappa.txt](./kappa.txt))

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| task | 80% | 0.83 | 0.76 | 0.95 | 0.78 |
| grounding | 80% | 0.78 | 0.81 | 0.75 | 0.79 |
| evidence | 68% | 0.66 | 0.70 | 0.65 | 0.62 |

**Pass (J23)**: every Fleiss' κ is at least 0.6, and so is every openai-gemini κ. `evidence` only just passes.

## Disagreements and fixes

Ratings are claude / openai / gemini, then the majority (M5).

- **`task`: method results read as `evaluation`** (`r06`, `r18`, `r26`, `r31`, `r36`, `r38`, `r48`, all openai).
  An item that reports how well a method works was taken as being about evaluation. Fix: scope note on
  `evaluation`: such an item takes the method's task; `evaluation` is for how to measure.
- **`task`: datasets and licences** (`r02` estimation / records / evaluation, SPLIT; `r42` IMDB-Clean, `r24` licences
  for fits). A dataset or a licence was read as `records`. Fix: rater rule: a dataset or a licence takes the task it
  serves (an age dataset is `estimation`), and a correction takes the task of the question its doc answers. `r02`
  goes to Unsorted.
- **`grounding`: `none` versus `single-image`** (`r15`, `r25`, `r34`, `r37`, `r46`). Open notes and corrections about a
  method were taken as using no subject evidence. Fix: scope note on `none`: only when no image of a subject is
  involved.
- **`grounding`: `r32`** (single-image / population-only / none, SPLIT): a correction about a recogniser's synthetic
  training data. Training data is not subject evidence (rule), so `single-image`; goes to Unsorted for round 2.
- **`grounding`: `r29`, `r42`** (`single-image` versus `same-subject`): a hallucination test on faces that have
  references, and a dataset cleaned with recognition embeddings. Left: the majority read the rule as written.
- **`evidence`: stated numbers** (`r14`, `r22`, `r25`, `r47`: `account` versus `benchmark`). Fix: scope note on
  `account` (now "description only"): a measured number the item states makes it `benchmark`, even if the data are
  not named.
- **`evidence`: corrections and conclusions** (`r02`, `r04`, `r16`, `r21`, `r32`, `r34`, `r35`: `account` versus
  `proposal`; `r07`, `r45`: `theory`). Fix, as in `recommending`: a correction is `proposal` unless it quotes a
  measured result; a conclusion citing a theorem stays `proposal`; `theory` only when the item gives the proof.
  `r07` goes to Unsorted.
- **`evidence`: `r13`, `r41`** (`proposal` versus `benchmark`): conclusions that quote a model's size, timing or
  saturation point. Left: covered by the rule above (a conclusion stays `proposal`).

## Unsorted (T7)

- `r02` `task` (estimation / records / evaluation): one item, so no new value.
- `r32` `grounding` (single-image / population-only / none).
- `r07` `evidence` (theory / real-photos / proposal).

## Next

Round 2 runs the three raters on the 50 held-out items with these fixes, and a fresh name test of the four new
labels ([`../round-2/`](../round-2/)).
