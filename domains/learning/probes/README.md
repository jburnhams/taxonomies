# Learning stage 1: probe items (M9)

**In one line**: values that stayed under five items get probes. Round 3 rated the 37 items
quoted from learning-research (step 1). It filled `science`, `oral-language` and
`school-age` but gave nothing to `practice`, `engagement`, `governance` or `adult`, so 32
drafts are written here for those four (step 2). Three judges score them (step 3) and the
shortlist goes to probe round 4.

## Step 1: quoted items

- [`quote.py`](./quote.py) writes [`quoted.csv`](./quoted.csv): every item in learning-research
  `2c13025` that was not in stage 1's population (`d6e1959`), drawn by `sample.py`'s own
  rules. Rated in [round 3](../rounds/round-3/results.md).

## Step 2: written drafts

- [`make_drafts.py`](./make_drafts.py) writes [`drafts.csv`](./drafts.csv) from learning-research
  `c1a68ff`. `d31` and `d32` were added after review to bring the near misses to half and fails if a quoted passage is not in the file it names. Drafted by Claude.
- Columns: `id`, `kind` (`target` or `near`), `target` (the value a target is written for, or
  the value a near miss sits next to), the draft (written as a topic-doc finding, with its
  [doc / heading]), `from`, `cites` and `source_passage`. `kind` and `target` are never
  shown to the judges or raters.
- 16 targets and 16 near misses (half, as M9 asks), about five times the six items needed (practice 1,
  engagement 1, governance 1, adult 3):

| Value | Targets | Near misses, and the neighbour they belong to |
|---|---|---|
| `practice` | 4: testing effect, spacing, fixed vs expanding gaps, interleaving | 4: a forgetting model (`learner-model`), review rate and RL policies (`sequencing`), multiple-choice lures (`instruction`) |
| `engagement` | 4: tangible rewards, competition in games, choice, the score | 4: feedback and praise, spoken words for pre-readers, ICAP's order (`instruction`), the ICO on stopping (`governance`) |
| `governance` | 4: profiling, WCAG targets, WHO screen time, data privacy law | 4: distracting free apps, cheers, an adult beside the child, self-determination theory (`engagement`) |
| `adult` | 4: spacing gaps (1,354 adults), repeated retrieval (college students), interleaved painters (undergraduates), the Leitner arrival rate (Mechanical Turk workers) | 4: praise in children and students, the spacing literature's ages (`mixed-age`); Duolingo learners, FSRS parameters (`unstated`) |

## Step 3: judges and shortlist

- [`make_judge_prompt.py`](./make_judge_prompt.py) writes [`judge-prompt.md`](./judge-prompt.md):
  the drafts shuffled (seed 91), with `cites` and `source_passage` only, and three questions
  (faithful, plain, ambiguous) plus an optional rewrite.
- `judgements/<judge>.csv` and `-raw.md`: Claude Opus 5.5, GPT-6.2-Astra and Gemini 4 Carbon
  High, each in a fresh empty folder (M6), with the commands of
  [round 1](../rounds/round-1/README.md).
- The drafter revises once on their notes; the shortlist keeps drafts that two of the three
  judges pass as faithful and plain, ranked by `ambiguous`, keeping the near-miss share.
- Pass 1 ran on omarchy (answers `dabbc75`; Gemini rerun once for unquoted commas). Two of
  three judges passed 14 of 32. All 32 are revised once in [`revised.csv`](./revised.csv)
  ([`make_revised.py`](./make_revised.py)); pass 2 (`judge-prompt-2.md`) and
  [round 4](../rounds/round-4/README.md) follow. Results and the shortlist: [`shortlist.md`](./shortlist.md).
- Pass 2 (answers `c69c106`): two of three judges passed 26 of 32, all kept as the
  [shortlist](./shortlist.md) (14 targets, 12 near misses), fixed before round 4 was read.
  In [round 4](../rounds/round-4/results.md) all 26 landed where they were written to.
