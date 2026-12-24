# Recommending taxonomy: glossary

**In one line**: one entry per concept in recommending-research, with the word to use, the other words people
use for it, a definition, an example and a near miss.

**Status**: stage 1 in use since 2026-11-30, when Jonathan chose to adopt it. All 61 stage 1 entries are `approved`. Stage 3 (media, 25 entries) was approved on 2026-12-14 (rounds [stage 3-1](./rounds/stage3-round-1/results.md) and [3-2](./rounds/stage3-round-2/results.md); subject to Jonathan's veto). Stage 2 (elearning, 25 entries) was approved on 2026-12-07 (rounds [stage 2-2](./rounds/stage2-round-2/results.md) and [2-3](./rounds/stage2-round-3/results.md); subject to Jonathan's veto). 12 labels were relabelled after the name tests (rounds [1](./rounds/round-1/name-test/results.md) and [2](./rounds/round-2/name-test/results.md); 15 relabelled, 3 reverted; IDs kept). "value", "model", "state" and "domain" alone get no entry (homonyms 1-3, 7): use the labelled sense. Field rules: [`design/spec.md` §4](../../design/spec.md#4-glossarymd). Counts: `grep -ioE` over recommending-research's `*.md` at `b153f23` (uses / files). Examples link to recommending-research (private) at `1b3f3bd`.

## Label choices for Jonathan's veto (J8)

1. **`catalogue item`**, not "item": `learning:item` is a scored question, and Flashtap uses both.
2. **`person`**, not "user" or the framework's "Subject": "subject" is `learning:subject` (maths, literacy), and
   "user" is also the developer reading the code.
3. **`preference reading`** (was `evidence record`), not "evidence": the repo's evidence rules use "evidence" for
   research support, and in round 1's name test one reader still took "evidence record" that way. `evidence weight`
   was tried for `confidence weight` and reverted after round 2, when both readers took it for research evidence or a model's certainty.
4. **`person's choice`** (was `choice`) for a person's act and `single pick` (was `select mode`) for the engine's; "selection" alone is left
   to the `area` value.
5. **`desirability weight`** for lambda, keeping "lambda" as an alias, so the docs can say what it weighs.
6. **`any use`** (was `any`) is not a catch-all: it is used only when the item would change the engine the same way for every use.
7. **`signals`, `values` and `records`** are flagged by T3 as plurals; each names an area, as `learning`'s `maths` does, and the singular would mislead ("value" is homonym 1).

## Area values (`area`)

### signals (`signals`)

- **Definition**: Signals is an area of the engine that covers what observations mean as evidence of preference.
- **Scope**: Includes implicit and explicit feedback, exposure and examination, duration and completion, position and autoplay effects, and evidence weights. Excludes the models that predict outcomes from that evidence (`prediction`).
- **Aliases**: evidence interpretation
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), implicit signals and their biases (Q2).
- **Near miss**: A click model fitted to correct position bias in ranking: it is about what a click means, so `signals`, even though it is a model.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: implicit feedback 29 / 17; position bias 17 / 8; agenda Q2
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (step 5). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### representation (`representation`)

- **Definition**: Representation is an area of the engine that covers how items and people are described for retrieval and prediction.
- **Scope**: Includes text and multimodal embeddings, entities, external item-item graphs, LLM-written profiles, content codes and nearest-neighbour indexes. Excludes the outcome models that use these features (`prediction`).
- **Aliases**: item representation, enrichment
- **Example**: [rec-item-representation.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-item-representation.md), item representation without tagging (Q4).
- **Near miss**: A user's interest clusters used as a ranking feature: about describing the person, so `representation`; a model fitted on them is `prediction`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: embedding 212 / 38; entity 105 / 24; agenda Q4
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### prediction (`prediction`)

- **Definition**: Prediction is an area of the engine that covers models of what will happen if an activity is offered.
- **Scope**: Includes acceptance, engagement, fulfilment, return and learning outcomes, delayed outcomes, the model ladder and the baselines a model must beat. Includes a ranker's learned scoring model and its features. Excludes how predictions are combined into a choice (`selection`).
- **Aliases**: outcome prediction
- **Example**: [rec-outcomes.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-outcomes.md), multiple and delayed outcomes (Q5).
- **Near miss**: Calibrating an outcome model: `prediction`. Calibrating a slate to a person's mix of interests: `selection`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: outcome model 21 / 15; baseline 228 / 67; agenda Q3, Q5
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (step 5). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### selection (`selection`)

- **Definition**: Selection is an area of the engine that covers choosing what to offer now from the eligible candidates.
- **Scope**: Includes the scoring rule, ranking, slates and choice models, diversity and calibration of a slate, and page composition. Excludes the outcome models a ranker scores with, and their features (`prediction`); choices made for their effect on later state (`planning`); and choices made to learn (`exploration`).
- **Aliases**: policy scoring
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), building a slate (Q8).
- **Near miss**: Enumerating every three-game slate to find the best: `selection`. Choosing an easy game now so the next target is more likely to succeed: `planning`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: ranking 195 / 62; slate 314 / 59; diversity 139 / 28; agenda Q1, Q8
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### planning (`planning`)

- **Definition**: Planning is an area of the engine that covers choosing with an activity's effect on the person's next state in view.
- **Scope**: Includes instrumental value, reward shaping, lookahead and rollout, sequence mode and reinforcement learning. Excludes one-step choices whose value is immediate (`selection`).
- **Aliases**: sequencing, trajectory optimisation
- **Example**: [rec-instrumental-value.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-instrumental-value.md), instrumental value and planning beyond the next item (Q10).
- **Near miss**: A contextual bandit: its actions do not change the next state, so it is `exploration` or `selection`, not `planning`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: instrumental value 14 / 9; lookahead or rollout 33 / 8; reinforcement learning 22 / 14; agenda Q10
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### exploration (`exploration`)

- **Definition**: Exploration is an area of the engine that covers offering uncertain candidates in order to learn about them.
- **Scope**: Includes epsilon-greedy, UCB and Thompson sampling, shared-feature bandits, the eligible set that bounds exploration and the propensities an explorer produces. Excludes the uniform random slice kept for measuring (`evaluation`).
- **Aliases**: bandits
- **Example**: [rec-exploration.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-exploration.md), exploration (Q6).
- **Near miss**: Novelty and serendipity in a slate: about what a person finds new, so `selection`; exploration is about what the engine does not yet know.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: exploration 124 / 40; Thompson 100 / 25; bandit 377 / 48; agenda Q6
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### values (`values`)

- **Definition**: Values is an area of the engine that covers what the application wants beyond predicted engagement, and how it is traded against engagement.
- **Scope**: Includes desirability providers, lambda, guardrails, editorial and rater input, and predicted satisfaction surveys. Excludes the law and safeguards that bind the engine (`governance`).
- **Aliases**: objectives, value layer
- **Example**: [rec-values-desirability.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-values-desirability.md), values beyond engagement (Q9).
- **Near miss**: A hard rule that blocks unsuitable items for a child profile: a rule that binds, so `governance`; a weight that promotes worthwhile items is `values`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: desirability 140 / 33; guardrail 25 / 10; lambda 101 / 16; agenda Q9
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the engine that covers telling whether a model or policy works.
- **Scope**: Includes offline protocol and metrics, off-policy estimators, the uniform random slice, online and single-case designs, and simulators. Excludes the records evaluation reads (`records`).
- **Aliases**: assessment of policies
- **Example**: [rec-evaluation.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-evaluation.md), evaluating with tens of users (Q13).
- **Near miss**: Logging propensities: needed for evaluation but it is about what is recorded, so `records`; the estimator that uses them is `evaluation`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: off-policy 81 / 27; replay 104 / 28; simulator 58 / 25; agenda Q7, Q13
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### records (`records`)

- **Definition**: Records is an area of the engine that covers what is logged and in what format, and the datasets that hold such logs.
- **Scope**: Includes decision, exposure and observation records, event and catalogue standards (xAPI, Caliper, CASE, Schema.org), and public interaction datasets. Excludes what the logged signals mean (`signals`).
- **Aliases**: logging, data model
- **Example**: [rec-standards.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-standards.md), event and content standards (Q12).
- **Near miss**: A dataset's random exposures used to test an estimator: the result is `evaluation`; the dataset itself is `records`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: propensity 146 / 41; xAPI 230 / 13; dataset 390 / 66; agenda Q12
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### governance (`governance`)

- **Definition**: Governance is an area of the engine that covers law, safeguards and privacy that bind what it may do.
- **Scope**: Includes the ICO Children's code, profiling switches, data minimisation, retention and rules against features that make stopping hard. Excludes values the application chooses to promote (`values`).
- **Aliases**: safeguards, compliance
- **Example**: [rec-children-safeguards.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-children-safeguards.md), what binds a recommender used by children in the UK (Q14).
- **Near miss**: A rest option that is always eligible: a safeguard, so `governance`, even though it is also a candidate in `selection`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: Children's code or ICO 36 / 12; privacy 25 / 10; minimisation 22 / 13; agenda Q14
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "governance" after the round 1 name test: OpenAI took it for the rules that set the engine's goals; `learning` made the same relabel. 2026-11-30 reverted to "governance" after the round 2 name test: "compliance" missed with OpenAI in round 2 (read as following a recommendation), the same one-reader miss as "governance" in round 1, so the established word is kept. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).


## Use values (`use`)

### elearning (`elearning`)

- **Definition**: Elearning is a use of the engine: choosing a learner's next activity, Flashtap first, and later which learning videos or books to offer.
- **Scope**: Includes anything that would change Flashtap's choice of round, game, review or rest. Excludes the curriculum and learner models, which belong to the `learning` domain.
- **Aliases**: learning, education
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/flashtap-next-activity.md), choosing Flashtap's next activity.
- **Near miss**: A bandit tutor study with undergraduates: still `elearning`, because acting on it changes how a learner's next activity is chosen.
- **Kind**: role
- **Facet**: `use`
- **Status**: approved
- **Warrant**: elearning 35 / 13; Flashtap 255 / 103
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### media use (`media`)

- **Definition**: Media use is a use of the engine: the video and audiobook libraries.
- **Scope**: Includes rows, autoplay, resumption, watch time and listening time, and catalogue enrichment for films, series and books. Excludes the engine's general machinery when nothing in the item is specific to media (`any`), including model comparisons and baselines run on a film, book or video dataset whose claim is about models in general.
- **Aliases**: media, video, audiobooks
- **Example**: [rec-item-representation.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-item-representation.md), item representation without tagging (Q4).
- **Near miss**: A finding from YouTube about off-policy correction that the engine would use everywhere: `any`, though the evidence is from video.
- **Kind**: role
- **Facet**: `use`
- **Status**: approved
- **Warrant**: video 266 / 71; audiobook 166 / 47
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "media" after the round 1 name test: Gemini read it as the audio and video files. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### any use (`any`)

- **Definition**: Any use is a use value for an item that applies to the engine whatever the use.
- **Scope**: Used only when acting on the item would change the engine in the same way for elearning and media. Not a catch-all for items whose use is unclear: those go to the facet's Unsorted list.
- **Aliases**: any, general, all uses
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), the decision engine.
- **Near miss**: A finding from a news-click dataset: the evidence is from one platform, but if the item's claim is about the engine in general it is `any`.
- **Kind**: role
- **Facet**: `use`
- **Status**: approved
- **Warrant**: the engine 0 (no single word; scope CQ3)
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "any" after the round 1 name test: both read it as a general wildcard, not a use. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).


## Evidence values (`evidence`)

### live test (`live-test`)

- **Definition**: Live test is an evidence kind from an online experiment on a production platform.
- **Scope**: Includes A/B tests and deployment buckets. The result is the authors' claim for their platform, population and metric. Excludes offline analyses of that platform's logs (`offline-data`).
- **Aliases**: online A/B, industrial result
- **Example**: [papers/zhao-2019-youtube-multitask/](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/papers/zhao-2019-youtube-multitask/), YouTube's live multitask test.
- **Near miss**: Netflix's offline replay on its own logs: not a live test.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: live A/B or A/B test 61 / 25
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 scope note (step 5). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### offline data (`offline-data`)

- **Definition**: Offline data is an evidence kind from offline results on logged or benchmark data, public or private.
- **Scope**: Includes MovieLens, KuaiRand, MIND, Goodreads and UCI tasks, reproductions on them, and offline analyses of a platform's own logs (Bing cursor logs, Netflix replay). Excludes a live experiment on the platform (`live-test`).
- **Aliases**: offline benchmark, public data, log analysis
- **Example**: [papers/dacrema-2019-progress/](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/papers/dacrema-2019-progress/), the reproducibility study.
- **Near miss**: A simulator built from a public dataset's statistics: `simulation`.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: public dataset 14 / 12; dataset 390 / 66; step 5 (`t11`)
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### small study (`small-study`)

- **Definition**: Small study is an evidence kind from real people in a classroom, lab or small user study.
- **Scope**: Includes tutoring and bandit studies with tens to hundreds of learners and user studies with a handful of people. Excludes surveys of many studies, which take the method of the studies they report.
- **Aliases**: classroom study, user study
- **Example**: [papers/clement-2015-bandits-its/](https://github.com/jburnhams/learning-research/tree/main/papers/clement-2015-bandits-its), bandit tutors with about 400 pupils (in learning-research).
- **Near miss**: A live test with millions of users: `live-test`. An offline replay of a classroom study's own logs: still `small-study`, because the people are the study's (round 1, `r34`).
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: classroom, pupils or students 57 / 23
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### simulation (`simulation`)

- **Definition**: Simulation is an evidence kind from a simulator only.
- **Scope**: Includes RecSim studies, synthetic users and our planned `flashtap engine simulate` runs once reported. Excludes proofs (`theory`).
- **Aliases**: synthetic study
- **Example**: [papers/ie-2019-recsim/](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/papers/ie-2019-recsim/), RecSim.
- **Near miss**: A bound proved for an algorithm and then illustrated with a small simulation: the item's main support is `theory`.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: simulation 61 / 27; simulator 58 / 25
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### formal argument (`theory`)

- **Definition**: Formal argument is an evidence kind from a proof, derivation or textbook argument.
- **Scope**: Includes regret bounds, unbiasedness proofs, reward-shaping theorems and textbook definitions. Excludes descriptions without an argument (`account`).
- **Aliases**: theory, proof, analysis
- **Example**: [papers/ng-1999-reward-shaping/](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/papers/ng-1999-reward-shaping/), potential-based shaping.
- **Near miss**: A tutorial that only describes an algorithm, or a scoring formula stated without a derivation: `account` (round 1, `r22`).
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: theory, theorem or proof 81 / 30
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "theory" after the round 1 name test: Gemini read it as a conceptual framework. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### descriptive account (`account`)

- **Definition**: Descriptive account is an evidence kind for a description, specification or position with no data.
- **Scope**: Includes standards, engineering blog posts without numbers, library READMEs, position essays, and a finding that states how a method or formula works without a proof or data. Excludes our own proposals (`proposal`), and a review that reports its studies' numbers, which takes the kind of those numbers.
- **Aliases**: account, description, position
- **Example**: [specs/caliper/](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/specs/caliper/), the Caliper specification.
- **Near miss**: An engineering post that reports a live result: `live-test`.
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: none counted (the word is ours; scope CQ2)
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "account" after the round 1 name test: both readers took "account" for a user account. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### our proposal (`proposal`)

- **Definition**: Our proposal is an evidence kind for our own decision, experiment or open question, with no evidence of its own yet.
- **Scope**: Includes For us items, design decisions, planned experiments and Open items in recommending-research, and our corrections to the framework, including corrections of a source's authors, licence or contents. Excludes a finding or correction that states a result read in a source, which takes that source's method.
- **Aliases**: proposal, design decision
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), the engine design.
- **Near miss**: A correction that quotes a source's measured result: the result's method (for example `offline-data`), not `proposal`. A correction of a source's authors: `proposal` (round 1, `r37`).
- **Kind**: property
- **Facet**: `evidence`
- **Status**: approved
- **Warrant**: proposal 15 / 8; the repo's For us and Open headings
- **History**: 2026-11-30 added (facet set A chosen by Jonathan). 2026-11-30 relabelled from "proposal" after the round 1 name test: both read it as a candidate the engine proposes. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

## Kernel terms

### catalogue item (`catalogue-item`)

- **Definition**: Catalogue item is a stable piece of content or a template that the engine can offer, before any parameters are set.
- **Scope**: Includes a film, an episode, an audiobook and a Flashtap game template. Excludes one parameterised offer of it (`activity`).
- **Aliases**: item, title, template
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/inputs/framework-v0.1.md), §4.1 Item.
- **Near miss**: `learning:item`, a single scored question a learner answers: a different concept, so this entry is not labelled plain "item".
- **Kind**: thing
- **Status**: approved
- **Warrant**: item 832 / 103 (all senses); harvest set 1, homonym 6
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### activity (`activity`)

- **Definition**: Activity is an offer the engine could make a person now: a catalogue item with its parameters set, or rest.
- **Scope**: Includes a video to play, a Flashtap round at a given difficulty step, a review and the rest or stop option. Bandit papers call it an arm, RL papers an action.
- **Aliases**: arm, action, option
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/flashtap-next-activity.md), the loop, per decision.
- **Near miss**: A catalogue item: the activity is one configured offer of it.
- **Kind**: thing
- **Status**: approved
- **Warrant**: activity 322 / 78; arm 90 / 22; harvest set 1
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### candidate (`candidate`)

- **Definition**: Candidate is an activity in the set the engine scores for one decision.
- **Scope**: Includes activities from retrieval providers and Flashtap's feasible configurations. Excludes activities filtered out before scoring.
- **Aliases**: retrieved item
- **Example**: [rec-architecture.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-architecture.md), providers and ranker.
- **Near miss**: An activity the domain marks ineligible: never a candidate for exploration or fallback.
- **Kind**: thing
- **Broader**: `activity`
- **Status**: approved
- **Warrant**: candidate 174 / 50; harvest set 1
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt). 2026-12-24 redefined: Broader `activity` recorded.

### eligible set (`eligible-set`)

- **Definition**: Eligible set is a set of the candidates that pass every hard rule for one decision, among which the policy and any explorer may choose.
- **Scope**: Includes the domain's eligibility, prerequisites, target difficulty band and safety filters. Caution lives here, not in the explorer.
- **Aliases**: eligible pool, suitable set
- **Example**: [rec-exploration.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-exploration.md), caution lives in the eligible set.
- **Near miss**: The uniform random slice's shortlist: a subset of the eligible set.
- **Kind**: thing
- **Status**: approved
- **Warrant**: eligible set 28 / 16
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### person (`person`)

- **Definition**: Person is an individual profile the engine recommends to.
- **Scope**: Includes an adult viewer or listener and a child learner. Distinct from an account, a household and a device. For a child in Flashtap, the `learning` domain's `learner` names the same individual in its role as a learner.
- **Aliases**: user, subject, profile
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D13 per-person offsets.
- **Near miss**: An account shared by a household: several persons.
- **Kind**: role
- **Status**: approved
- **Warrant**: user 818 / 106; person 225 / 75; subject 39 / 14; harvest set 2, homonym 10
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### desirability (`desirability`)

- **Definition**: Desirability is a worth the application's domain assigns to an activity if it is meaningfully done, supplied to the engine rather than learned by it.
- **Scope**: Includes the curriculum service's learning value and an editor's or rater's quality score. Excludes predicted engagement.
- **Aliases**: D, domain value, benefit (in the framework's sense)
- **Example**: [rec-values-desirability.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-values-desirability.md), desirability is a value made operational.
- **Near miss**: Utility: the policy's combined score, of which desirability is one input.
- **Kind**: property
- **Status**: approved
- **Warrant**: desirability 172 / 35; harvest set 3
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### desirability provider (`desirability-provider`)

- **Definition**: Desirability provider is a component, owned by a domain, that supplies desirability for each activity.
- **Scope**: Includes Flashtap's curriculum service and an editorial or rater rubric for video.
- **Aliases**: domain provider
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D21.
- **Near miss**: An outcome model: predicts, does not value.
- **Kind**: thing
- **Status**: approved
- **Warrant**: desirability provider 10 / 6; curriculum service 67 / 40
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### utility (`utility`)

- **Definition**: Utility is a combined score from the policy for an activity, from which it chooses.
- **Scope**: Includes the framework's R(u, a, c) of §7.2 and any lookahead term added to it.
- **Aliases**: score, policy score, objective
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/flashtap-next-activity.md), score.
- **Near miss**: Reward: what a learning algorithm is trained on, which may be one part of utility.
- **Kind**: property
- **Status**: approved
- **Warrant**: utility 46 / 10; harvest set 3
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### reward (`reward`)

- **Definition**: Reward is a number that a learning algorithm such as a bandit is trained to increase.
- **Scope**: Includes a bandit's reward and an RL reward. Never also the metric that judges the policy (as `voice:reward`).
- **Aliases**: payoff
- **Example**: [rec-outcomes.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-outcomes.md), never make an early proxy the reward.
- **Near miss**: Desirability: supplied worth, which may enter the reward but is not learned from it.
- **Kind**: property
- **Status**: approved
- **Warrant**: reward 280 / 55; `voice:reward`
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### state value (`state-value`)

- **Definition**: State value is an expected future utility from a person's state, V(s), as used in planning.
- **Scope**: Includes the potential Φ(s) of potential-based shaping. Excludes the worth of one activity (`desirability`).
- **Aliases**: V(s), value function, potential
- **Example**: [rec-instrumental-value.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-instrumental-value.md), potential-based term.
- **Near miss**: Values (public-service values): a different sense; see the `values` area.
- **Kind**: property
- **Status**: approved
- **Warrant**: harvest homonym 1
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### desirability weight (`desirability-weight`)

- **Definition**: Desirability weight is a fixed number, lambda, that sets how strongly desirability pulls utility away from predicted engagement.
- **Scope**: Set by the application per surface and changed only by a reviewed decision against guardrails.
- **Aliases**: lambda, bias strength
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D16.
- **Near miss**: A confidence weight: how much one observation counts.
- **Kind**: property
- **Status**: approved
- **Warrant**: lambda 101 / 16
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### guardrail metric (`guardrail`)

- **Definition**: Guardrail metric is a named metric that a change to the policy may not lower by more than a stated amount.
- **Scope**: Includes satisfaction, completion and sessions ended early.
- **Aliases**: guardrail, maximum allowable decrease
- **Example**: [rec-values-desirability.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-values-desirability.md), fix lambda.
- **Near miss**: A hard rule: blocks activities outright rather than limiting a metric.
- **Kind**: thing
- **Status**: approved
- **Warrant**: guardrail 25 / 10
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "guardrail" after the round 1 name test: both took it for a hard rule, the near miss. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### decision (`decision`)

- **Definition**: Decision is an act of the engine choosing what to offer, with its eligible set, scores and propensities.
- **Scope**: Includes a ranked row, a slate and one selected activity. Excludes what was then shown (`exposure`).
- **Aliases**: recommendation
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D1.
- **Near miss**: An exposure: a decision may produce several exposures, or none if nothing renders.
- **Kind**: happening
- **Status**: approved
- **Warrant**: decision 232 / 59; harvest set 4
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### exposure (`exposure`)

- **Definition**: Exposure is an activity rendered to a person, with its slot, position and visibility.
- **Scope**: Includes impressions in a row and tiles on a choice screen. An exposure is not necessarily examined.
- **Aliases**: impression, shown item
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), negatives come only from rendered items.
- **Near miss**: A candidate that was scored but not rendered: no exposure, and no evidence of anything.
- **Kind**: happening
- **Status**: approved
- **Warrant**: exposure or impression 243 / 52
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### examination (`examination`)

- **Definition**: Examination is a sign that a person actually looked at an exposure.
- **Scope**: Includes hover, dwell and visible time. Excludes the choice itself.
- **Aliases**: attention
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), hover.
- **Near miss**: An exposure below the fold: rendered, not examined.
- **Kind**: happening
- **Status**: approved
- **Warrant**: examination 83 / 22
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### person's choice (`choice`)

- **Definition**: Person's choice is a person's act of taking an activity from what was offered, including taking none.
- **Scope**: Includes a tap on a game tile and pressing play. Excludes assigned and autoplayed starts.
- **Aliases**: choice, selection (by a person)
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), choice model with a none option.
- **Near miss**: Single pick: the engine choosing one activity, not the person.
- **Kind**: happening
- **Status**: approved
- **Warrant**: choice 428 / 87; harvest homonym 8
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "choice" after the round 1 name test: Gemini gave the engine's choice as well as the person's, which takes the near miss. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### start mode (`presentation-mode`)

- **Definition**: Start mode is a property of how an activity reached the person: chosen by them, assigned, autoplayed, or mixed.
- **Scope**: Independent of the selection mode (framework §8.2).
- **Aliases**: presentation mode, presentation
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/inputs/framework-v0.1.md), §8.2.
- **Near miss**: Selection mode: how many the engine picks, not how the person came to start.
- **Kind**: property
- **Status**: approved
- **Warrant**: presentation 88 / 30; harvest set 8
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "presentation mode" after the round 1 name test: both read it as the screen layout or selection mode, the near miss. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### raw event (`observation`)

- **Definition**: Raw event is a raw, immutable record of something that happened, as the app logged it.
- **Scope**: Includes play, pause, answer, hint and heartbeat events. Excludes any interpretation of them (`evidence record`).
- **Aliases**: observation, event, signal
- **Example**: [rec-standards.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-standards.md), source of truth.
- **Near miss**: An xAPI statement: one export format for an observation.
- **Kind**: thing
- **Status**: approved
- **Warrant**: observation 75 / 25; harvest set 5
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "observation" after the round 1 name test: Gemini read it as a feature snapshot at a decision. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### preference reading (`evidence-record`)

- **Definition**: Preference reading is a derived, weighted reading by the engine of one episode of observations: a preference sign, a confidence weight, exposure opportunity, intentionality and end reason.
- **Scope**: One per episode, never one per raw event.
- **Aliases**: evidence record, evidence (framework §4.4)
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D7.
- **Near miss**: Research evidence for a claim: the repo's other sense of "evidence", which this label avoids.
- **Kind**: thing
- **Status**: approved
- **Warrant**: evidence 220 / 67 (all senses); harvest homonym 5
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "evidence record" after the round 1 name test: OpenAI read it as research evidence, the near miss; Gemini as a raw log entry. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### outcome (`outcome`)

- **Definition**: Outcome is a registered result of an exposure, with a population, window, units and maturity rule.
- **Scope**: Includes acceptance, fulfilment, return and next-session first-try accuracy. An outcome not yet mature is pending, not negative.
- **Aliases**: result, label
- **Example**: [rec-outcomes.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-outcomes.md), an outcome registry.
- **Near miss**: An observation: raw; an outcome is defined over observations.
- **Kind**: thing
- **Status**: approved
- **Warrant**: outcome 270 / 64
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### engagement (`engagement`)

- **Definition**: Engagement is a person's taking up and continuing an activity, as behaviour shows it.
- **Scope**: Includes starting, watching, listening and choosing to continue. Excludes whether it was worthwhile (`satisfaction`, `desirability`).
- **Aliases**: consumption
- **Example**: [rec-elearning.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-elearning.md), engagement is acceptance and a guardrail.
- **Near miss**: Fulfilment: how far the activity's own target was met.
- **Kind**: property
- **Status**: approved
- **Warrant**: engagement 209 / 47; harvest set 6
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### fulfilment (`fulfilment`)

- **Definition**: Fulfilment is a measure of how far a taken activity met its own target, as the domain defines it.
- **Scope**: Includes finishing a film, finishing a book and meaningful participation in a round. Completion is one measure of it.
- **Aliases**: completion, meaningful participation
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/inputs/framework-v0.1.md), §7.2 F.
- **Near miss**: Engagement: a long session can engage without fulfilling.
- **Kind**: property
- **Status**: approved
- **Warrant**: fulfilment 30 / 10
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### satisfaction (`satisfaction`)

- **Definition**: Satisfaction is an adult's own judgement that time on an activity was worth it.
- **Scope**: Includes "worth your time?" answers and a model that predicts them. Never asked of a child.
- **Aliases**: valued time, worthwhile engagement
- **Example**: [rec-values-desirability.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-values-desirability.md), ask a little, predict the rest.
- **Near miss**: Engagement: behaviour, not a judgement.
- **Kind**: property
- **Status**: approved
- **Warrant**: satisfaction 70 / 21
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### preference (`preference`)

- **Definition**: Preference is a person's tendency to like and choose some activities over others.
- **Scope**: Includes affinity for entities, mechanics and themes. Excludes desirability.
- **Aliases**: affinity, interest, taste
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), preference sign.
- **Near miss**: Confidence weight: how sure we are of a preference, not the preference.
- **Kind**: property
- **Status**: approved
- **Warrant**: preference or affinity 160 / 53; harvest set 7
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### ranking (`ranking`)

- **Definition**: Ranking is a selection mode that orders many activities for a person to browse.
- **Scope**: Includes search results and long rows.
- **Aliases**: rank mode
- **Example**: [rec-architecture.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-architecture.md), ranker.
- **Near miss**: Slate: a small set scored as a whole.
- **Kind**: happening
- **Status**: approved
- **Warrant**: rank 534 / 76; harvest set 8
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### slate (`slate`)

- **Definition**: Slate is a small set of activities shown together for one choice and scored as a whole, with a none option.
- **Scope**: Includes Flashtap's two- or three-game choice screen and a short row.
- **Aliases**: choice set
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), building a slate.
- **Near miss**: A ranking: items scored one by one.
- **Kind**: thing
- **Status**: approved
- **Warrant**: slate 308 / 57
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### single pick (`select-mode`)

- **Definition**: Single pick is a selection mode in which the engine picks one activity to start.
- **Scope**: Includes choosing Flashtap's next round.
- **Aliases**: select mode, single selection
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/flashtap-next-activity.md), select mode.
- **Near miss**: Choice: the person picking, not the engine.
- **Kind**: happening
- **Status**: approved
- **Warrant**: select 33 / 12; harvest homonym 8
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "select mode" after the round 1 name test: OpenAI took it for the person picking, the near miss. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### sequence mode (`sequence-mode`)

- **Definition**: Sequence mode is a selection mode in which the engine scores an activity by what it makes possible next, and replans after each outcome.
- **Scope**: Includes lookahead and potential-based terms.
- **Aliases**: planning mode
- **Example**: [rec-instrumental-value.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-instrumental-value.md), default for select and slate.
- **Near miss**: A playlist: a fixed order, not replanned.
- **Kind**: happening
- **Status**: approved
- **Warrant**: sequence 86 / 33
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### propensity (`propensity`)

- **Definition**: Propensity is a probability with which the policy showed an activity at a decision, logged at that time.
- **Scope**: Includes the inclusion probability of each slot in a slate.
- **Aliases**: logging probability, inclusion probability
- **Example**: [rec-counterfactual-evaluation.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-counterfactual-evaluation.md), log every decision.
- **Near miss**: Confidence weight: about evidence, not about the policy.
- **Kind**: property
- **Status**: approved
- **Warrant**: propensity 146 / 41; harvest set 9
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### confidence weight (`confidence-weight`)

- **Definition**: Confidence weight is a measure of how much one evidence record counts, set by count, duration and context, separate from its sign.
- **Scope**: Includes Hu et al.'s confidence and autoplay discounts.
- **Aliases**: confidence, evidence weight
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), sign and weight.
- **Near miss**: Predictive uncertainty: about a model's estimate, not one record.
- **Kind**: property
- **Status**: approved
- **Warrant**: confidence 79 / 32
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "confidence weight" after the round 1 name test: Gemini took it for certainty in a predicted score, the near miss. 2026-11-30 reverted to "confidence weight" after the round 2 name test: "evidence weight" missed with both readers in round 2 (read as research evidence or a model's certainty); "confidence weight" missed with one in round 1. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### predictive uncertainty (`predictive-uncertainty`)

- **Definition**: Predictive uncertainty is a measure of how unsure a model is of an outcome for a person and activity, as a posterior spread.
- **Scope**: Drives Thompson sampling.
- **Aliases**: uncertainty, posterior variance
- **Example**: [rec-exploration.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-exploration.md), linear Thompson sampling.
- **Near miss**: Propensity: about the logging policy, not the model.
- **Kind**: property
- **Status**: approved
- **Warrant**: uncertain 56 / 15
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### novelty (`novelty`)

- **Definition**: Novelty is a measure of how new an activity is to a person.
- **Scope**: Includes unseen entities and mechanics.
- **Aliases**: newness
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), diversity.
- **Near miss**: Exploration: new to the engine's knowledge, not to the person.
- **Kind**: property
- **Status**: approved
- **Warrant**: novelty 64 / 14; harvest set 10
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### serendipity (`serendipity`)

- **Definition**: Serendipity is a quality of an activity that is both unexpected for a person and liked by them.
- **Scope**: Not a reward term until a proxy has been checked against what people report.
- **Aliases**: pleasant surprise
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), serendipity.
- **Near miss**: Novelty: new but not necessarily liked.
- **Kind**: property
- **Status**: approved
- **Warrant**: serendipity 41 / 11
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt). 2026-12-24 redefined (its Kind is `property`, so it cannot be an activity).

### policy (`policy`)

- **Definition**: Policy is a rule the engine uses for turning candidates, predictions and desirability into a decision.
- **Scope**: Includes the fixed scoring rule, an explorer and a fixed order that uses no predictions. A privacy or editorial policy is a different sense; RL's policy is the same idea in planning.
- **Aliases**: recommendation policy, decision rule
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D16, D17.
- **Near miss**: A policy preset: one named configuration of a policy.
- **Kind**: thing
- **Status**: approved
- **Warrant**: policy 445 / 57; harvest homonym 4
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt). 2026-12-24 redefined, clarified (scope says a fixed order counts, as `fixed-order-fallback` is one).

### behaviour policy (`logging-policy`)

- **Definition**: Behaviour policy is a policy that produced a set of logs, whose propensities an off-policy estimate needs.
- **Scope**: Includes the production policy whose decisions fill the log, including any random slice.
- **Aliases**: logging policy
- **Example**: [rec-counterfactual-evaluation.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-counterfactual-evaluation.md), estimators.
- **Near miss**: The target policy: the one being evaluated from those logs.
- **Kind**: thing
- **Broader**: `policy`
- **Status**: approved
- **Warrant**: logging policy 13 / 5
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "logging policy" after the round 1 name test: Gemini read it as a rule for what to log. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt). 2026-12-24 redefined: Broader `policy` recorded.

### uniform random slice (`uniform-random-slice`)

- **Definition**: Uniform random slice is a fixed share of decisions on which the engine picks uniformly among a safe shortlist of the eligible set, flagged in the log, for measurement only.
- **Scope**: Kept apart from the explorer.
- **Aliases**: random share, random rounds, measurement slice
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/engine.md), D2.
- **Near miss**: Exploration: aims to learn and choose well, not to measure.
- **Kind**: thing
- **Status**: approved
- **Warrant**: random slice or share 31 / 17
- **History**: 2026-11-30 added. 2026-11-30 relabelled from "uniform random slice" after the round 1 name test: Gemini took it for exploration traffic, the near miss. 2026-11-30 reverted to "uniform random slice" after the round 2 name test: "measurement slice" missed with both readers in round 2 (read as a segment for metrics); "uniform random slice" missed with one in round 1. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### prediction calibration (`prediction-calibration`)

- **Definition**: Prediction calibration is an agreement between predicted probabilities and observed frequencies.
- **Scope**: Includes reliability curves and expected calibration error; needed before an outcome enters utility.
- **Aliases**: calibration (of a model)
- **Example**: [rec-small-data-models.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-small-data-models.md), calibrated challengers.
- **Near miss**: Interest calibration: the other sense of calibration.
- **Kind**: property
- **Status**: approved
- **Warrant**: calibration 131 / 33 (both senses); harvest homonym 9
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### interest calibration (`interest-calibration`)

- **Definition**: Interest calibration is a property of recommending in the proportions of a person's interests (Steck 2018).
- **Scope**: Includes Steck's calibrated re-ranking of a row.
- **Aliases**: calibrated recommendations
- **Example**: [rec-slates.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-slates.md), calibration.
- **Near miss**: Prediction calibration.
- **Kind**: property
- **Status**: approved
- **Warrant**: harvest homonym 9
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### implicit feedback (`implicit-feedback`)

- **Definition**: Implicit feedback is a kind of behaviour from which preference is inferred without asking.
- **Scope**: Includes plays, skips, completions and hovers. Feedback to a learner after an answer is `learning`'s sense.
- **Aliases**: implicit signal
- **Example**: [rec-implicit-signals.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-implicit-signals.md), Q2.
- **Near miss**: Explicit feedback: ratings, saves and stated aims.
- **Kind**: thing
- **Status**: approved
- **Warrant**: implicit feedback 29 / 17; harvest homonym 11
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### instrumental value (`instrumental-value`)

- **Definition**: Instrumental value is a worth of an activity through what it makes possible next, not through itself.
- **Scope**: Includes an easy familiar game that raises the chance of success on the next target.
- **Aliases**: future gain, recovery value
- **Example**: [rec-instrumental-value.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/rec-instrumental-value.md), Q10.
- **Near miss**: Desirability: worth of the activity itself.
- **Kind**: property
- **Status**: approved
- **Warrant**: instrumental 23 / 12
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### rest option (`rest-option`)

- **Definition**: Rest option is an activity of stopping or pausing, always in the eligible set for a child and offered neutrally.
- **Scope**: Includes stopping, pausing and asking a grown-up.
- **Aliases**: stop, no action, none
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/1b3f3bd/design/flashtap-next-activity.md), F4.
- **Near miss**: The none option on a slate: the person declines all; rest is offered as an activity.
- **Kind**: thing
- **Broader**: `activity`
- **Status**: approved
- **Warrant**: rest 59 / 28
- **History**: 2026-11-30 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 89%, every value five items after probe rounds 3-4; Jonathan chose to adopt). 2026-12-24 redefined: Broader `activity` recorded.

## Stage 2 (elearning): whose call (`owner`)

### curriculum's call (`curriculum-call`)

- **Definition**: Curriculum's call is a value of whose call for an elearning decision made by the curriculum service from the learner model and the skill graph.
- **Scope**: Includes what is eligible, mastery, desirability, the skill zone, reviews due and steps of difficulty. Excludes which eligible activity is offered (`recommender-call`).
- **Aliases**: curriculum call, curriculum, curriculum side
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), who owns what: the curriculum service row.
- **Near miss**: A target success band: set by the curriculum, though the recommender reads it, so `curriculum-call`.
- **Kind**: role
- **Facet**: `owner`
- **Status**: approved
- **Warrant**: curriculum service 70 / 40
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "curriculum call" after the round 1 name test: Gemini read "curriculum call" as a request sent to the curriculum service. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### recommender's call (`recommender-call`)

- **Definition**: Recommender's call is a value of whose call for an elearning decision made by the recommender's models and policy among activities already eligible.
- **Scope**: Includes predicting willingness and first-try success, the pick, the choice screen's options and order, exploration, the random share and logging. Excludes what may be offered at all (`curriculum-call`).
- **Aliases**: recommender call, recommender, engine side
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), who owns what: the recommender row.
- **Near miss**: A frustration break after three misses whatever the scores say: written in advance, so `fixed-safeguard`.
- **Kind**: role
- **Facet**: `owner`
- **Status**: approved
- **Warrant**: recommender 266 / 72
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "recommender call" after the round 1 name test: Gemini read "recommender call" as a request to the engine. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### learner's call (`learner-call`)

- **Definition**: Learner's call is a value of whose call for an elearning decision the child makes at the moment.
- **Scope**: Includes picking from a choice screen, refusing an offered activity, stopping, taking an offered break and rating a round.
- **Aliases**: learner call, child's call, learner's choice
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), the choice screen and the none option.
- **Near miss**: A grown-up choosing for the child: `grown-up-call`.
- **Kind**: role
- **Facet**: `owner`
- **Status**: approved
- **Warrant**: learner 157 / 45; child 310 / 90
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "learner call" after the round 1 name test: kept in line with the other values of `owner`. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### grown-up's call (`grown-up-call`)

- **Definition**: Grown-up's call is a value of whose call for an elearning decision a parent or teacher makes, through a setting or an override.
- **Scope**: Includes session length, how often a choice is offered, switching adaptive choice off, saying a child can already do a skill, and overriding a chosen round.
- **Aliases**: grown-up call, parent's setting, teacher's override
- **Example**: [learning-research design/flashtap-changes.md](https://github.com/jburnhams/learning-research/blob/main/design/flashtap-changes.md), S3 and S4.
- **Near miss**: A limit no one can change at run time: `fixed-safeguard`.
- **Kind**: role
- **Facet**: `owner`
- **Status**: approved
- **Warrant**: grown-up 4 / 4; setting 67 / 41
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "grown-up call" after the round 1 name test: kept in line with the other values of `owner`. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### fixed safeguard (`fixed-safeguard`)

- **Definition**: Fixed safeguard is a value of whose call for an elearning rule written in advance that no model and no person changes while the engine runs.
- **Scope**: Includes rest always eligible, no autoplay, no reward counting minutes, features never used for a child, and the break after repeated misses. Changed only by a reviewed design change.
- **Aliases**: safeguard, hard rule
- **Example**: [rec-children-safeguards.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/rec-children-safeguards.md), the children's rules.
- **Near miss**: A grown-up's session cap: a setting someone changes, so `grown-up-call`.
- **Kind**: role
- **Facet**: `owner`
- **Status**: approved
- **Warrant**: safeguard 20 / 6
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

## Stage 2 (elearning): when it changes (`cadence`)

### each answer (`per-answer`)

- **Definition**: Each answer is a value of when it changes for something worked out again during a session, after an answer or before each decision.
- **Scope**: Includes mastery estimates, session state, the eligible set, the pick, a child's refusal and an override.
- **Aliases**: per event, per decision, in session
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/engine.md), D24: state changes per event.
- **Near miss**: A model's weights used at each decision but refitted only at night: `overnight`.
- **Kind**: property
- **Facet**: `cadence`
- **Status**: approved
- **Warrant**: per event 6 / 5; per answer 5 / 4
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### each session (`per-session`)

- **Definition**: Each session is a value of when it changes for something set when a session starts or ends and held through that session.
- **Scope**: Includes a grown-up's settings snapshotted at the start, a summary after a session and a refit run at a session's end.
- **Aliases**: per session, session start
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F6.
- **Near miss**: Settings changed overnight by the nightly job: `overnight`.
- **Kind**: property
- **Facet**: `cadence`
- **Status**: approved
- **Warrant**: per session 11 / 10
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### overnight (`overnight`)

- **Definition**: Overnight is a value of when it changes for something changed by the nightly job and held through the next day.
- **Scope**: Includes refitting the outcome models and the preference vector, the Thompson posterior, and replanning the skill zone and desirability.
- **Aliases**: nightly, refit, daily
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/engine.md), D24: parameters change overnight.
- **Near miss**: A refit after each session: `per-session`.
- **Kind**: property
- **Facet**: `cadence`
- **Status**: approved
- **Warrant**: overnight 20 / 5; nightly 3 / 2
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### design change (`on-review`)

- **Definition**: Design change is a value of when it changes for something changed only when a person reviews and changes the design, the code or a rubric.
- **Scope**: Includes safeguards, the desirability weight, the random share's size and evidence-counting rules. A rule is classified by when the rule changes, not by each time it fires.
- **Aliases**: on review, by design, reviewed change
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/engine.md), D16: a change to lambda is a reviewed decision.
- **Near miss**: Thresholds of the in-session move rules, replanned each night: `overnight`.
- **Kind**: property
- **Facet**: `cadence`
- **Status**: approved
- **Warrant**: review 318 / 40 (all senses)
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "on review" after the round 1 name test: Gemini read "on review" as revisiting a skill for spaced review. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

## Stage 2 (elearning) terms

### curriculum service (`curriculum-service`)

- **Definition**: Curriculum service is a part of an elearning system that decides what a learner may do next and how much it is worth, from the learner model and the skill graph.
- **Scope**: Includes eligibility, mastery, desirability and the skill zone. Its words (skill, mastery, learner model) belong to `learning`.
- **Aliases**: curriculum engine, learner side
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), who owns what.
- **Near miss**: Desirability provider: any source of desirability, for media too; the curriculum service is the elearning one.
- **Kind**: thing
- **Status**: approved
- **Warrant**: curriculum service 70 / 40
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### activity generator (`activity-generator`)

- **Definition**: Activity generator is a part of an elearning system that turns templates into concrete, playable activities for one decision.
- **Scope**: Includes setting parameters, steps and seeds; Flashtap's round templates. Excludes deciding which are eligible.
- **Aliases**: generator, round maker
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), who owns what: Flashtap row.
- **Near miss**: `learning:item-template`: the template itself, not what makes activities from it.
- **Kind**: thing
- **Status**: approved
- **Warrant**: generator 24 / 13
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### skill zone (`learning-zone`)

- **Definition**: Skill zone is a part of the skill graph the night's plan opens for a learner: the open skills, their step-up and step-back targets with the rules that open them, and the reviews due.
- **Scope**: Includes ZPDES's zone of proximal development as an expert graph. Its shape changes overnight; moves inside it happen per answer.
- **Aliases**: learning zone, zone, night's plan, ZPD
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F9.
- **Near miss**: Eligible set: the candidates allowed at one decision, drawn from inside the zone.
- **Kind**: thing
- **Status**: approved
- **Warrant**: zone 19 / 5
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 relabelled from "learning zone" after the round 1 name test: both readers took "learning zone" for a band of difficulty, not a set of skills. 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### open skill (`open-skill`)

- **Definition**: Open skill is a skill in a learner's skill zone that is being worked on and not yet independent.
- **Scope**: Includes the one or two per strand the night's plan opens, up to a cap.
- **Aliases**: skill in play, active skill
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F9; learning-research E3.
- **Near miss**: `learning:pacing-gate`: keeps a later band closed; it does not choose which skills are open.
- **Kind**: role
- **Status**: approved
- **Warrant**: open skill 6 / 2
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### move rule (`move-rule`)

- **Definition**: Move rule is a rule fixed in the night's plan that moves a learner up, back or across tracks within a session after their answers.
- **Scope**: Includes "three first-try successes in a row at the top step: step up" and "two misses after the easy step: step back".
- **Aliases**: step-up rule, step-back rule, in-session rule
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F9.
- **Near miss**: `learning:difficulty-step`: a setting of a template, which a move rule may change.
- **Kind**: thing
- **Status**: approved
- **Warrant**: step up 2 / 1; step back 3 / 1
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### willingness (`willingness`)

- **Definition**: Willingness is a property of an offer: the predicted chance that a learner accepts and starts an offered activity now.
- **Scope**: Includes P(accept) for a child. A prediction from behaviour, never a claim about the learner's feelings.
- **Aliases**: P(accept), acceptance chance
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), the loop step 2.
- **Near miss**: `learning:engagement`: what a learner does and feels while learning, not a chance of starting.
- **Kind**: property
- **Status**: approved
- **Warrant**: willingness 29 / 12
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### first-try success (`first-try-success`)

- **Definition**: First-try success is a property of an offer: the predicted chance that a learner's first answer to an offered activity is right.
- **Scope**: Includes P(first-try correct), a separate model from mastery and from willingness.
- **Aliases**: P(first-try correct), success chance
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F2.
- **Near miss**: `learning:mastery-threshold`: the knowledge level at which a skill counts as known, not a chance on one activity.
- **Kind**: property
- **Status**: approved
- **Warrant**: first-try 38 / 24
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### refusal (`refusal`)

- **Definition**: Refusal is a learner's declining of an activity that was offered to them.
- **Scope**: Includes saying no to an assigned round and choosing none on a choice screen. Counts as an outcome of the offer.
- **Aliases**: decline, no, none chosen
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), D1 record with "none".
- **Near miss**: Examination: whether the activity was looked at; a refusal follows an examination.
- **Kind**: happening
- **Status**: approved
- **Warrant**: refus 18 / 8
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### readiness potential (`readiness-potential`)

- **Definition**: Readiness potential is a score the curriculum builds by hand for a learner's state, used to credit an activity for what it does to the next state.
- **Scope**: Includes Φ in the term γE[Φ(s′)] − Φ(s). Built by the domain, not learned.
- **Aliases**: Φ, readiness
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), the loop step 3.
- **Near miss**: State value: the same kind of quantity, but learned from data.
- **Kind**: property
- **Status**: approved
- **Warrant**: readiness 15 / 9; potential 45 / 13
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### recovery activity (`recovery-activity`)

- **Definition**: Recovery activity is an easy, familiar activity offered after misses so that the next target activity is more likely to be played and passed.
- **Scope**: Includes "an easy familiar game after two misses". Credited only through readiness potential, never with its own bonus.
- **Aliases**: recovery round, easy win
- **Example**: [rec-instrumental-value.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/rec-instrumental-value.md).
- **Near miss**: A breather (Flashtap): a round a step easier mixed into any run on a schedule, not after misses.
- **Kind**: role
- **Status**: approved
- **Warrant**: recovery 34 / 10; easy familiar 9 / 5
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### choice screen (`choice-screen`)

- **Definition**: Choice screen is a screen offering a child two or three activities to pick from.
- **Scope**: Includes Flashtap's choice of two. Options differ by mechanic or theme, never by difficulty.
- **Aliases**: choice of two, game choice
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), slate mode.
- **Near miss**: Slate: any set shown together; a choice screen is the elearning one a child picks from.
- **Kind**: thing
- **Status**: approved
- **Warrant**: choice screen 5 / 3
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### fixed-order fallback (`fixed-order-fallback`)

- **Definition**: Fixed-order fallback is a policy that serves the curriculum's fixed order when adaptive choice is switched off, and still makes a valid session.
- **Scope**: Includes learning-research S3's grown-up setting. Uses no profile of the learner.
- **Aliases**: non-profiling fallback, fixed order
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F5.
- **Near miss**: Behaviour policy: whatever policy logged the data, adaptive or not.
- **Kind**: thing
- **Broader**: `policy`
- **Status**: approved
- **Warrant**: fallback 10 / 5; fixed order 4 / 3
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto). 2026-12-24 redefined: Broader `policy` recorded.

### learning progress (`learning-progress`)

- **Definition**: Learning progress is a measure: the change in a learner's success rate on an activity between their earlier and latest attempts.
- **Scope**: Includes ZPDES's reward over a window of d attempts. Zero for an activity mastered or impossible.
- **Aliases**: progress reward, LP
- **Example**: [rec-elearning.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/rec-elearning.md), ZPDES.
- **Near miss**: Learning gain: a difference between tests, not between recent attempts.
- **Kind**: property
- **Status**: approved
- **Warrant**: learning progress 10 / 4
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### next-session check (`next-session-check`)

- **Definition**: Next-session check is a measure of an elearning policy by the learner's first-try accuracy, in the next session, on forms they did not practise.
- **Scope**: Includes learning-research's E8 headline metric. The policy never computes it.
- **Aliases**: next-session first-try accuracy, E8 metric
- **Example**: [design/flashtap-next-activity.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/flashtap-next-activity.md), F1.
- **Near miss**: Reward: what a policy is trained to raise; this judges it from outside.
- **Kind**: thing
- **Status**: approved
- **Warrant**: next-session 37 / 19
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### model snapshot (`model-snapshot`)

- **Definition**: Model snapshot is a versioned set of model parameters and plans written by the nightly job and read at decision time.
- **Scope**: Includes the outcome models, preference vectors, Thompson posterior and the skill zone. Every decision logs its version.
- **Aliases**: snapshot, nightly snapshot
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/engine.md), D24.
- **Near miss**: A session's settings snapshot (Flashtap `Config`): taken at a session's start, not by the nightly job.
- **Kind**: thing
- **Status**: approved
- **Warrant**: snapshot 23 / 7
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

### session state (`session-state`)

- **Definition**: Session state is a record of what has happened so far in the current session, read when each decision is made.
- **Scope**: Includes answers, recent misses and refusals, time in session and what has been shown.
- **Aliases**: in-session state, request-time state
- **Example**: [design/engine.md](https://github.com/jburnhams/recommending-research/blob/682ac3f/design/engine.md), D24.
- **Near miss**: `learning:learner-state`: what the learner knows, kept across sessions.
- **Kind**: property
- **Status**: approved
- **Warrant**: session state 4 / 3
- **History**: 2026-12-07 added (stage 2 started). 2026-12-07 approved (stage 2: rounds 2-3 passed J23, T9 84%; Jonathan can veto).

## Stage 3 (media): what level of thing (`grain`)

### creator (`creator`)

- **Definition**: Creator is a grain value for a person or body that makes works: a channel, an author, a narrator, a publisher or a studio.
- **Scope**: Includes a followed channel, an author's other books and a narrator across many recordings. Excludes what they made (`media-work`).
- **Aliases**: channel, author, narrator, publisher, studio
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Channel and §10.3 narrator.
- **Near miss**: A follow of a creator: the act, not the creator (`follow`).
- **Kind**: thing
- **Facet**: `grain`
- **Status**: approved
- **Warrant**: channel 28 / 11; narrator 24 / 6
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### media work (`media-work`)

- **Definition**: Media work is a grain value for one film, book or video as a made thing, whichever version of it is shown.
- **Scope**: Includes an episode of a series taken alone, a documentary and a novel. Excludes one edition or recording of it (`work-version`) and a set of works (`work-collection`).
- **Aliases**: work, film, book, episode
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.3: a work-level review cannot establish the quality of a narrator.
- **Near miss**: An edition of a book: the same work, a different version.
- **Kind**: thing
- **Facet**: `grain`
- **Status**: approved
- **Warrant**: work 694 / 122 (all senses); audiobook 166 / 47
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### version of a work (`work-version`)

- **Definition**: Version of a work is a grain value for one realisation of a media work: an edition, a recording, a translation, an abridgement or a cut.
- **Scope**: Includes an audiobook recording by one narrator and a director's cut. Excludes the work itself (`media-work`).
- **Aliases**: edition, recording, translation, abridgement, cut
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.3 catalogue identity.
- **Near miss**: A software or model version, which `recommending` writes as a version of a model or policy.
- **Kind**: thing
- **Facet**: `grain`
- **Status**: approved
- **Warrant**: edition 123 / 99; recording 17 / 5
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### work collection (`work-collection`)

- **Definition**: Work collection is a grain value for a set of media works kept together: a series, a season, a playlist, a theme or a group.
- **Scope**: Includes a show's season, an author's series and a theme page's members. Excludes a set of items on a screen (`row`).
- **Aliases**: series, season, playlist, theme, group
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Theme surface.
- **Near miss**: A row: works laid out on a screen, not kept together by the catalogue.
- **Kind**: thing
- **Facet**: `grain`
- **Status**: approved
- **Warrant**: series 39 / 24
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### part of a work (`work-part`)

- **Definition**: Part of a work is a grain value for a stretch inside one work: a chapter, a scene, a segment or a clip.
- **Scope**: Includes a skippable intro and a sponsor segment. Excludes a short work that stands alone (`media-work`).
- **Aliases**: chapter, scene, segment, clip
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2: playback segments can refine topic preferences.
- **Near miss**: An episode of a series: a work of its own.
- **Kind**: thing
- **Facet**: `grain`
- **Status**: approved
- **Warrant**: chapter 25 / 7; segment 19 / 5
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

## Stage 3 (media): where it is offered (`surface`)

### home page (`home-page`)

- **Definition**: Home page is a surface value for the first screen, offering many eligible works from many providers.
- **Scope**: Includes a front page of rows and a grid of the newest.
- **Aliases**: front page, home, browse
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Homepage.
- **Near miss**: Up next: offered beside what is playing.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: home 100 / 40
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### up next (`up-next`)

- **Definition**: Up next is a surface value for the works offered beside or after the one playing.
- **Scope**: Includes series continuation and an exploratory bridge to another work.
- **Aliases**: next up, autoplay queue, what to watch next
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Up next.
- **Near miss**: Related list: offered about the work being looked at, not played.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: up next 9 / 5
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### related list (`related-list`)

- **Definition**: Related list is a surface value for the works offered on a work's detail page, as like it.
- **Scope**: Includes more like this and other versions left out.
- **Aliases**: related, more like this, video detail
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Video detail.
- **Near miss**: Up next: what plays after.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: related 100 / 30
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### creator page (`creator-page`)

- **Definition**: Creator page is a surface value for one creator's own works, filtered strictly to them.
- **Scope**: Includes a channel page and an author's page.
- **Aliases**: channel page, author page
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Channel.
- **Near miss**: Theme page: a subject, not a maker.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: channel page 12 / 6
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### theme page (`theme-page`)

- **Definition**: Theme page is a surface value for works that belong to a subject or group, strictly or with a clearly labelled widening.
- **Scope**: Includes a group of videos and a genre shelf.
- **Aliases**: group page, topic page, genre page
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Theme.
- **Near miss**: Creator page: a maker, not a subject.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: theme 40 / 14
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### search (`search-results`)

- **Definition**: Search is a surface value for works matched to what the person typed, exact matches first.
- **Scope**: Includes a lexical match and a semantic one under a relevance floor.
- **Aliases**: search, query results
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Search.
- **Near miss**: Home page: no query.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: search 120 / 40
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### continue list (`continue-list`)

- **Definition**: Continue list is a surface value for works the person started and has not finished, for picking up where they stopped.
- **Scope**: Includes continue watching and a resume prompt on a book.
- **Aliases**: continue watching, resume list
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Continue.
- **Near miss**: Up next: new works, not unfinished ones.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: continue watching 6 / 4
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### every surface (`every-surface`)

- **Definition**: Every surface is a surface value for something that applies on every screen alike, not to one.
- **Scope**: Used for a rule about all of them: relevance floors, exposure logging, children's safeguards.
- **Aliases**: any surface, all surfaces
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §8.
- **Near miss**: A rule for one surface only.
- **Kind**: role
- **Facet**: `surface`
- **Status**: approved
- **Warrant**: the engine 0 (no single word)
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

## Stage 3 (media) terms

### play (`play`)

- **Definition**: Play is a start of a video or a book and what follows until it stops, with how much of it was seen or heard.
- **Scope**: Includes a video watched to the end, one stopped after a minute and a listening session. Several plays of one work may be one sitting.
- **Aliases**: playback episode, viewing, listen, session of play
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2: a later manual resume yields two correlated playback episodes.
- **Near miss**: Exposure: the work being shown, not played.
- **Kind**: happening
- **Status**: approved
- **Warrant**: play 400 / 80 (all senses); playback 40 / 12
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### resumption (`resumption`)

- **Definition**: Resumption is a play of a work that picks up where an earlier one stopped.
- **Scope**: Includes continuing a book across days and a video resumed from the continue list.
- **Aliases**: resume, picking up
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.3: many separate voluntary resumptions are strong sustained-preference evidence.
- **Near miss**: A repeat play from the start.
- **Kind**: happening
- **Broader**: `play`
- **Status**: approved
- **Warrant**: resum 47 / 14
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto). 2026-12-24 redefined: Broader `play` recorded, wording clarified (genus is the parent's label; "an earlier one" already says it is later).

### series continuation (`series-continuation`)

- **Definition**: Series continuation is a work: the next of a series after the one just finished, offered as what follows.
- **Scope**: Includes the next episode and the next book of a series.
- **Aliases**: next episode, next in series
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Up next.
- **Near miss**: Autoplay: how it starts, not what it is.
- **Kind**: thing
- **Status**: approved
- **Warrant**: series 39 / 24; continuation 30 / 12
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### repeat play (`repeat-play`)

- **Definition**: Repeat play is a play of a work the person has already finished or played before, from the start.
- **Scope**: Includes a child's favourite and a lecture deliberately revisited; not automatically undesirable.
- **Aliases**: rewatch, relisten, replay
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2: rewatching is not automatically undesirable.
- **Near miss**: Resumption: picks up, does not restart.
- **Kind**: happening
- **Broader**: `play`
- **Status**: approved
- **Warrant**: rewatch 6 / 4; repeat 60 / 20
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto). 2026-12-24 redefined: Broader `play` recorded.

### watch time (`watch-time`)

- **Definition**: Watch time is a measure: the elapsed time a person spent watching or listening, which a faster playback speed shortens.
- **Scope**: Includes listening time. Excludes the length of the work and the content covered (`coverage`).
- **Aliases**: listening time, time spent, seconds seen
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.3: listen time and content coverage differ at variable playback speed.
- **Near miss**: Fraction of a work played: the share of the work, which does not change with playback speed.
- **Kind**: property
- **Status**: approved
- **Warrant**: watch time 77 / 18
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### fraction of a work played (`coverage`)

- **Definition**: Fraction of a work played is a measure: the share of a work that was seen or heard, whatever time it took.
- **Scope**: Includes the 90% seen that counts a video as finished.
- **Aliases**: coverage, share seen, progress through
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.3.
- **Near miss**: Watch time: seconds, which a faster playback speed shortens.
- **Kind**: property
- **Status**: approved
- **Warrant**: coverage 30 / 14; completion 62 / 21
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 relabelled from "coverage" after the round 2 name test: Gemini and OpenAI read it as how much of the catalogue the recommendations reach, which is the usual meaning of "coverage" in the field; "share seen" was read as a share of the catalogue shown (or as something shared); "fraction of a work played" was read right by both. 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### skippable segment (`skippable-segment`)

- **Definition**: Skippable segment is a stretch inside a work that a player can skip or mute: an intro, credits, a sponsor read or a preview.
- **Scope**: Includes ones marked by the broadcaster and ones reported by viewers.
- **Aliases**: intro, credits, sponsor segment, preview
- **Example**: [docs/progress.md](https://github.com/jburnhams/tubes/blob/main/docs/progress.md), skipping.
- **Near miss**: A chapter: a stretch the person may want.
- **Kind**: thing
- **Status**: approved
- **Warrant**: segment 19 / 5
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### popularity (`popularity`)

- **Definition**: Popularity is a count: how much other people watched, liked or followed a work.
- **Scope**: Includes views, likes and subscriber counts. It is evidence about other people's responses, not about what the application values.
- **Aliases**: views, likes, trending
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §7.1: popularity is evidence about other people's responses.
- **Near miss**: Desirability: what the application values, set apart from popularity.
- **Kind**: property
- **Status**: approved
- **Warrant**: popularity 95 / 29
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### enrichment tier (`enrichment-tier`)

- **Definition**: Enrichment tier is a level of how much work was spent describing a work: bare metadata, then text embeddings, then a cheap language-model assessment, then transcripts, then scene-level analysis.
- **Scope**: Chosen by likely use and uncertainty, not applied to the whole catalogue alike.
- **Aliases**: enrichment level, tier
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2 Enrichment tiers.
- **Near miss**: Evidence: what a person did, not how well a work is described.
- **Kind**: property
- **Status**: approved
- **Warrant**: enrichment 30 / 8
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### row (`row`)

- **Definition**: Row is a labelled set of works laid out together on a surface, such as a shelf or a carousel.
- **Scope**: Includes a front-page row and a related shelf. Excludes the set the engine chose for it (`slate`).
- **Aliases**: shelf, carousel, strip
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §8.2.
- **Near miss**: Slate: the choice set, scored as a whole; the row is how it is drawn.
- **Kind**: thing
- **Status**: approved
- **Warrant**: row 97 / 47; shelf 14 / 8
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).

### follow (`follow`)

- **Definition**: Follow is an act in which a person asks to keep up with a creator or a series, so that its new works are offered.
- **Scope**: Includes subscribing to a channel. It is a stated interest, not a play.
- **Aliases**: subscribe, subscription
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2.
- **Near miss**: A play: one start, not a standing request.
- **Kind**: happening
- **Status**: approved
- **Warrant**: follow 114 / 39; subscription 34 / 10
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto). 2026-12-24 redefined (`choice` here is taking an activity from what was offered).

### watch history (`watch-history`)

- **Definition**: Watch history is a record imported from elsewhere of which works a person watched and when, without how much of each.
- **Scope**: Includes a downloaded account history. Kept apart from plays recorded here.
- **Aliases**: viewing history, history
- **Example**: [design/inputs/framework-v0.1.md](https://github.com/jburnhams/recommending-research/blob/main/design/inputs/framework-v0.1.md), §10.2.
- **Near miss**: A play: recorded here, with how much was seen.
- **Kind**: thing
- **Status**: approved
- **Warrant**: history 100 / 30
- **History**: 2026-12-14 added (stage 3 started). 2026-12-14 approved (stage 3: rounds 1-2 passed J23 with Claude, Gemini and OpenAI through OpenCode Go, T9 passed; Jonathan can veto).
