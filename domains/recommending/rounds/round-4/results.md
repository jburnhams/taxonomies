# Recommending stage 1, round 4: probe results

**In one line**: `small-study` is filled. Both revised targets made the judges' shortlist and both landed on
`small-study`, which brings it to 6 items across rounds 1-4. Every value of all three facets now has at least five
items.

**How it was run**:
- On omarchy on 2026-11-30, answers `ba395ad`, with Claude Opus 5.5 and Gemini 3.8 Flash (through strata-models,
  $0.14 on the paid key).
- Codex did not run, because the ChatGPT plan had reached its usage limit (resets 2026-12-03).
- Under the rule fixed in advance, two agreeing judges or raters already make the two-of-three, so the third answer
  cannot change any outcome below except `w13`'s place on the shortlist. `w13` is a near miss and does not decide
  whether a value is filled. So the round is scored now, and Codex's answers can be added later for the record.

## Shortlist (pass 2)

| Draft | claude | gemini | Shortlisted |
|---|---|---|---|
| `w09` R33, 215 undergraduates (target) | faithful, plain | faithful, plain | yes |
| `w12` ZPDES, about 400 pupils (target) | faithful, plain | faithful, plain | yes |
| `w13` simulated Type I error (near miss) | faithful, plain | not faithful ("two" conditions and "students" are not in the passage) | undecided without Codex |
| `w14` ASSISTments logs (near miss) | faithful, plain | faithful, plain | yes |

## Where they landed

| Probe | claude | gemini | Majority (2 of 3 already) | Result |
|---|---|---|---|---|
| `w09` | selection, elearning, small-study | selection, elearning, small-study | `small-study` | passes |
| `w12` | exploration, elearning, small-study | planning, elearning, small-study | `small-study` | passes |
| `w13` | evaluation, any, simulation | evaluation, any, simulation | `simulation` | lands off `small-study` (not scored) |
| `w14` | exploration, elearning, offline-data | exploration, elearning, offline-data | `offline-data` | passes |

## Spread after the probes (rounds 1-2 majority labels plus passing probes)

Two values were under five after rounds 1 and 2. Both now pass:
- `records`: 8 items (3 + 5 from round 3).
- `small-study`: 6 items (2 + 2 from round 3 + 2 from round 4).

Every value of `area`, `use` and `evidence` now has at least five items (M3).

## Stage 1 status

Stage 1 now meets everything the precedent asks for:
- **J23 agreement** passes in rounds 1 and 2 on every facet. Round 2 was on held-out items.
- **T9 name test** passes at 89%.
- **M3**: every value has five items.

As in `learning`, stage 1 is ready for Jonathan to adopt. Adopting it moves the 61 entries from `candidate` to
`approved` and lets recommending-research switch to the glossary's words.
