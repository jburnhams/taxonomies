# Recommending stage 3 (media), round 1: results

**In one line**: on 40 sentences quoted from the framework and the research notes, three raters agree on `grain` (Fleiss' κ 0.76) and `surface` (0.90); the two non-Claude raters agree at 0.74 and 0.86.

Items are verbatim ([`draw.py`](./draw.py) with [`candidates.csv`](./candidates.csv), seed 4402; the drafter's key in [`key.csv`](./key.csv)). Raters: Claude Opus 5.5 (`claude -p`), Gemini 4 Neon high (`agy -p`) and `gpt-6-luna`, an OpenAI model, through OpenCode's Go plan (`run_rater.py cli opencode`): Codex was over its usage limit until 2026-12-19. That route is recorded as a deviation in the run record (method M6, OpenCode as a route).

| Facet | Unanimous | Fleiss' κ | OpenAI-Gemini Cohen's κ | Splits |
|---|---|---|---|---|
| `grain` | 90% | 0.76 | 0.74 | 0 |
| `surface` | 95% | 0.90 | 0.86 | 0 |

A fourth rater, GLM-5.3 (OpenCode's Go plan, through strata-models; family `zhipu`), was added: four raters give Fleiss κ 0.83 (`grain`) and 0.87 (`surface`), every pair at 0.70 or more.

**Unsorted**: the prompt asks for the closest value and a note when none fits, as in stages 1 and 2, so a no-fit shows only in the notes. Two raters say no grain fits `m37` (a retrieval index); one each says so of `m23` (playback events) and `m27` (a general critique). One item is Unsorted by two raters, under the limit of three.

Disagreements are one-offs: `m06`, `m12`, `m14`, `m40` on `grain` (a part or a collection read as one work, and a version as the work), `m05` and `m32` on `surface`. **Limit**: 32 of 40 quoted sentences are about no particular screen (`every-surface`) and 33 are about one work, so this round says little about the other values; [round 2](../stage3-round-2/results.md) covers them.
