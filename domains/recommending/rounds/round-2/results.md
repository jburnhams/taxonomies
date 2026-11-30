# Recommending stage 1, round 2: results

**In one line**: round 2 passes. All three facets clear the agreement bar (J23), with Fleiss' κ of 0.89 on `area`,
0.76 on `use` and 0.81 on `evidence`. The openai-gemini pair scores 0.88, 0.72 and 0.78. The name test passes at 89%
([name-test/results.md](./name-test/results.md)). One item, `h27`'s `evidence`, has no majority, so it goes to
Unsorted (T7).

**How it was run**:
- On omarchy on 2026-11-30, with kit `1868d58` and answers `4abe74f`.
- The raters were Claude Opus 5.5 (`claude -p`, effort high), GPT-6.2-Astra (`codex exec`, effort high) and Gemini
  3.8 Flash (thinking high, through strata-models). Antigravity's quota was still exhausted.
- Each rater ran once in a fresh folder, and all three answer files had 50 valid rows.
- The paid Gemini key cost $0.14. The other runs were billed to the plans.

## Scores (`tools/kappa.py`, 50 held-out items; [kappa.txt](./kappa.txt))

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| area | 86% | 0.89 | 0.86 | 0.93 | 0.88 |
| use | 82% | 0.76 | 0.78 | 0.79 | 0.72 |
| evidence | 82% | 0.81 | 0.88 | 0.76 | 0.78 |

**Pass (J23)**: every Fleiss' κ and every openai-gemini κ is ≥ 0.6. Both rounds pass, the second on items no rater
had seen.

## Disagreements (claude / openai / gemini → majority)

### area

Seven items had no unanimous rating, and each had a majority.

| Item | Ratings | Majority | Notes |
|---|---|---|---|
| `h11` | selection / prediction / selection | selection | |
| `h21` | prediction / representation / representation | representation | The situation-aware review: "situation" as a feature. |
| `h30` | planning / evaluation / planning | planning | |
| `h35` | planning / selection / selection | selection | |
| `h39` | signals / prediction / signals | signals | |
| `h42` | selection / evaluation / selection | selection | |
| `h49` | planning / planning / selection | planning | REINFORCE over sequences. |

`planning` against `selection` came up again, as in round 1's `r39`. The near miss on `planning` (a contextual
bandit does not change the next state) did its job on two of these three items.

### use

Ten items had no unanimous rating, and each had a majority.

| Item | Ratings | Majority | Notes |
|---|---|---|---|
| `h07`, `h26`, `h46` | any / media / any | any | |
| `h12` | media / media / any | media | Keeping saves and follows as outcomes. |
| `h47` | media / media / any | media | Exact search per child-safe subset. |
| `h13` | any / elearning / any | any | |
| `h18`, `h32` | media / any / any | any | |
| `h45` | elearning / elearning / any | elearning | |

Round 1's single pattern has gone: Gemini no longer takes media-dataset findings as `media`. What is left is an
even scatter across the three raters. `use` stays the lowest facet and is still well above 0.6.

### evidence

Nine items had no unanimous rating. One has no majority.

| Item | Ratings | Majority | Notes |
|---|---|---|---|
| `h04`, `h36` | live-test / live-test / offline-data | live-test | |
| `h24` | live-test / live-test / proposal | live-test | |
| `h27` | live-test / account / offline-data | **SPLIT** | GenRec, a paper with offline and live results; its summary names neither. Goes to Unsorted. |
| `h43` | simulation / offline-data / simulation | simulation | |
| `h44` | offline-data / account / account | account | A survey with no numbers in its summary. |
| `h45` | small-study / small-study / offline-data | small-study | |
| `h48` | simulation / simulation / account | simulation | |
| `h49` | live-test / offline-data / offline-data | offline-data | |

Under the strength order, the YouTube REINFORCE paper (`h49`) should be `live-test` if its summary named the live
experiment. It does not, so the raters went by what the item says.

No rule changes after round 2.

## Spread across both rounds (majority label per item, T7 and M3; 100 items)

| Facet | Items per value |
|---|---|
| area | prediction 20, evaluation 14, selection 13, values 10, signals 10, exploration 9, governance 8, representation 7, planning 5, records 3, Unsorted 1 |
| use | any 66, elearning 20, media 14 |
| evidence | proposal 42, offline-data 21, account 17, simulation 6, live-test 6, theory 5, small-study 2, Unsorted 1 |

Two values still have fewer than five items (M3): `records` has 3 and `small-study` has 2.

## Next

Following `learning`'s route:
- **Probe round (M9, J34)**: a probe round on items recommending-research gained after the population was drawn
  (`1b3f3bd`). These include the design's two-speed decisions D24, F8 and F9, which are rich in `records`. Elearning
  sources with classroom studies would serve `small-study`.
- **Adoption**: if the probes bring both values to five, stage 1 is ready for Jonathan to adopt.
