# Learning taxonomy stage 2b, round 2 (`alignment` revalidation): results

**In one line**: after tightening the `partial-match` vs `narrower-than` boundary in `glossary.md` (strict subset -> `narrower-than`; strict superset -> `broader-than`; non-nested overlap -> `partial-match`), `alignment` was revalidated in a fresh 3-family agreement round across 32 items and passed J23 with **97% unanimous agreement (Fleiss' κ = 0.97; OpenAI–Gemini Cohen's κ = 0.96; 0 Unsorted; 0 splits)**.

## Why a follow-up round was run

Round 1 (`../stage2b-round-1/`) tested the pre-tightening definitions, under which `a07` (Australia Y2 "twos only" vs `tables.2_5_10`) and `a10` (Singapore P1 no-renaming subset vs `mental_two_digit`) were classified as `partial-match`. Because Codex review rightly identified overlap between `partial-match` and `narrower-than`, we made those boundaries mutually exclusive in `glossary.md` and re-ran `alignment` independently with prompts regenerated from the approved glossary (`make_prompts.py`, seeds 400/420/440). Two additional non-nested overlap items (`a31`, `a32`) were appended so every value had at least 5 items in the 32-item sample.

## Agreement (T8 / J23)

Three independent raters from three model families (Claude Opus 5.5 medium, OpenAI `gpt-6.2-astra` medium, Gemini 4 Neon medium), each run with zero tools and zero web, using shuffled definitions from the revised glossary.

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | J23 (≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `alignment` | 32 items (`a01`–`a32`) | 97% (31/32) | **0.97** | 0.96 | 1.00 | **0.96** | 0 / 0 | Pass |

## Key boundary checks

- **`a07`** (twos only vs `tables.2_5_10`): **3/3 unanimous `narrower-than`** (shifted cleanly from Round 1's `partial-match`).
- **`a10`** (no-renaming subset vs `mental_two_digit`): **3/3 unanimous `narrower-than`** (shifted cleanly from Round 1's `partial-match`).
- **`a06`, `a08`, `a09`, `a31`, `a32`** (non-nested overlaps): **3/3 unanimous `partial-match`** on all 5 items.
- **Single non-unanimous item (`a16`)**: US G1 "Partition circles and rectangles into two and four equal shares" -> `quarter_shape` (Claude: `narrower-than`, OpenAI: `partial-match`, Gemini: `narrower-than` -> majority `narrower-than`). OpenAI noted that "two equal shares" lies outside `quarter_shape`, whereas Claude and Gemini followed the parenthetical sub-case framing — a genuine boundary nuance rather than a definition defect.
