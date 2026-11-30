# Rater prompt: recommending taxonomy, stage 1, round 2

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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

- **area**: Which part of the engine is it about? Values: `selection`, `signals`, `governance`, `records`, `values`, `planning`, `evaluation`, `exploration`, `prediction`, `representation`
- **use**: Which use does it apply to? Values: `elearning`, `media`, `any`
- **evidence**: What kind of evidence stands behind it? Values: `theory`, `account`, `small-study`, `live-test`, `proposal`, `simulation`, `offline-data`

## Definitions of the values

### records (`records`)

- **Definition**: Records is an area of the engine that covers what is logged and in what format, and the datasets that hold such logs.
- **Scope**: Includes decision, exposure and observation records, event and catalogue standards (xAPI, Caliper, CASE, Schema.org), and public interaction datasets. Excludes what the logged signals mean (`signals`).
- **Aliases**: logging, data model
- **Near miss**: A dataset's random exposures used to test an estimator: the result is `evaluation`; the dataset itself is `records`.
- **Kind**: thing
- **Facet**: `area`

### elearning (`elearning`)

- **Definition**: Elearning is a use of the engine: choosing a learner's next activity, Flashtap first, and later which learning videos or books to offer.
- **Scope**: Includes anything that would change Flashtap's choice of round, game, review or rest. Excludes the curriculum and learner models, which belong to the `learning` domain.
- **Aliases**: learning, education
- **Near miss**: A bandit tutor study with undergraduates: still `elearning`, because acting on it changes how a learner's next activity is chosen.
- **Kind**: role
- **Facet**: `use`

### exploration (`exploration`)

- **Definition**: Exploration is an area of the engine that covers offering uncertain candidates in order to learn about them.
- **Scope**: Includes epsilon-greedy, UCB and Thompson sampling, shared-feature bandits, the eligible set that bounds exploration and the propensities an explorer produces. Excludes the uniform random slice kept for measuring (`evaluation`).
- **Aliases**: bandits
- **Near miss**: Novelty and serendipity in a slate: about what a person finds new, so `selection`; exploration is about what the engine does not yet know.
- **Kind**: thing
- **Facet**: `area`

### any use (`any`)

- **Definition**: Any use is a use value for an item that applies to the engine whatever the use.
- **Scope**: Used only when acting on the item would change the engine in the same way for elearning and media. Not a catch-all for items whose use is unclear: those go to the facet's Unsorted list.
- **Aliases**: any, general, all uses
- **Near miss**: A finding from a news-click dataset: the evidence is from one platform, but if the item's claim is about the engine in general it is `any`.
- **Kind**: role
- **Facet**: `use`

### our proposal (`proposal`)

- **Definition**: Our proposal is an evidence kind for our own decision, experiment or open question, with no evidence of its own yet.
- **Scope**: Includes For us items, design decisions, planned experiments and Open items in recommending-research, and our corrections to the framework, including corrections of a source's authors, licence or contents. Excludes a finding or correction that states a result read in a source, which takes that source's method.
- **Aliases**: proposal, design decision
- **Near miss**: A correction that quotes a source's measured result: the result's method (for example `offline-data`), not `proposal`. A correction of a source's authors: `proposal` (round 1, `r37`).
- **Kind**: property
- **Facet**: `evidence`

### small study (`small-study`)

- **Definition**: Small study is an evidence kind from real people in a classroom, lab or small user study.
- **Scope**: Includes tutoring and bandit studies with tens to hundreds of learners and user studies with a handful of people. Excludes surveys of many studies, which take the method of the studies they report.
- **Aliases**: classroom study, user study
- **Near miss**: A live test with millions of users: `live-test` An offline replay of a classroom study's own logs: still `small-study`, because the people are the study's (round 1, `r34`).
- **Kind**: property
- **Facet**: `evidence`

### live test (`live-test`)

- **Definition**: Live test is an evidence kind from an online experiment on a production platform.
- **Scope**: Includes A/B tests and deployment buckets. The result is the authors' claim for their platform, population and metric. Excludes offline analyses of that platform's logs (`offline-data`).
- **Aliases**: online A/B, industrial result
- **Near miss**: Netflix's offline replay on its own logs: not a live test.
- **Kind**: property
- **Facet**: `evidence`

### formal argument (`theory`)

- **Definition**: Formal argument is an evidence kind from a proof, derivation or textbook argument.
- **Scope**: Includes regret bounds, unbiasedness proofs, reward-shaping theorems and textbook definitions. Excludes descriptions without an argument (`account`).
- **Aliases**: theory, proof, analysis
- **Near miss**: A tutorial that only describes an algorithm, or a scoring formula stated without a derivation: `account` (round 1, `r22`).
- **Kind**: property
- **Facet**: `evidence`

### values (`values`)

- **Definition**: Values is an area of the engine that covers what the application wants beyond predicted engagement, and how it is traded against engagement.
- **Scope**: Includes desirability providers, lambda, guardrails, editorial and rater input, and predicted satisfaction surveys. Excludes the law and safeguards that bind the engine (`governance`).
- **Aliases**: objectives, value layer
- **Near miss**: A hard rule that blocks unsuitable items for a child profile: a rule that binds, so `governance`; a weight that promotes worthwhile items is `values`.
- **Kind**: thing
- **Facet**: `area`

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the engine that covers telling whether a model or policy works.
- **Scope**: Includes offline protocol and metrics, off-policy estimators, the uniform random slice, online and single-case designs, and simulators. Excludes the records evaluation reads (`records`).
- **Aliases**: assessment of policies
- **Near miss**: Logging propensities: needed for evaluation but it is about what is recorded, so `records`; the estimator that uses them is `evaluation`.
- **Kind**: thing
- **Facet**: `area`

### simulation (`simulation`)

- **Definition**: Simulation is an evidence kind from a simulator only.
- **Scope**: Includes RecSim studies, synthetic users and our planned `flashtap engine simulate` runs once reported. Excludes proofs (`theory`).
- **Aliases**: synthetic study
- **Near miss**: A bound proved for an algorithm and then illustrated with a small simulation: the item's main support is `theory`.
- **Kind**: property
- **Facet**: `evidence`

### media use (`media`)

- **Definition**: Media use is a use of the engine: the video and audiobook libraries.
- **Scope**: Includes rows, autoplay, resumption, watch time and listening time, and catalogue enrichment for films, series and books. Excludes the engine's general machinery when nothing in the item is specific to media (`any`), including model comparisons and baselines run on a film, book or video dataset whose claim is about models in general.
- **Aliases**: media, video, audiobooks
- **Near miss**: A finding from YouTube about off-policy correction that the engine would use everywhere: `any`, though the evidence is from video.
- **Kind**: role
- **Facet**: `use`

### planning (`planning`)

- **Definition**: Planning is an area of the engine that covers choosing with an activity's effect on the person's next state in view.
- **Scope**: Includes instrumental value, reward shaping, lookahead and rollout, sequence mode and reinforcement learning. Excludes one-step choices whose value is immediate (`selection`).
- **Aliases**: sequencing, trajectory optimisation
- **Near miss**: A contextual bandit: its actions do not change the next state, so it is `exploration` or `selection`, not `planning`.
- **Kind**: thing
- **Facet**: `area`

### prediction (`prediction`)

- **Definition**: Prediction is an area of the engine that covers models of what will happen if an activity is offered.
- **Scope**: Includes acceptance, engagement, fulfilment, return and learning outcomes, delayed outcomes, the model ladder and the baselines a model must beat. Includes a ranker's learned scoring model and its features. Excludes how predictions are combined into a choice (`selection`).
- **Aliases**: outcome prediction
- **Near miss**: Calibrating an outcome model: `prediction`. Calibrating a slate to a person's mix of interests: `selection`.
- **Kind**: thing
- **Facet**: `area`

### signals (`signals`)

- **Definition**: Signals is an area of the engine that covers what observations mean as evidence of preference.
- **Scope**: Includes implicit and explicit feedback, exposure and examination, duration and completion, position and autoplay effects, and evidence weights. Excludes the models that predict outcomes from that evidence (`prediction`).
- **Aliases**: evidence interpretation
- **Near miss**: A click model fitted to correct position bias in ranking: it is about what a click means, so `signals`, even though it is a model.
- **Kind**: thing
- **Facet**: `area`

### representation (`representation`)

- **Definition**: Representation is an area of the engine that covers how items and people are described for retrieval and prediction.
- **Scope**: Includes text and multimodal embeddings, entities, external item-item graphs, LLM-written profiles, content codes and nearest-neighbour indexes. Excludes the outcome models that use these features (`prediction`).
- **Aliases**: item representation, enrichment
- **Near miss**: A user's interest clusters used as a ranking feature: about describing the person, so `representation`; a model fitted on them is `prediction`.
- **Kind**: thing
- **Facet**: `area`

### compliance (`governance`)

- **Definition**: Compliance is an area of the engine that covers law, safeguards and privacy that bind what it may do.
- **Scope**: Includes the ICO Children's code, profiling switches, data minimisation, retention and rules against features that make stopping hard. Excludes values the application chooses to promote (`values`).
- **Aliases**: governance, safeguards
- **Near miss**: A rest option that is always eligible: a safeguard, so `governance`, even though it is also a candidate in `selection`.
- **Kind**: thing
- **Facet**: `area`

### offline data (`offline-data`)

- **Definition**: Offline data is an evidence kind from offline results on logged or benchmark data, public or private.
- **Scope**: Includes MovieLens, KuaiRand, MIND, Goodreads and UCI tasks, reproductions on them, and offline analyses of a platform's own logs (Bing cursor logs, Netflix replay). Excludes a live experiment on the platform (`live-test`).
- **Aliases**: offline benchmark, public data, log analysis
- **Near miss**: A simulator built from a public dataset's statistics: `simulation`.
- **Kind**: property
- **Facet**: `evidence`

### selection (`selection`)

- **Definition**: Selection is an area of the engine that covers choosing what to offer now from the eligible candidates.
- **Scope**: Includes the scoring rule, ranking, slates and choice models, diversity and calibration of a slate, and page composition. Excludes the outcome models a ranker scores with, and their features (`prediction`); choices made for their effect on later state (`planning`); and choices made to learn (`exploration`).
- **Aliases**: policy scoring
- **Near miss**: Enumerating every three-game slate to find the best: `selection`. Choosing an easy game now so the next target is more likely to succeed: `planning`.
- **Kind**: thing
- **Facet**: `area`

### descriptive account (`account`)

- **Definition**: Descriptive account is an evidence kind for a description, specification or position with no data.
- **Scope**: Includes standards, engineering blog posts without numbers, library READMEs, position essays, and a finding that states how a method or formula works without a proof or data. Excludes our own proposals (`proposal`), and a review that reports its studies' numbers, which takes the kind of those numbers.
- **Aliases**: account, description, position
- **Near miss**: An engineering post that reports a live result: `live-test`.
- **Kind**: property
- **Facet**: `evidence`

## Items

```csv
id,item,from
h01,"[Models for tens of users, and the baselines they must beat (Q3) / Open] SLIM and Burke's hybrid survey are not stored. Leads not yet in the manifest: Rendle, Zhang and Koren 2019 on evaluating baselines; Rendle et al. 2021 revisiting iALS; Ke et al. 2017 (LightGBM); He et al. 2014 (trees feeding a linear model).",rec-small-data-models.md
h02,"[The decision engine: our proposal / Open] No source tests exploration or off-policy evaluation at hundreds of decisions, sets a guardrail's size, or",design/engine.md
h03,"[Models for tens of users, and the baselines they must beat (Q3) / Evidence] Spotify's content-only kNN (mean text embedding of the user's audiobooks) reached MRR 0.202 against 0.218 for its full graph and two-tower model, with 54.7% catalogue coverage against 22.3% (papers/denadai-2024-spotify-audiobooks).",rec-small-data-models.md
h04,"[Instrumental value and planning beyond the next item (Q10) / When planning beyond the next item matters] Against that, Refraction's adaptive policy, chosen offline by weighted importance sampling from uniformly randomised logs, beat both random and the designers' order (p = 0.002 and p < 0.0001), and the designers' order was no better than random (p = 0.389) (papers/mandel-2014-offline-policy-games; 2,000 players, levels completed).",rec-instrumental-value.md
h05,"Exploiting Query Reformulations for Web Search Result Diversification: xQuAD builds a ranking greedily, adding the document that maximises (1 − λ) P(d | q) + λ Σ_aspects P(a | q) P(d | a) Π_{selected} (1 − P(d_j | a)), so each aspect's value falls as it gets covered; with the official TREC sub-topics as aspects it was the only ...",papers/santos-2010-xquad/
h06,[Educational recommenders and the next activity (Q11) / Open] How engagement and learning trade off when they conflict (a liked game with little learning): no source measures it; the slate and guardrail design above is untested.,rec-elearning.md
h07,"[Multiple and delayed outcomes (Q5) / Evidence] McDonald et al. (KDD 2023) model each listener's 60-day daily-activity trace as Gaussian around a show mean, fit the prior and noise covariances from complete traces of 200 older shows (8.77 million traces), and update a show's posterior from partial traces each day.",rec-outcomes.md
h08,[Off-policy evaluation from logs (Q7) / Open] Slate OPE at our scale (Swaminathan et al. 2017; McInerney et al. 2020) is not stored.,rec-counterfactual-evaluation.md
h09,"[Exploration (Q6) / Safety] Caution is a constraint on the eligible set, X_t = {x : E[r | x] ≥ floor}, which costs nothing in the algorithm (papers/russo-2018-ts-tutorial Sec. 6.2).",rec-exploration.md
h10,"Unbiased Offline Evaluation of Contextual-bandit-based News Article Recommendation Algorithms: If the logging policy chose among K arms uniformly at random, replaying the logs and keeping only the events where the evaluated policy picks the logged arm gives an unbiased estimate of that policy's per-decision reward, using about K logged events per retained event; on Yahoo!",papers/li-2011-offline-replay/
h11,"[Architecture: retrieval, ranking and page composition (Q1) / For us] No foundation model, no trained LLM ranker. If an LLM is ever tried, it reorders a candidate list from our retrieval, zero-shot and in batch, with every output checked against the list and the hard constraints (framework §8.3). It is never used for children.",rec-architecture.md
h12,"[Implicit signals and their biases (Q2) / For us] Keep a few explicit signals: saves and follows as their own outcome (Nazari, De Nadai), and an adult's stated aims (Ekstrand).",rec-implicit-signals.md
h13,[What binds a recommender used by children in the UK (Q14) / Open] Changes under the Data (Use and Access) Act 2025 and the DPIA template (Annex D): not read in learning-research's ICO writeup.,rec-children-safeguards.md
h14,"[Event and content standards (Q12) / For us] The framework's Observation, Decision and Exposure (§4.4) stay the source of truth. No standard carries candidate set, slot, position, propensity, random flag, overrides or policy version, which counterfactual evaluation needs from day one.",rec-standards.md
h15,"[Models for tens of users, and the baselines they must beat (Q3) / Open] Whether any ranking above survives at 30 users. The subsampling experiment answers this; no source does.",rec-small-data-models.md
h16,Modeling Task Relationships in Multi-task Learning with Multi-gate Mixture-of-Experts: Replacing a multi-task network's shared bottom with several shared expert networks and one softmax gate per task (MMoE) keeps performance up as two synthetic tasks become less correlated and makes training less sensitive to initialisation; on real data the ...,papers/ma-2018-mmoe/
h17,"[Educational recommenders and the next activity (Q11) / For us] H5: within one family's use, randomise after two misses between an easy familiar activity and the next target activity, and compare success on the following target activity.",rec-elearning.md
h18,"[Values beyond engagement (Q9) / Evidence] BBC (practitioners' essay, no metrics): editors, product and data science work together at every stage; editors rate individual recommendations on a custom scale in an internal tool, iterating ""until the scores reach a certain threshold""; a stress-test list of political, legal and distressing ...",rec-values-desirability.md
h19,[Implicit signals and their biases (Q2) / Evidence] On the same pages 50% of clicks went to the first result while hovers were spread more evenly (papers/huang-2011-cursor).,rec-implicit-signals.md
h20,"[Architecture: retrieval, ranking and page composition (Q1) / For us] Keep the value layer outside the predictor. Desirability comes from the domain provider (framework §3), built from a written rubric and checked against held-back human ratings, as YouTube's is.",rec-architecture.md
h21,"Situation-aware recommender systems: a systematic review and framework for trustworthy recommendations: Of 34 studies (2009-2025) that claim situation awareness, most treat ""situation"" as a label or engineered feature rather than an inferred state, nearly all inject it inside the model, education appears in only two, and evaluation is almost always offline ...",papers/r10-2026-situation-aware-review/
h22,"[Choosing Flashtap's next activity: our proposal / Open] Whether adaptive choice is ""completely intrinsic"" under the ICO Children's code (legal review;",design/flashtap-next-activity.md
h23,"[Off-policy evaluation from logs (Q7) / How many decisions] Yahoo! replay: tens of millions of events (papers/li-2010-linucb, papers/li-2011-offline-replay). Kuaishou: 1,186,059 random exposures across 27,285 users, at least 10 each (papers/gao-2022-kuairand).",rec-counterfactual-evaluation.md
h24,[Multiple and delayed outcomes (Q5) / Open] Whether multi-gate experts help at any scale near ours: MMoE and YouTube's ranker report gains under half a percent of engagement at Google scale only; no source tests them with small data.,rec-outcomes.md
h25,"[Item representation without tagging (Q4) / Open] What multimodal (image, audio, video) representations add over text for our video library. R11, R43 and CLIP (not in the manifest) would inform this; our own tier-4 comparison would answer it.",rec-item-representation.md
h26,[Item representation without tagging (Q4) / Open] The correct Wan and McAuley 2018 paper (monotonic behaviour chains) and Amazon Reviews 2023's licence.,rec-item-representation.md
h27,"GenRec: An LLM-Backed Recommendation Ranker at Netflix: Netflix replaced a mature feature-engineered ranker, on some batch-computed surfaces, with a decoder-only LLM that reads each member's history written out as text and scores the whole catalogue in one forward pass through an item-embedding head; trained on ...",papers/netflix-2026-genrec/
h28,"[Implicit signals and their biases (Q2) / Open] Whether duration bias can be removed for long-form video: R16 and Zhao test short video only, and R16 does not model censoring.",rec-implicit-signals.md
h29,"[Item representation without tagging (Q4) / For us] Entities and outside links: author, narrator, series, channel and work/edition identity resolved with match confidence (framework §10.3). Imported co-reading neighbours are for research only until a source with permissive terms is found.",rec-item-representation.md
h30,"[Educational recommenders and the next activity (Q11) / For us] In flashtap engine simulate, with known simulated learning, compare the current engine, ZPDES, a BKT-gain reward and uniform choice among eligible activities on simulated mastery and on the share of rounds below 60% success. This tests H3 for Flashtap's policy.",rec-elearning.md
h31,"[Architecture: retrieval, ranking and page composition (Q1) / Open] R40 (adaptive systems) is not stored; MediaFM (R43) has no published detail on the workshop page.",rec-architecture.md
h32,"[Implicit signals and their biases (Q2) / For us] On desktop surfaces, add ""unclicked hover by slot"" to the choice model and check whether its sign flips between the first slot and the rest.",rec-implicit-signals.md
h33,"BERT4Rec: Sequential Recommendation with Bidirectional Encoder Representations from Transformer: Training a bidirectional Transformer on users' item sequences by masking random items and predicting them (the Cloze task), then predicting a [mask] appended at the end, beat SASRec and older sequential models on four public datasets by sampled HR, NDCG and MRR, with the largest gains on the dense MovieLens data.",papers/sun-2019-bert4rec/
h34,"[Choosing Flashtap's next activity: our proposal / Baselines it must beat] For the choice screen, ""this child's most-played game"" on first-time choices.",design/flashtap-next-activity.md
h35,[Choosing Flashtap's next activity: our proposal / Open] Oudeyer 2016 and Khanal 2020 are not stored yet (../to-fetch.md). R33 is now read and is a null,design/flashtap-next-activity.md
h36,"[Exploration (Q6) / Which algorithm] LinUCB with features lifted click-through by 12.5% over context-free ε-greedy (Yahoo! Today Module, offline replay on 36 million random-bucket events, deployment bucket); UCB-type methods beat ε-greedy more as data shrank (Fig. 4) (papers/li-2010-linucb).",rec-exploration.md
h37,"[Building a slate (Q8) / For us] Slate value = Σ P(i | slate) × R_i, with R_i the framework's reward if taken (§7.2). The ""none"" weight is what stops the optimiser filling a slate with worthy but unappealing activities.",rec-slates.md
h38,"Self-Attentive Sequential Recommendation (SASRec): A causal (left-to-right) Transformer over a user's last n items, trained to predict each next item, beat Markov-chain, CNN and RNN sequential recommenders on four public datasets by sampled Hit@10 and NDCG@10, and its attention concentrated on the last item or two on sparse data and spread further back on dense data.",papers/kang-2018-sasrec/
h39,"[Architecture: retrieval, ranking and page composition (Q1) / Evidence] YouTube's watch-next ranker learns position bias in a separate shallow tower added to the logit in training and dropped at serving: +0.24% engagement live, against −0.07% for position as an ordinary input feature (YouTube, live A/B) (papers/zhao-2019-youtube-multitask, Table 2).",rec-architecture.md
h40,"[Implicit signals and their biases (Q2) / Evidence] Hu et al. discounted the t-th show after a channel tune by a logistic with a = 2, b = 6, halving weight at the third show and removing 99% by the fifth; a TV left on is their example of noise (papers/hu-2008-implicit-cf). No stored source measures autoplay on a modern player.",rec-implicit-signals.md
h41,"[Evaluating with tens of users (Q13) / Evidence] The WWC standards accept a causal claim about one case if the condition is actively manipulated and the effect is shown at least three times at different points in time: ABAB with four phases of five or more points, a multiple baseline of at least three series, or an alternating treatments design with five repetitions (four with reservations).",rec-evaluation.md
h42,"[Building a slate (Q8) / For us] In flashtap engine simulate, with simulated children choosing by logit with a ""none"" option, compare top-3 by v × Q, greedy with the null item, and exhaustive search: how often they differ and what top-3 loses. Vary the choice model between training and evaluation (RecSim's check).",rec-slates.md
h43,"[Off-policy evaluation from logs (Q7) / Why naive logs mislead] Exposure is a treatment: a naive average over observed ratings ranked the worse of two predictions first; IPS and SNIPS were ""orders-of-magnitude more accurate"" on semi-synthetic MovieLens (papers/schnabel-2016-recs-as-treatments, Fig. 1-2).",rec-counterfactual-evaluation.md
h44,"Advances and Challenges of Multi-task Learning Method in Recommender Systems: A Survey: Multi-task recommenders train one network for several feedback types (click, conversion, dwell, like) to borrow strength from dense tasks for sparse ones, but tasks that conflict or differ in data volume by orders of magnitude cause negative transfer (the ...",papers/r39-2026-multitask-survey/
h45,"[What binds a recommender used by children in the UK (Q14) / Evidence] Sources on this side: the one educational bandit read feeds detected affect, school and gender to its policy (papers/benoit-2026-contextual-ts-education); the serendipity review finds 5.4% of studies address content safety (papers/r28-2026-serendipity-review, abstract).",rec-children-safeguards.md
h46,[Item representation without tagging (Q4) / Evidence] In production: Spotify uses multilingual SBERT vectors of title and description as node features.,rec-item-representation.md
h47,"[Item representation without tagging (Q4) / For us] Search exactly, per eligibility class. Brute-force cosine over each child-safe or channel subset. Switch to HNSW (M = 16, ef raised until recall@100 against exact search is above 0.95) only when the measured p95 exceeds the homepage budget.",rec-item-representation.md
h48,"[Exploration (Q6) / Delay and drift] Drift: condition on the current state or decay evidence towards the prior (γ = 0.01 kept ""reasonable performance"", Sec. 6.3) (papers/russo-2018-ts-tutorial).",rec-exploration.md
h49,"Top-K Off-Policy Correction for a REINFORCE Recommender System: YouTube trained a candidate generator with REINFORCE on logs from many earlier recommenders, estimating their combined choice probabilities with a second softmax head, weighting each example by the ratio of new to estimated logging probability (capped), and ...",papers/chen-2019-topk-reinforce/
h50,[Off-policy evaluation from logs (Q7) / For us] Claims about policies rest on decision-level randomised comparisons (framework §13.4); OPE is the screen that chooses what to randomise.,rec-counterfactual-evaluation.md
```
