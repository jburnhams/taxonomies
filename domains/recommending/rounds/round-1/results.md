# Recommending stage 1, round 1: results

**In one line**: all three facets pass J23. Fleiss' κ is 0.95 on `area`, 0.78 on `use` and 0.81 on `evidence`.
The openai-gemini pair scores 0.95, 0.72 and 0.77. Only one item has no majority on a facet: `r01`'s `area` goes to
**Unsorted** (T7). The name test fails at 77% ([name-test/results.md](./name-test/results.md)), so 14 labels are
relabelled.

**How it was run**: on omarchy on 2026-11-30, kit `79471b2`, answers `572d98b` and `020e4da`. The raters were:
- Claude Opus 5.5 (`claude -p`).
- GPT-6.2-Astra (`codex exec`, effort high).
- Gemini 3.8 Flash (thinking high, through strata-models). Antigravity's Gemini 4 was out of quota and Mistral
  Large 4 timed out. Jonathan chose the route: [README](./README.md#running-the-raters-on-omarchy-through-each-vendors-cli).

Run details are at the top of each `answers/<rater>-raw.md`. All three CSVs had 50 well-formed rows on the first
run.

## Scores (`tools/kappa.py`, 50 items; [kappa.txt](./kappa.txt))

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 94% | 0.95 | 0.93 | 0.95 | 0.95 |
| use | 82% | 0.78 | 0.92 | 0.72 | 0.72 |
| evidence | 78% | 0.81 | 0.82 | 0.84 | 0.77 |

**Pass (J23)**: every Fleiss' κ is at least 0.6, and so is every openai-gemini κ.

## Disagreements and fixes

Ratings are given as claude / openai / gemini, then the majority (M5).

### area

- `r01` records / governance / representation: **SPLIT**, so Unsorted. It is a correction: Goodreads' licence
  allows research use only.
  - The licence is what binds, so `governance` fits the definitions best.
  - No rule changes. One split in 50 is within what J23 allows.
- `r15` evaluation / exploration / evaluation: `evaluation`. Thompson sampling used to allocate an experiment costs
  statistical power.
- `r39` planning / selection / selection: `selection`. SlateQ's slate value under a conditional logit.

### use

Gemini 3.8 Flash says `media` against two `any` ratings on six items (`r03`, `r06`, `r08`, `r17`, `r35`, `r40`):
- baselines and models compared on MovieLens, Amazon or Spotify data;
- YouTube's quality layer.

The round's rule already says that where the evidence comes from does not decide the use, and so does `media`'s near
miss. Gemini did not follow it. `r29` (any / media / media) and `r38` (media / any / media) have the same root.

**Fix**: the principle now states the rule ([`../../facets.md`](../../facets.md)). `media`'s scope now excludes
model comparisons run on film, book or video datasets.

### evidence

Eleven items had no unanimous rating. They fall into three causes, each with a fix.

1. **No order for "strongest"** (`r10`, live-test / offline-data / live-test). HSTU reports public benchmarks and
   production results.
   - **Fix**: the principle now gives an order: `live-test`, `offline-data`, `small-study`, `simulation`, `theory`,
     `account`, `proposal`.
2. **A method stated without proof or data**:
   - `r22`, account / theory / theory: the xQuAD formula.
   - `r49`, offline-data / theory / theory: CRM's argument.
   - `r29`, offline-data / theory / offline-data: censoring.

   **Fix**: `account`'s scope now covers a formula or method stated without proof or data. `theory`'s near miss
   names `r22`. Under the new rule, `r22` would be `account`.
3. **Corrections**:
   - `r01`, account / account / proposal: a licence.
   - `r24`, proposal / theory / proposal: LinUCB qualified.
   - `r37`, proposal / account / proposal: an author list.

   `proposal`'s scope said that corrections take the source's evidence. The prompt's rule said corrections are
   `proposal` unless they state a result. **Fix**: the glossary now follows the rule. A correction is `proposal`
   unless it quotes a measured result.

Single dissents that need no change:
- `r17` (MovieLens has no exposures) and `r21`, `r26`: one rater each.
- `r34` small-study / small-study / offline-data: a replay of a 39-student study. `small-study` now has a near miss
  for it.

## Spread (majority label per item, T7 and M3)

| Facet | Items per value |
|---|---|
| area | prediction 9, evaluation 8, selection 7, values 7, governance 5, exploration 5, signals 4, records 2, planning 1, representation 1, Unsorted 1 |
| use | any 32, elearning 11, media 7 |
| evidence | proposal 17, account 11, offline-data 10, theory 5, simulation 4, live-test 2, small-study 1 |

Seven values have fewer than five items (M3). They are `signals`, `records`, `planning`, `representation`,
`simulation`, `live-test` and `small-study`.

## Next

Round 2 follows `learning`'s route:
- **Sample**: the held-out set `h01`-`h50` ([`../../samples.md`](../../samples.md)).
- **Changes**: the fixes above, with the 61 labels (14 of them new) in a fresh name test.
- **Thin values**: probe items (M9, J34) for any value still under five across both rounds.
