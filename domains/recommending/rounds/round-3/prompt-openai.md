# Rater prompt: recommending taxonomy, stage 1, round 3 (probe)

You are classifying 24 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo for one recommendation engine that learns what a person is likely to engage with and steers them towards activities the application values. It has three uses: a video library, an audiobook library (hundreds of thousands of items, tens of users), and elearning, first choosing which activity Flashtap (an app of short learning rounds for young children) shows next. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `reports/`, `specs/` and `repos/` are sources; `rec-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- area: the part of the engine that would change if the item were acted on. A ranker's learned scoring model and its features are `prediction`; combining predictions into an order, a slate or a page is `selection`; choosing for an activity's effect on the person's next state is `planning`; choosing in order to learn about uncertain options is `exploration`; the uniform random slice kept for measuring is `evaluation`; what is logged and in what format, and datasets, are `records`. An Open or "not stored" note takes the area of the question its doc answers.
- use: `elearning` if acting on it changes how a learner's next activity is chosen (Flashtap); `media` if it changes the video or audiobook libraries only; `any` only if it would change the engine the same way for every use. Where the evidence comes from (a video platform, a classroom) does not decide the use. A model comparison or baseline run on a film, book or video dataset whose claim is about models in general is `any`.
- evidence: the strongest support the item itself reports, strongest first in this order: `live-test`, `offline-data`, `small-study`, `simulation`, `theory`, `account`, `proposal`. A source's item takes the source's own method. A topic-doc finding under "Evidence" takes the method of the source it reports. A finding under "For us", "Corrections to the framework" or "Open", and anything from `design/`, is `proposal` (a correction of a source's authors, licence or contents included), unless it quotes a measured result read in a source, then it takes that result's method. A method or formula stated without a proof or data is `account`.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,use,evidence,note
```

## The questions and their values

- **area**: Which part of the engine is it about? Values: `exploration`, `selection`, `planning`, `records`, `evaluation`, `representation`, `signals`, `governance`, `prediction`, `values`
- **use**: Which use does it apply to? Values: `any`, `media`, `elearning`
- **evidence**: What kind of evidence stands behind it? Values: `live-test`, `theory`, `proposal`, `account`, `simulation`, `offline-data`, `small-study`

## Definitions of the values

### planning (`planning`)

- **Definition**: Planning is an area of the engine that covers choosing with an activity's effect on the person's next state in view.
- **Scope**: Includes instrumental value, reward shaping, lookahead and rollout, sequence mode and reinforcement learning. Excludes one-step choices whose value is immediate (`selection`).
- **Aliases**: sequencing, trajectory optimisation
- **Near miss**: A contextual bandit: its actions do not change the next state, so it is `exploration` or `selection`, not `planning`.
- **Kind**: thing
- **Facet**: `area`

### signals (`signals`)

- **Definition**: Signals is an area of the engine that covers what observations mean as evidence of preference.
- **Scope**: Includes implicit and explicit feedback, exposure and examination, duration and completion, position and autoplay effects, and evidence weights. Excludes the models that predict outcomes from that evidence (`prediction`).
- **Aliases**: evidence interpretation
- **Near miss**: A click model fitted to correct position bias in ranking: it is about what a click means, so `signals`, even though it is a model.
- **Kind**: thing
- **Facet**: `area`

### descriptive account (`account`)

- **Definition**: Descriptive account is an evidence kind for a description, specification or position with no data.
- **Scope**: Includes standards, engineering blog posts without numbers, library READMEs, position essays, and a finding that states how a method or formula works without a proof or data. Excludes our own proposals (`proposal`), and a review that reports its studies' numbers, which takes the kind of those numbers.
- **Aliases**: account, description, position
- **Near miss**: An engineering post that reports a live result: `live-test`.
- **Kind**: property
- **Facet**: `evidence`

### any use (`any`)

- **Definition**: Any use is a use value for an item that applies to the engine whatever the use.
- **Scope**: Used only when acting on the item would change the engine in the same way for elearning and media. Not a catch-all for items whose use is unclear: those go to the facet's Unsorted list.
- **Aliases**: any, general, all uses
- **Near miss**: A finding from a news-click dataset: the evidence is from one platform, but if the item's claim is about the engine in general it is `any`.
- **Kind**: role
- **Facet**: `use`

### live test (`live-test`)

- **Definition**: Live test is an evidence kind from an online experiment on a production platform.
- **Scope**: Includes A/B tests and deployment buckets. The result is the authors' claim for their platform, population and metric. Excludes offline analyses of that platform's logs (`offline-data`).
- **Aliases**: online A/B, industrial result
- **Near miss**: Netflix's offline replay on its own logs: not a live test.
- **Kind**: property
- **Facet**: `evidence`

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the engine that covers telling whether a model or policy works.
- **Scope**: Includes offline protocol and metrics, off-policy estimators, the uniform random slice, online and single-case designs, and simulators. Excludes the records evaluation reads (`records`).
- **Aliases**: assessment of policies
- **Near miss**: Logging propensities: needed for evaluation but it is about what is recorded, so `records`; the estimator that uses them is `evaluation`.
- **Kind**: thing
- **Facet**: `area`

### small study (`small-study`)

- **Definition**: Small study is an evidence kind from real people in a classroom, lab or small user study.
- **Scope**: Includes tutoring and bandit studies with tens to hundreds of learners and user studies with a handful of people. Excludes surveys of many studies, which take the method of the studies they report.
- **Aliases**: classroom study, user study
- **Near miss**: A live test with millions of users: `live-test`. An offline replay of a classroom study's own logs: still `small-study`, because the people are the study's (round 1, `r34`).
- **Kind**: property
- **Facet**: `evidence`

### offline data (`offline-data`)

- **Definition**: Offline data is an evidence kind from offline results on logged or benchmark data, public or private.
- **Scope**: Includes MovieLens, KuaiRand, MIND, Goodreads and UCI tasks, reproductions on them, and offline analyses of a platform's own logs (Bing cursor logs, Netflix replay). Excludes a live experiment on the platform (`live-test`).
- **Aliases**: offline benchmark, public data, log analysis
- **Near miss**: A simulator built from a public dataset's statistics: `simulation`.
- **Kind**: property
- **Facet**: `evidence`

### exploration (`exploration`)

- **Definition**: Exploration is an area of the engine that covers offering uncertain candidates in order to learn about them.
- **Scope**: Includes epsilon-greedy, UCB and Thompson sampling, shared-feature bandits, the eligible set that bounds exploration and the propensities an explorer produces. Excludes the uniform random slice kept for measuring (`evaluation`).
- **Aliases**: bandits
- **Near miss**: Novelty and serendipity in a slate: about what a person finds new, so `selection`; exploration is about what the engine does not yet know.
- **Kind**: thing
- **Facet**: `area`

### prediction (`prediction`)

- **Definition**: Prediction is an area of the engine that covers models of what will happen if an activity is offered.
- **Scope**: Includes acceptance, engagement, fulfilment, return and learning outcomes, delayed outcomes, the model ladder and the baselines a model must beat. Includes a ranker's learned scoring model and its features. Excludes how predictions are combined into a choice (`selection`).
- **Aliases**: outcome prediction
- **Near miss**: Calibrating an outcome model: `prediction`. Calibrating a slate to a person's mix of interests: `selection`.
- **Kind**: thing
- **Facet**: `area`

### selection (`selection`)

- **Definition**: Selection is an area of the engine that covers choosing what to offer now from the eligible candidates.
- **Scope**: Includes the scoring rule, ranking, slates and choice models, diversity and calibration of a slate, and page composition. Excludes the outcome models a ranker scores with, and their features (`prediction`); choices made for their effect on later state (`planning`); and choices made to learn (`exploration`).
- **Aliases**: policy scoring
- **Near miss**: Enumerating every three-game slate to find the best: `selection`. Choosing an easy game now so the next target is more likely to succeed: `planning`.
- **Kind**: thing
- **Facet**: `area`

### records (`records`)

- **Definition**: Records is an area of the engine that covers what is logged and in what format, and the datasets that hold such logs.
- **Scope**: Includes decision, exposure and observation records, event and catalogue standards (xAPI, Caliper, CASE, Schema.org), and public interaction datasets. Excludes what the logged signals mean (`signals`).
- **Aliases**: logging, data model
- **Near miss**: A dataset's random exposures used to test an estimator: the result is `evaluation`; the dataset itself is `records`.
- **Kind**: thing
- **Facet**: `area`

### representation (`representation`)

- **Definition**: Representation is an area of the engine that covers how items and people are described for retrieval and prediction.
- **Scope**: Includes text and multimodal embeddings, entities, external item-item graphs, LLM-written profiles, content codes and nearest-neighbour indexes. Excludes the outcome models that use these features (`prediction`).
- **Aliases**: item representation, enrichment
- **Near miss**: A user's interest clusters used as a ranking feature: about describing the person, so `representation`; a model fitted on them is `prediction`.
- **Kind**: thing
- **Facet**: `area`

### values (`values`)

- **Definition**: Values is an area of the engine that covers what the application wants beyond predicted engagement, and how it is traded against engagement.
- **Scope**: Includes desirability providers, lambda, guardrails, editorial and rater input, and predicted satisfaction surveys. Excludes the law and safeguards that bind the engine (`governance`).
- **Aliases**: objectives, value layer
- **Near miss**: A hard rule that blocks unsuitable items for a child profile: a rule that binds, so `governance`; a weight that promotes worthwhile items is `values`.
- **Kind**: thing
- **Facet**: `area`

### formal argument (`theory`)

- **Definition**: Formal argument is an evidence kind from a proof, derivation or textbook argument.
- **Scope**: Includes regret bounds, unbiasedness proofs, reward-shaping theorems and textbook definitions. Excludes descriptions without an argument (`account`).
- **Aliases**: theory, proof, analysis
- **Near miss**: A tutorial that only describes an algorithm, or a scoring formula stated without a derivation: `account` (round 1, `r22`).
- **Kind**: property
- **Facet**: `evidence`

### elearning (`elearning`)

- **Definition**: Elearning is a use of the engine: choosing a learner's next activity, Flashtap first, and later which learning videos or books to offer.
- **Scope**: Includes anything that would change Flashtap's choice of round, game, review or rest. Excludes the curriculum and learner models, which belong to the `learning` domain.
- **Aliases**: learning, education
- **Near miss**: A bandit tutor study with undergraduates: still `elearning`, because acting on it changes how a learner's next activity is chosen.
- **Kind**: role
- **Facet**: `use`

### media use (`media`)

- **Definition**: Media use is a use of the engine: the video and audiobook libraries.
- **Scope**: Includes rows, autoplay, resumption, watch time and listening time, and catalogue enrichment for films, series and books. Excludes the engine's general machinery when nothing in the item is specific to media (`any`), including model comparisons and baselines run on a film, book or video dataset whose claim is about models in general.
- **Aliases**: media, video, audiobooks
- **Near miss**: A finding from YouTube about off-policy correction that the engine would use everywhere: `any`, though the evidence is from video.
- **Kind**: role
- **Facet**: `use`

### simulation (`simulation`)

- **Definition**: Simulation is an evidence kind from a simulator only.
- **Scope**: Includes RecSim studies, synthetic users and our planned `flashtap engine simulate` runs once reported. Excludes proofs (`theory`).
- **Aliases**: synthetic study
- **Near miss**: A bound proved for an algorithm and then illustrated with a small simulation: the item's main support is `theory`.
- **Kind**: property
- **Facet**: `evidence`

### our proposal (`proposal`)

- **Definition**: Our proposal is an evidence kind for our own decision, experiment or open question, with no evidence of its own yet.
- **Scope**: Includes For us items, design decisions, planned experiments and Open items in recommending-research, and our corrections to the framework, including corrections of a source's authors, licence or contents. Excludes a finding or correction that states a result read in a source, which takes that source's method.
- **Aliases**: proposal, design decision
- **Near miss**: A correction that quotes a source's measured result: the result's method (for example `offline-data`), not `proposal`. A correction of a source's authors: `proposal` (round 1, `r37`).
- **Kind**: property
- **Facet**: `evidence`

### governance (`governance`)

- **Definition**: Governance is an area of the engine that covers law, safeguards and privacy that bind what it may do.
- **Scope**: Includes the ICO Children's code, profiling switches, data minimisation, retention and rules against features that make stopping hard. Excludes values the application chooses to promote (`values`).
- **Aliases**: safeguards, compliance
- **Near miss**: A rest option that is always eligible: a safeguard, so `governance`, even though it is also a candidate in `selection`.
- **Kind**: thing
- **Facet**: `area`

## Items

```csv
id,item,from
p01,"[Educational recommenders and the next activity (Q11) / Evidence] On ASSISTments tutoring logs, linear Thompson sampling rewarded by each exercise's BKT skill gain scored 0.198 against 0.172 for plain Thompson sampling.",rec-elearning.md
p02,"[Educational recommenders and the next activity (Q11) / Evidence] With about 400 pupils in 11 schools, ZPDES and RiARiT reached harder money exercises sooner than the expert sequence in one 40-minute session.",rec-elearning.md
p03,"[Off-policy evaluation from logs (Q7) / Evidence] Open Bandit Pipeline implements replay, the direct method, inverse propensity weighting, its self-normalised form and doubly robust estimation, so one set of logs can be used to compare estimators side by side.",rec-counterfactual-evaluation.md
p04,"[The decision engine: our proposal / Two speeds: overnight fitting, fast state at query time] Not now: an intra-day refit of the per-person vector (a few Laplace steps after each session) is the next",design/engine.md
p05,"[The decision engine: our proposal / Two speeds: overnight fitting, fast state at query time] Cold start: a new person is served by the pooled model with their vector at zero, which is already the",design/engine.md
p06,"[Choosing Flashtap's next activity: our proposal / What Flashtap needs before any of this] A nightly job that writes the snapshot of F8, and the snapshot version in every decision record.",design/flashtap-next-activity.md
p07,"[Event and content standards (Q12) / Evidence] Caliper has event types for starting, completing and skipping an assessment item, but none for an offer a recommender made or the probability it was made with, so those would go in its extensions field.",rec-standards.md
p08,"[Educational recommenders and the next activity (Q11) / Evidence] 215 undergraduates practised French verbs at a predicted success rate held at one of five bands between 0.4 and 0.9, or a random mix; the band changed neither how much they learned nor their motivation.",rec-elearning.md
p09,"[Building a slate (Q8) / Evidence] In MMR's pilot, five undergraduates searched with a relevance ranking and with MMR without being told which was which, and four of the five chose MMR for the final task.",rec-slates.md
p10,"[Event and content standards (Q12) / Evidence] xAPI writes each learning experience as a Statement of actor, verb and object, with an optional result and context, sent to a Learning Record Store; verbs and activity types are free IRIs agreed in community profiles.",rec-standards.md
p11,"[The decision engine: our proposal / Two speeds: overnight fitting, fast state at query time] What it buys for evaluation: one policy version per day is a clean unit for the alternating treatments of",design/engine.md
p12,"[The decision engine: our proposal / Two speeds: overnight fitting, fast state at query time] What is stale for up to a day, and the cost: a change of taste within a day reaches the weights only",design/engine.md
p13,"[The decision engine: our proposal / Two speeds: overnight fitting, fast state at query time] Why it fits: Thompson sampling is the explorer that copes with batched updates. In Chapelle and Li's",design/engine.md
p14,"[Implicit signals and their biases (Q2) / Evidence] A cursor logger on a live search engine recorded 7,500,429 cursor events over 366,473 queries in under four weeks, sending a cursor position only after a 40 ms pause.",rec-implicit-signals.md
p15,"[What binds a recommender used by children in the UK (Q14) / Evidence] The ICO's code allows only data for features a child is actively and knowingly using, with separate choices for each (standard 8).",rec-children-safeguards.md
p16,"[Implicit signals and their biases (Q2) / Evidence] Weighting each logged click by the inverse of the chance that its position was looked at gives an unbiased ranking loss, with those chances estimated from a small experiment that swaps results.",rec-implicit-signals.md
p17,"[Choosing Flashtap's next activity: our proposal / Open] The thresholds that open a step up or a step back within a session (F9), and how many open skills per strand:",design/flashtap-next-activity.md
p18,"[Evaluating with tens of users (Q13) / Evidence] MovieLens ml-32m holds 32 million star ratings and 2 million tags by 200,948 users, with genres and film links, and nothing on what anyone was shown or watched.",rec-evaluation.md
p19,"[Implicit signals and their biases (Q2) / Evidence] In an eye-tracking study, 38 people did 32 search tasks each; the cursor sat a median 143 pixels from where they were looking.",rec-implicit-signals.md
p20,"[Off-policy evaluation from logs (Q7) / For us] On 5-10% of decisions, choose uniformly among three to six eligible activities, for measurement only and apart from the explorer.",rec-counterfactual-evaluation.md
p21,"[Educational recommenders and the next activity (Q11) / Evidence] A sequencing policy chosen offline from 11,300 players of a fractions game, then deployed to 2,000 new players, completed about 0.38 more concepts than both random and the designers' order.",rec-elearning.md
p22,"[Off-policy evaluation from logs (Q7) / Evidence] KuaiRand's short-video logs give each recommended video an equal chance of being swapped for one drawn at random from 7,583 videos, which leaves 1,186,059 randomly exposed interactions for 27,285 users, each with 12 feedback signals.",rec-counterfactual-evaluation.md
p23,"[Evaluating with tens of users (Q13) / Evidence] When two conditions were assigned by Thompson sampling instead of uniformly, power at the planned number of students fell from 0.80 to 0.57 for a binary outcome, in simulated experiments.",rec-evaluation.md
p24,"[Multiple and delayed outcomes (Q5) / Evidence] YouTube's watch-next ranker (R03): MMoE with 8 experts +0.45% engagement and +3.07% satisfaction over a smaller 3.7M-multiplication shared-bottom model, where a shared-bottom model of equal cost (6.1M) already gave +0.1% and +1.89%, so the gain at equal cost is about +0.35% and +1.16%; predictions ...",rec-outcomes.md
```
