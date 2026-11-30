# Recommending stage 1: probe items (M9)

**In one line**: two values, `records` (3 items) and `small-study` (2 items), stayed under five items across rounds
1 and 2. This folder adds probe items for them in two kinds: quoted items, which are new findings taken from the
repo, and written drafts. All of them are rated in probe round 3.

## Step 1: quoted items

[`quote.py`](./quote.py) is copied from `learning`'s. It writes [`quoted.csv`](./quoted.csv) by taking every item in
recommending-research `c595eb6` that was not in stage 1's population (`1b3f3bd`), using `sample.py`'s own rules.
This gives 8 items: one rewritten MMoE finding, and the two-speed design (D24, F8, F9).

## Step 2: written drafts

[`drafts.csv`](./drafts.csv) holds 16 drafts written by Claude. Each one restates a passage that recommending-research
already has, as a topic-doc finding.

| Value | Targets | Near misses, and the neighbour they belong to |
|---|---|---|
| `records` | 4: KuaiRand's random exposures, xAPI statements, Caliper's missing offer event, what MovieLens holds | 4: Open Bandit's estimators (`evaluation`), click weighting by examination (`signals`), ICO minimisation (`governance`), the uniform random slice (`evaluation`) |
| `small-study` | 4: 215 undergraduates (R33), the 38-person eye-tracking study, MMR's five-person pilot, ZPDES with about 400 pupils | 4: simulated Thompson-sampling experiments (`simulation`), ASSISTments logs (`offline-data`), the cursor logs at scale (`offline-data`), the fractions game deployed to 2,000 players (`live-test`) |

That gives about five times the five items needed. Half are near misses, as M9 asks.

## Step 3: judges and shortlist, fixed in advance

**The judges**:
- [`make_judge_prompt.py`](./make_judge_prompt.py) writes [`judge-prompt.md`](./judge-prompt.md) (seed 121).
- The judges see only each draft, what it cites and the passage it rests on.

**Who judges**: the three raters of round 2 do, each in a fresh folder. The answers go in
`judgements/<judge>.csv`.

**The shortlist rule**: a draft is on the shortlist if two of the three judges mark it both `faithful` and `plain`.
This is applied mechanically, so the shortlist does not depend on round 3's answers.

**What differs from `learning`**: there is no revision pass. The judges and round 3 run together, so a draft that
fails the judges is simply dropped.
