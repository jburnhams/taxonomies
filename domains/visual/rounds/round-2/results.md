# Visual stage 1, round 2: results

**In one line**: round 2 passes, on the 50 held-out items with round 1's fixes. Fleiss' κ is 0.87 on `task`,
0.77 on `grounding` and 0.91 on `evidence` (round 1: 0.83, 0.78, 0.66); the openai-gemini pair scores 0.86, 0.80 and
0.87. No item lacks a majority, so nothing new goes to Unsorted. The name test passes at 94%
([name-test/results.md](./name-test/results.md)).

**How it was run**: on omarchy on 2026-11-30, kit `bd7494a`, answers `00f9582`. Same raters as round 1: Claude Opus
5.5 (`claude -p`, effort high), GPT-6.2-Astra (`codex exec`, effort high), Gemini 3.8 Flash (thinking high, strata-
models, paid key). Gemini's first rating call hit strata's 600 s read timeout; the one rerun finished. Gemini cost
$0.19 known, at most about $0.44 if the timed-out call was billed. All three CSVs had 50 well-formed rows.

## Scores (`tools/kappa.py`, 50 items; [kappa.txt](./kappa.txt))

| Facet | Unanimous | Fleiss κ | claude-openai | claude-gemini | openai-gemini |
|---|---|---|---|---|---|
| task | 84% | 0.87 | 0.86 | 0.90 | 0.86 |
| grounding | 80% | 0.77 | 0.82 | 0.70 | 0.80 |
| evidence | 92% | 0.91 | 0.90 | 0.97 | 0.87 |

**Pass (J23)**: every Fleiss' κ and every openai-gemini κ is at least 0.6.

## Disagreements and fixes

Ratings are claude / openai / gemini.

- **`evidence`** rose from 0.66 to 0.91: round 1's rules on stated numbers and corrections worked. Four items still
  differ by one rater (`h04`, `h16`, `h26`, `h47`); no fix.
- **`task`**: openai still takes some method items as `evaluation` (`h07`, `h19`, `h39`, `h49`), down from seven
  items to four; capture-type and storage items split between `storage` and `estimation` (`h02`, `h35`). No fix: each
  majority follows the rules.
- **`grounding`** stayed level. Two patterns:
  - identity-conditioned generators (`h01` PuLID, `h34` InstantID, `h38` IP-Adapter): claude took the person's input
    photo as a reference (`same-subject`), the others as the one image (`single-image`). Fix: scope note on
    `same-subject`: a generator conditioned on a photo of the person uses a reference photo. This reverses the
    majority on these three, so the next round should test it.
  - metrics and storage of restoration layers read as `same-capture` (`h02`, `h47`, gemini). Fix: scope note on
    `same-capture`: a ground truth is not an input.

## Unsorted (T7)

No new items. Round 1's three (`r02` `task`, `r32` `grounding`, `r07` `evidence`) stay, one per facet, so no value
is missing (T7).
