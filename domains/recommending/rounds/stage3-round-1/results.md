# Recommending stage 3 (media), round 1: results

**In one line**: on 40 sentences quoted from the framework and the research notes, two raters (Claude and Gemini) agree on `grain` (Cohen's κ 0.84) and `surface` (0.92). Adoption waits for the third family: Codex was over its usage limit until 2026-12-19.

Items are verbatim ([`draw.py`](./draw.py) with [`candidates.csv`](./candidates.csv), seed 4402; the drafter's key in [`key.csv`](./key.csv)). Raters: Claude Opus 5.5 (`claude -p`) and Gemini 4 Neon high (`agy -p`).

| Facet | Agreement | Cohen's κ |
|---|---|---|
| `grain` | 95% | 0.84 |
| `surface` | 98% | 0.92 |

Disagreements: `m06` and `m12` on `grain`, `m05` on `surface`. **Limit**: 32 of 40 quoted sentences are about no particular screen (`every-surface`), so this round says little about the screens; [round 2](../stage3-round-2/results.md) covers them.
