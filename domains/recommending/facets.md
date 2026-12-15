# Recommending taxonomy: facets

**In one line**: three sorting questions for every source and finding in recommending-research (which part of
the engine, which use, what kind of evidence), set A, chosen by Jonathan 2026-11-30, with the two alternatives he
did not take.

**In plain words**: a facet is a question you can ask of any item, with a short list of answers. With set A you
could find, for example, "every finding about exploration that applies to elearning and was shown only in
simulation". The research pass and the designs most often need that kind of question. Stage 1 only needs facets
that work across the whole repo. The elearning and media stages get finer ones later (proposal M1).

**Status**: set A chosen by Jonathan 2026-11-30 (process step 4) and in use since 2026-11-30 (stage 1 adopted). Its 20 values are `approved` in [`glossary.md`](./glossary.md).

## How these were found

- **Compared unlike items** (constant comparison) in the [build sample](./samples.md):
  - a dataset's random exposures (`b26`);
  - a Flashtap update rule (`b28`);
  - an xAPI statement (`b18`);
  - the BBC's editorial review (`b05`);
  - a regret bound (`b10`).

  Each of these is about one part of the engine, applies to one use or to all, and rests on a different kind of
  evidence: a live test, a public dataset, a classroom study, a simulation, theory, a description, or our own
  proposal.
- **Reused the scope's competency questions**: CQ1 gives `area`, CQ2 gives `evidence` and CQ3 gives `use`
  ([scope.md](./scope.md)). The values of `area` follow the research agenda's questions Q1-Q14, grouped, and the
  framework's chapters 4-13.
- **Checked against general categories** (OBO Foundry Table 1):
  - `area` is a process, the part of the engine's work;
  - `use` is a role, the application;
  - `evidence` is a quality of the item.
- **Tried on the build sample**: one sorter, not a round. Every item took one value of each facet. The counts are
  in the tables below. In a first try, a single `selection` value took 18 of 60 items, so it was split into
  `selection` and `planning`.

## Set A (chosen): area, use, evidence

### Area (`area`)

- **Question**: which part of the engine is it about?
- **Principle**: the part of the engine that would change if the item were acted on.
- **Values**: `signals`, `representation`, `prediction`, `selection`, `planning`, `exploration`, `values`, `evaluation`, `records`, `governance`
- **Value notes** (build-sample count in brackets):
  - `signals` (4): what observations mean: implicit feedback, exposure and examination, duration, position, evidence weights.
  - `representation` (4): how items and people are described: embeddings, entities, external graphs, profiles, retrieval indexes.
  - `prediction` (5): outcome models: acceptance, engagement, fulfilment, delayed outcomes, the model ladder and baselines.
  - `selection` (10): choosing now: the scoring rule, ranking, slates, diversity, page composition.
  - `planning` (8): choosing with the future in mind: instrumental value, sequences, lookahead, RL.
  - `exploration` (4): trying the uncertain: bandits, Thompson sampling, eligible sets, propensities as an explorer's output.
  - `values` (4): what the application wants beyond engagement: desirability, lambda, guardrails, editorial and survey input.
  - `evaluation` (12): telling whether it works: offline protocol, off-policy estimates, online designs, simulators.
  - `records` (8): what is logged and in what format: decision and exposure records, event standards, datasets.
  - `governance` (1): law, children's safeguards, privacy, minimisation.

### Use (`use`)

- **Question**: which use does it apply to?
- **Principle**: the application where acting on it would change something. Where the evidence was measured (a video platform, a film dataset, a classroom) does not decide it (round 1: one rater took 8 such items as `media`).
- **Values**: `elearning`, `media`, `any`
- **Value notes**:
  - `elearning` (15): choosing a learner's next activity, Flashtap first.
  - `media` (18): video and audiobook libraries.
  - `any` (27): the engine in general.

### Evidence (`evidence`)

- **Question**: what kind of evidence stands behind it?
- **Principle**: the strongest support the item itself reports, taking the item as written. For a source, this is
  its own method. For a finding, it is the method behind the claim. "Strongest" is the first in this order: `live-test`, `offline-data`, `small-study`,
  `simulation`, `theory`, `account`, `proposal` (round 1: `r10` cites offline and production results, so `live-test`).
- **Values**: `live-test`, `offline-data`, `small-study`, `simulation`, `theory`, `account`, `proposal`
- **Value notes**:
  - `live-test` (6): an online test on a production platform, which is the authors' claim for that platform.
  - `offline-data` (12): offline results on logged or benchmark data, public or private (was `public-data`; step 5).
  - `small-study` (7): a classroom, lab or small user study with real people.
  - `simulation` (2): results from a simulator only.
  - `theory` (5): a proof, derivation or textbook argument.
  - `account` (7): a description, specification or position with no data, such as a standard, a blog post or an essay.
  - `proposal` (21): our own decision, experiment or open question.

### Step 5: bare facet test (12 items, 2026-11-30)

One sorter classified `t01`-`t12` with the facet names and value notes only. All twelve took a value of each facet; four hesitated:

- `t11` (Bing cursor logs): offline analysis of a platform's private logs had no `evidence` value, so `public-data` became `offline-data`.
- `t07` (providers' tags as ranker features): `selection` or `prediction`; a ranker's scoring model and features are `prediction` (scope notes on both).
- `t04` (an Open item naming unstored sources): an Open or not-stored note takes the area of the question its doc answers (rule for raters).
- `t01` (build the outcome model before the explorer): `exploration` or `prediction`; the first thing named decides (rule for raters, as `learning`).

### Checks

- **Mutual exclusivity**:
  - A finding that cites both a live test and a dataset takes the strongest support it states, which is the live test.
  - "Exploration" in a slate takes `exploration`.
- **Independence**: all three facets vary across one another in the build sample. For example, `evaluation`
  items include all three uses and five of the evidence values.
- **Counts**: no facet has more than ten values, so test T6 is met.

## Stage 2 (elearning): owner and cadence

Two sorting questions for elearning decisions, rules and behaviours, where the engine meets the `learning` domain
(scope CQ14 and CQ15). Status: in use since 2026-12-07 (subject to Jonathan's veto); `cadence` is the weaker (κ 0.74 on quoted items). They come from recommending-research's ownership table
(`design/flashtap-next-activity.md`, who owns what) and the two-speed design (`design/engine.md` D24, Jonathan's
overnight and query-time split, 2026-11-30). Set A still sorts every source and finding; these sort only the
elearning use's decisions.

### Whose call (`owner`)

- **Question**: whose call is it?
- **Principle**: who or what makes the call the item describes, at the moment it is made.
- **Values**: `curriculum-call`, `recommender-call`, `learner-call`, `grown-up-call`, `fixed-safeguard`
- **Value notes** (drafting count in [round 1](./rounds/stage2-round-1/) brackets):
  - `curriculum-call` (8): what is allowed, mastery, difficulty, worth, the skill zone.
  - `recommender-call` (9): which allowed activity, predictions, exploration, the random share, logging.
  - `learner-call` (6): what the child does at the moment: pick, refuse, stop, rate.
  - `grown-up-call` (7): a parent's or teacher's setting or override.
  - `fixed-safeguard` (7): a rule written in advance that no model or person changes while the app runs.

### When it changes (`cadence`)

- **Question**: when does it change?
- **Principle**: when what the item describes next changes. A rule by when the rule changes, not each time it fires.
- **Values**: `per-answer`, `per-session`, `overnight`, `on-review`
- **Value notes**:
  - `per-answer` (16): worked out again during a session.
  - `per-session` (6): set at a session's start or end and held through it.
  - `overnight` (5): changed by the nightly job.
  - `on-review` (10): changed only by a reviewed design change.

### Checks

- **Independence**: `owner` and `cadence` are correlated, but they are not the same question. A fixed safeguard
  is always `on-review`, but the curriculum's and the recommender's calls each take three or four cadences.
- **Counts**: five and four values, so T6 is met.

## Stage 3 (media): grain and surface

Two sorting questions for the video and audiobook uses (scope CQ21 and CQ22). Status: in use since 2026-12-14 (subject to Jonathan's veto); the OpenAI rater was reached through OpenCode Go, as Codex was over its usage limit. They come from the framework's catalogue identity (§10.3: work, edition, recording, narrator) and its surface table (§10.2: homepage, up next, detail, channel, theme, search, continue). Set A still sorts every source and finding; these sort only media decisions and facts.

### What level of thing (`grain`)

- **Question**: what level of thing does it name?
- **Principle**: the level of the thing the item is about, first named when it names several.
- **Values**: `creator`, `media-work`, `work-version`, `work-collection`, `work-part`
- **Value notes**:
  - `creator`: a channel, author, narrator, publisher or studio.
  - `media-work`: one film, book or video as a made thing, whichever version of it is shown.
  - `work-version`: an edition, recording, translation, abridgement or cut of a work.
  - `work-collection`: a series, season, playlist, theme or group of works.
  - `work-part`: a chapter, scene, segment or clip inside one work.

### Where it is offered (`surface`)

- **Question**: where is it offered?
- **Principle**: the one screen the item is about; `every-surface` when it holds for all of them or none in particular.
- **Values**: `home-page`, `up-next`, `related-list`, `creator-page`, `theme-page`, `search-results`, `continue-list`, `every-surface`
- **Value notes**: the first seven are the framework's surfaces (§10.2); a rule about all of them, or a fact with no screen, is `every-surface`.

### Checks

- **Independence**: the two facets vary apart: a rule about a creator can hold on every surface, and a surface can offer any grain.
- **Counts**: five and eight values, so T6 is met.

## Set B: set A plus `stance`

Set B adds a fourth facet, `stance` (`finding`, `decision`, `experiment`, `correction`, `open`), to say what an
item does.

- **For**: it answers "every correction to the framework" or "every open question about slates" directly.
- **Against**: the heading an item sits under already says this (Evidence, For us, Corrections, Open), so a
  script can settle it and raters add nothing. It also needs an extra value for sources.

## Set C: area as framework sections

Set C replaces `area` with the framework chapter the item bears on (§4 data model through §13 evaluation).

- **For**: an item is placed straight against Jonathan's document.
- **Against**: it ties the taxonomy to framework v0.1, which our design already reorders. Several chapters hold
  two or more areas: §9 holds cold start, adaptation, exploration and policy control. A change to the framework
  would mean sorting every item again.

## Recommendation

Set A. Each facet answers a competency question (1: `area`, 2: `evidence`, 3: `use`), every value occurred in
the build sample, and none needs more than ten values. Set B's `stance` is better as a field `sample.py` fills
in from the heading. Set C's mapping to the framework is better kept as a note on each `area` value.
