# Recommending stage 3 (media), round 1: results

**In one line**: on 40 sentences quoted from the framework and the research notes, three raters agree on `grain` (Fleiss' κ 0.76) and `surface` (0.90); the two non-Claude raters agree at 0.74 and 0.86.

Items are verbatim ([`draw.py`](./draw.py) with [`candidates.csv`](./candidates.csv), seed 4402; the drafter's key in [`key.csv`](./key.csv)). Raters: Claude Opus 5.5 (`claude -p`), Gemini 4 Neon high (`agy -p`) and `gpt-6-luna`, an OpenAI model, through OpenCode's Go plan (`run_rater.py cli opencode`): Codex was over its usage limit until 2026-12-19. That route is recorded as a deviation in the run record (method M6, OpenCode as a route).

| Facet | Unanimous | Fleiss' κ | OpenAI-Gemini Cohen's κ | Splits |
|---|---|---|---|---|
| `grain` | 90% | 0.76 | 0.74 | 0 |
| `surface` | 95% | 0.90 | 0.86 | 0 |

Disagreements are one-offs: `m06`, `m12`, `m14`, `m40` on `grain` (a part or a collection read as one work, and a version as the work), `m05` and `m32` on `surface`. **Limit**: 32 of 40 quoted sentences are about no particular screen (`every-surface`) and 33 are about one work, so this round says little about the other values; [round 2](../stage3-round-2/results.md) covers them.
