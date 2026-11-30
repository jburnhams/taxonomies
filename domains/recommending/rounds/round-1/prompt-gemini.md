# Rater prompt: recommending taxonomy, stage 1, round 1

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo for one recommendation engine that learns what a person is likely to engage with and steers them towards activities the application values. It has three uses: a video library, an audiobook library (hundreds of thousands of items, tens of users), and elearning, first choosing which activity Flashtap (an app of short learning rounds for young children) shows next. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `reports/`, `specs/` and `repos/` are sources; `rec-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- area: the part of the engine that would change if the item were acted on. A ranker's learned scoring model and its features are `prediction`; combining predictions into an order, a slate or a page is `selection`; choosing for an activity's effect on the person's next state is `planning`; choosing in order to learn about uncertain options is `exploration`; the uniform random slice kept for measuring is `evaluation`; what is logged and in what format, and datasets, are `records`. An Open or "not stored" note takes the area of the question its doc answers.
- use: `elearning` if acting on it changes how a learner's next activity is chosen (Flashtap); `media` if it changes the video or audiobook libraries only; `any` only if it would change the engine the same way for every use. Where the evidence comes from (a video platform, a classroom) does not decide the use.
- evidence: the strongest support the item itself reports. A source's item takes the source's own method. A topic-doc finding under "Evidence" takes the method of the source it reports. A finding under "For us", "Corrections to the framework" or "Open", and anything from `design/`, is `proposal`, unless it states a result read in a source, then it takes that source's method.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,use,evidence,note
```

## The questions and their values

- **area**: Which part of the engine is it about? Values: `representation`, `records`, `values`, `exploration`, `signals`, `selection`, `prediction`, `planning`, `governance`, `evaluation`
- **use**: Which use does it apply to? Values: `media`, `any`, `elearning`
- **evidence**: What kind of evidence stands behind it? Values: `offline-data`, `theory`, `simulation`, `account`, `proposal`, `live-test`, `small-study`

## Definitions of the values

### simulation (`simulation`)

- **Definition**: Simulation is an evidence kind from a simulator only.
- **Scope**: Includes RecSim studies, synthetic users and our planned `flashtap engine simulate` runs once reported. Excludes proofs (`theory`).
- **Aliases**: synthetic study
- **Near miss**: A bound proved for an algorithm and then illustrated with a small simulation: the item's main support is `theory`.
- **Kind**: property
- **Facet**: `evidence`

### account (`account`)

- **Definition**: Account is an evidence kind for a description, specification or position with no data.
- **Scope**: Includes standards, engineering blog posts without numbers, library READMEs and position essays. Excludes our own proposals (`proposal`).
- **Aliases**: description, position
- **Near miss**: An engineering post that reports a live result: `live-test`.
- **Kind**: property
- **Facet**: `evidence`

### signals (`signals`)

- **Definition**: Signals is an area of the engine that covers what observations mean as evidence of preference.
- **Scope**: Includes implicit and explicit feedback, exposure and examination, duration and completion, position and autoplay effects, and evidence weights. Excludes the models that predict outcomes from that evidence (`prediction`).
- **Aliases**: evidence interpretation
- **Near miss**: A click model fitted to correct position bias in ranking: it is about what a click means, so `signals`, even though it is a model.
- **Kind**: thing
- **Facet**: `area`

### live test (`live-test`)

- **Definition**: Live test is an evidence kind from an online experiment on a production platform.
- **Scope**: Includes A/B tests and deployment buckets. The result is the authors' claim for their platform, population and metric. Excludes offline analyses of that platform's logs (`offline-data`).
- **Aliases**: online A/B, industrial result
- **Near miss**: Netflix's offline replay on its own logs: not a live test.
- **Kind**: property
- **Facet**: `evidence`

### elearning (`elearning`)

- **Definition**: Elearning is a use of the engine: choosing a learner's next activity, Flashtap first, and later which learning videos or books to offer.
- **Scope**: Includes anything that would change Flashtap's choice of round, game, review or rest. Excludes the curriculum and learner models, which belong to the `learning` domain.
- **Aliases**: learning, education
- **Near miss**: A bandit tutor study with undergraduates: still `elearning`, because acting on it changes how a learner's next activity is chosen.
- **Kind**: role
- **Facet**: `use`

### selection (`selection`)

- **Definition**: Selection is an area of the engine that covers choosing what to offer now from the eligible candidates.
- **Scope**: Includes the scoring rule, ranking, slates and choice models, diversity and calibration of a slate, and page composition. Excludes the outcome models a ranker scores with, and their features (`prediction`); choices made for their effect on later state (`planning`); and choices made to learn (`exploration`).
- **Aliases**: policy scoring
- **Near miss**: Enumerating every three-game slate to find the best: `selection`. Choosing an easy game now so the next target is more likely to succeed: `planning`.
- **Kind**: thing
- **Facet**: `area`

### small study (`small-study`)

- **Definition**: Small study is an evidence kind from real people in a classroom, lab or small user study.
- **Scope**: Includes tutoring and bandit studies with tens to hundreds of learners and user studies with a handful of people. Excludes surveys of many studies, which take the method of the studies they report.
- **Aliases**: classroom study, user study
- **Near miss**: A live test with millions of users: `live-test`.
- **Kind**: property
- **Facet**: `evidence`

### prediction (`prediction`)

- **Definition**: Prediction is an area of the engine that covers models of what will happen if an activity is offered.
- **Scope**: Includes acceptance, engagement, fulfilment, return and learning outcomes, delayed outcomes, the model ladder and the baselines a model must beat. Includes a ranker's learned scoring model and its features. Excludes how predictions are combined into a choice (`selection`).
- **Aliases**: outcome prediction
- **Near miss**: Calibrating an outcome model: `prediction`. Calibrating a slate to a person's mix of interests: `selection`.
- **Kind**: thing
- **Facet**: `area`

### proposal (`proposal`)

- **Definition**: Proposal is an evidence kind for our own decision, experiment or open question, with no evidence of its own yet.
- **Scope**: Includes For us items, design decisions, planned experiments and Open items in recommending-research. Excludes our corrections to a source, which take that source's evidence.
- **Aliases**: our proposal, design decision
- **Near miss**: A correction to the framework read in a source: the evidence is the source's, not `proposal`.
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

### values (`values`)

- **Definition**: Values is an area of the engine that covers what the application wants beyond predicted engagement, and how it is traded against engagement.
- **Scope**: Includes desirability providers, lambda, guardrails, editorial and rater input, and predicted satisfaction surveys. Excludes the law and safeguards that bind the engine (`governance`).
- **Aliases**: objectives, value layer
- **Near miss**: A hard rule that blocks unsuitable items for a child profile: a rule that binds, so `governance`; a weight that promotes worthwhile items is `values`.
- **Kind**: thing
- **Facet**: `area`

### any (`any`)

- **Definition**: Any is a use value for an item that applies to the engine whatever the use.
- **Scope**: Used only when acting on the item would change the engine in the same way for elearning and media. Not a catch-all for items whose use is unclear: those go to the facet's Unsorted list.
- **Aliases**: general, all uses
- **Near miss**: A finding from a news-click dataset: the evidence is from one platform, but if the item's claim is about the engine in general it is `any`.
- **Kind**: role
- **Facet**: `use`

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the engine that covers telling whether a model or policy works.
- **Scope**: Includes offline protocol and metrics, off-policy estimators, the uniform random slice, online and single-case designs, and simulators. Excludes the records evaluation reads (`records`).
- **Aliases**: assessment of policies
- **Near miss**: Logging propensities: needed for evaluation but it is about what is recorded, so `records`; the estimator that uses them is `evaluation`.
- **Kind**: thing
- **Facet**: `area`

### theory (`theory`)

- **Definition**: Theory is an evidence kind from a proof, derivation or textbook argument.
- **Scope**: Includes regret bounds, unbiasedness proofs, reward-shaping theorems and textbook definitions. Excludes descriptions without an argument (`account`).
- **Aliases**: proof, analysis
- **Near miss**: A tutorial that only describes an algorithm: `account`.
- **Kind**: property
- **Facet**: `evidence`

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

### governance (`governance`)

- **Definition**: Governance is an area of the engine that covers law, safeguards and privacy that bind what it may do.
- **Scope**: Includes the ICO Children's code, profiling switches, data minimisation, retention and rules against features that make stopping hard. Excludes values the application chooses to promote (`values`).
- **Aliases**: compliance, safeguards
- **Near miss**: A rest option that is always eligible: a safeguard, so `governance`, even though it is also a candidate in `selection`.
- **Kind**: thing
- **Facet**: `area`

### planning (`planning`)

- **Definition**: Planning is an area of the engine that covers choosing with an activity's effect on the person's next state in view.
- **Scope**: Includes instrumental value, reward shaping, lookahead and rollout, sequence mode and reinforcement learning. Excludes one-step choices whose value is immediate (`selection`).
- **Aliases**: sequencing, trajectory optimisation
- **Near miss**: A contextual bandit: its actions do not change the next state, so it is `exploration` or `selection`, not `planning`.
- **Kind**: thing
- **Facet**: `area`

### media (`media`)

- **Definition**: Media is a use of the engine: the video and audiobook libraries.
- **Scope**: Includes rows, autoplay, resumption, watch time and listening time, and catalogue enrichment for films, series and books. Excludes the engine's general machinery when nothing in the item is specific to media (`any`).
- **Aliases**: video, audiobooks
- **Near miss**: A finding from YouTube about off-policy correction that the engine would use everywhere: `any`, though the evidence is from video.
- **Kind**: role
- **Facet**: `use`

## Items

```csv
id,item,from
r01,"[Item representation without tagging (Q4) / Corrections to the framework] §10.3 and §15.1, R36 ""verify permitted use"": settled. Goodreads is academic-only, with no redistribution or commercial use, so it serves offline research and never production features. The citation's stored file is the wrong paper.",rec-item-representation.md
r02,[Building a slate (Q8) / Evidence] Position: SlateQ's logit has no position term; the top three positions held about 95% of YouTube engagement (Fig. 2 caption).,rec-slates.md
r03,"[Models for tens of users, and the baselines they must beat (Q3) / Evidence] On NCF's benchmark popularity scored 0.4535 against about 0.73 for personalised models (papers/rendle-2020-ncf-vs-mf). For users new to audiobooks, popularity beat Spotify's two-tower model on HR@10 (0.161 against 0.135) (papers/denadai-2024-spotify-audiobooks).",rec-small-data-models.md
r04,"RecSim: a configurable recommender systems simulation platform: A simulator for sequential recommendation in which an author configures user preferences and item familiarity, a user's latent state and how it changes, and the choice model, so RL and slate methods can be tested where real users cannot be.",repos/recsim/
r05,[What binds a recommender used by children in the UK (Q14) / For us] Engagement is never a reason to lengthen a session. The stop or rest activity is always eligible and offered neutrally; no reward term counts minutes; no notification or re-engagement prompt driven by inactivity; no autoplay of the next activity for a child.,rec-children-safeguards.md
r06,"[Architecture: retrieval, ranking and page composition (Q1) / Evidence] YouTube's engagement models sit beside a quality layer: human raters score content against written guidelines, classifiers scale their judgements, and the scores demote content whatever its predicted engagement.",rec-architecture.md
r07,"[Off-policy evaluation from logs (Q7) / Why naive logs mislead] A policy trained on uncorrected logs converges to reward times logging probability, r × β: what the old policy favoured is favoured again (papers/chen-2019-topk-reinforce, simulation Fig. 2).",rec-counterfactual-evaluation.md
r08,"[Evaluating with tens of users (Q13) / For us] On ml-latest-small subsampled to 20 users, compare popularity, item kNN, EASE and LightFM with genres on a temporal split; a different order from the full data measures how unstable model choice is at our size (H1).",rec-evaluation.md
r09,"[Implicit signals and their biases (Q2) / Open] The numeric weight of each signal: §9.3's mapping from early evidence to mature outcomes, which only our logs can fit.",rec-implicit-signals.md
r10,"Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (HSTU): Meta recast ranking and retrieval as next-token prediction over each user's interleaved stream of items and actions, with a new attention block (HSTU) that is cheaper than a Transformer on long sequences; it beat SASRec on public datasets, beat a years-tuned ...",papers/zhai-2024-hstu/
r11,"[Implicit signals and their biases (Q2) / Evidence] BPR trains ""consumed above not consumed"" pairs and drops confidence; on a shop and a Netflix subsample it ranked better than weighted least squares by per-user AUC, but its negatives are uniformly sampled and most were never seen.",rec-implicit-signals.md
r12,"[Off-policy evaluation from logs (Q7) / Learning a policy from logs] CRM adds a variance penalty to clipped IPS and beat plain IPS learning on all four datasets (Table 3); losses must be rescaled to [−1, 0], or a policy that avoids every logged action wins (papers/swaminathan-2015-crm Sec. 4.1).",rec-counterfactual-evaluation.md
r13,[Values beyond engagement (Q9) / Evidence] The situation-aware review (R10) is listed for this question but says nothing about value trade-offs; its trust material maps Wang et al.'s stages (papers/r10-2026-situation-aware-review).,rec-values-desirability.md
r14,"[Event and content standards (Q12) / Open] xAPI Part Two (xAPI-Data.md, held on omarchy) and xAPI 2.0 / IEEE 9274.1.1: needed for result, context and extensions before writing the profile.",rec-standards.md
r15,"Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments: Assigning two conditions by Thompson sampling instead of uniformly at random gave students more of the better condition, but cut statistical power from 0.80 to 0.57 (binary outcome) or 0.49 (normal outcome) at the planned sample size, needed about twice as ...",papers/rafferty-2019-bandit-experiments/
r16,"[Educational recommenders and the next activity (Q11) / For us] Keep a stop or rest arm with its own predicted value (Lan and Baraniuk's ""no action"", framework §7.3).",rec-elearning.md
r17,"[Evaluating with tens of users (Q13) / Evidence] MovieLens has explicit ratings only, no exposures; useful for checking baselines are implemented correctly and for few-user behaviour (ml-latest-small, 610 users, a changing development set) (repos/movielens).",rec-evaluation.md
r18,"[What binds a recommender used by children in the UK (Q14) / For us] Questions go to the grown-up, never the child, and a child's own taps are preference signals only (rec-values-desirability.md).",rec-children-safeguards.md
r19,"[Exploration (Q6) / Which algorithm] Thompson sampling matched the Lai-Robbins regret slope in Bernoulli simulations and had the lowest regret on a simulated display-ads problem (TS 3.72% at posterior scaling 0.5, LinUCB 4.14%, ε-greedy 4.98%, exploit-only 5.00%; Yahoo! ads, simulated clicks, CTR regret) (papers/chapelle-2011-thompson).",rec-exploration.md
r20,"[Building a slate (Q8) / Evidence] Top-k by item score fails: with a ""none"" weight of 1, item a (weight 2, value 0.8) and two copies of b (weight 1, value 1), top-k and greedy reach 0.65 where {b1, b2} is worth 2/3, and top-k's approximation ratio is unbounded (Observation 4).",rec-slates.md
r21,"Serendipity in recommender systems: a systematic review of definitions, methods, evaluation, and ethics in the era of generative AI: Only the abstract is stored: a review of 147 studies (2020-2025), 98 of them algorithmic, that defines serendipity through relevance, novelty and unexpectedness, traces methods from heuristics to LLM-based recommenders (best reported NDCG_seren 0.398), finds ...",papers/r28-2026-serendipity-review/
r22,"[Building a slate (Q8) / Evidence] xQuAD scores each candidate by relevance plus Σ_aspects P(a) × P(d | a) × Π_{chosen} (1 − P(d_j | a)), so an aspect's value falls as it is covered and no item-item similarity is needed.",rec-slates.md
r23,[Building a slate (Q8) / For us] Serendipity is not a reward term until a proxy has been checked against what people report.,rec-slates.md
r24,"[Exploration (Q6) / Corrections to the framework] §9.4 ""compare linear Thompson sampling and LinUCB"": qualify. LinUCB is deterministic and gives no propensities; keep it as an offline comparison only.",rec-exploration.md
r25,"[What binds a recommender used by children in the UK (Q14) / For us] Minimal features. Context limited to what play shows (recent misses, response time, position in session); no affect detection, demographics, location, raw pointer traces or cross-device identity (§5.2, §12.4).",rec-children-safeguards.md
r26,"[Evaluating with tens of users (Q13) / Evidence] BPR's leave-one-random-out split lets a held-out event precede training events, the leakage §13.2 forbids (papers/rendle-2009-bpr).",rec-evaluation.md
r27,"Recommenders With Values: Developing Recommendation Engines in a Public Service Organization: The BBC has no metric for its public-service values, so it puts editors inside the recommender's development: an internal tool in which editors score recommendations, a quality threshold that must hold for n weeks before launch, and business rules that block ...",reports/bbc-2024-recommenders-values/
r28,"[Choosing Flashtap's next activity: our proposal / Experiments, in order] Real use, H5: after two misses, a logged random choice between an easy familiar game and a matched target",design/flashtap-next-activity.md
r29,"[Multiple and delayed outcomes (Q5) / Evidence] Censoring is the other half of delay: a completed short video is a lower bound on interest, and a long item in progress has not yet stopped; a survival-style likelihood handles both (papers/zhao-2024-counterfactual-watch-time; rec-implicit-signals.md).",rec-outcomes.md
r30,"[Multiple and delayed outcomes (Q5) / For us] From audiobook logs, fit daily coverage traces over 60 days and report how many days explain half the variance of completion.",rec-outcomes.md
r31,[What binds a recommender used by children in the UK (Q14) / Evidence] Actions for personalisation: a separate setting for each purpose; a just-in-time explanation with a prompt to ask an adult when profiling is turned on; options for children to tailor personalisation; defaults kept across updates; one profile per user on a shared device (learning-research specs/ico-childrens-code-profiling).,rec-children-safeguards.md
r32,"On YouTube's recommendation system: YouTube's account of the signals its recommender learns from (clicks, then watch time from 2012, then survey-based ""valued watchtime"", predicted for everyone by a model trained on the surveys it does get, plus shares, likes and dislikes, each weighted per ...",reports/youtube-2021-recsys-blog/
r33,"[Values beyond engagement (Q9) / For us] Video library: after a month of ""worth your time?"" answers, compare ranking by predicted valued watch time with ranking by watch time; if they disagree on titles rated worthwhile, the predicted answer is the better G.",rec-values-desirability.md
r34,"[Educational recommenders and the next activity (Q11) / Evidence] Lan and Baraniuk 2016: A-CLUB, context from an IRT-like knowledge estimate, reward the next assessment's credit; with 39 physics students and two uniformly randomised actions, replay gave about 10% over random (3.89 against 3.77 for LinUCB, out of 5, on about 8 test students) (papers/lan-2016-contextual-bandits-learning).",rec-elearning.md
r35,"[Models for tens of users, and the baselines they must beat (Q3) / Evidence] Sequence models gain most on dense data. On sparse Amazon Beauty, non-neural methods were second best behind SASRec, and popularity (Hit@10 0.4003) beat BPR (0.3775) (papers/kang-2018-sasrec). BERT4Rec's gains were largest on MovieLens, with 163.5 actions per user (papers/sun-2019-bert4rec).",rec-small-data-models.md
r36,"[Architecture: retrieval, ranking and page composition (Q1) / Evidence] Wide and Deep: a logistic regression on a few crosses plus a network on learned embeddings. Offline AUC was 0.726 (wide), 0.722 (deep) and 0.728 (both), yet the live gains were 0%, +2.9% and +3.9% (Google Play, 1% of users each, installs).",rec-architecture.md
r37,"[Implicit signals and their biases (Q2) / Corrections to the framework] §2.2, R14: the authors are Huang (University of Washington), White and Dumais (Microsoft Research), not ""Microsoft Research"".",rec-implicit-signals.md
r38,"GenRec: Towards LLM-Native Recommendation at Netflix: The blog version of the GenRec paper (papers/netflix-2026-genrec): an LLM adapted to Netflix data, post-trained to rank the catalogue from a text rendering of each member's history, with reward-weighted training and prefill-only serving; it repeats the ...",reports/netflix-2026-genrec-blog/
r39,"[Building a slate (Q8) / Evidence] SlateQ assumes the person takes at most one item, with a null item on every slate, and that what follows depends only on the item taken; then a slate's long-term value is Σ P(i | s, A) Q̄(s, i), and slate search under a conditional logit is a linear program (papers/ie-2019-slateq, Prop. 1, Sec. 4.2).",rec-slates.md
r40,"[Models for tens of users, and the baselines they must beat (Q3) / For us] Ranking challengers in order: pairwise logistic on examined choice sets, then XGBoost with shallow trees (depth 2 to 4, strong λ and γ, monotone constraints where we know the sign), calibrated, then LambdaMART. Each is kept only if it beats the logistic model on per-user log loss after calibration.",rec-small-data-models.md
r41,"[Off-policy evaluation from logs (Q7) / Why naive logs mislead] If the logger is deterministic, or lacks support, learning can stay sub-optimal however much data there is; as the CRF logger was made near-deterministic, POEM only recovered its argmax (papers/swaminathan-2015-crm, Fig. 3).",rec-counterfactual-evaluation.md
r42,"[Values beyond engagement (Q9) / Corrections to the framework] §9.5 bounded controller: no source read supports adapting lambda from measured outcomes. What is evidenced is a fixed weight, a fixed review set with a pass threshold, and guardrails on maximum decrease. The controller stays a hypothesis.",rec-values-desirability.md
r43,"An Empirical Evaluation of Thompson Sampling: Thompson sampling (draw parameters from the posterior, act greedily on the draw) matched the Lai-Robbins regret slope in Bernoulli simulations, had the lowest regret on a display-advertising problem (3.72% with the posterior narrowed by 0.5, against 4.14% for ...",papers/chapelle-2011-thompson/
r44,"[Architecture: retrieval, ranking and page composition (Q1) / For us] Valued watch time: rate a sample of adult completions, model the rating, and compare rankings by predicted watch time and predicted valued watch time.",rec-architecture.md
r45,[Item representation without tagging (Q4) / Evidence] Sentence-BERT (twin BERT encoders fine-tuned on NLI) averaged 74.89 to 76.68 Spearman on seven STS tasks against 54.81 for averaged raw BERT vectors and 61.32 for GloVe. A cross-encoder that reads both texts together stays more accurate (88.77 against 86.10 on STSb).,rec-item-representation.md
r46,"[Exploration (Q6) / Shared features rather than an arm per item] Linear Thompson sampling with one Gaussian posterior over a shared vector has regret Õ(d^{3/2}√T), independent of the number of arms (Theorem 1, Remark 2); the guarantee holds for the inflated-variance variant and a correctly specified linear model, and says nothing about the first few dozen ...",rec-exploration.md
r47,"[Values beyond engagement (Q9) / Evidence] Stray et al. (synthesis, 31 values): the production path is value, then a metric built from human ratings, then a ranking change, A/B test and negotiation of drops in other metrics, then numeric guardrails ""that specify the maximum allowable decrease"" from later changes, then drift monitoring.",rec-values-desirability.md
r48,"[Choosing Flashtap's next activity: our proposal / The loop, per decision] Predict. For each eligible candidate, two pooled logistic models over crosses of curriculum-owned learner",design/flashtap-next-activity.md
r49,Counterfactual Risk Minimization: Learning from Logged Bandit Feedback: Learning a policy by minimising its inverse-propensity-weighted loss on logs is unreliable because policies that move away from the logging policy have high-variance estimates; Counterfactual Risk Minimization adds the estimate's empirical standard deviation ...,papers/swaminathan-2015-crm/
r50,"[What binds a recommender used by children in the UK (Q14) / Evidence] Scope: edtech offered direct to families is in scope; a household's own self-hosted app is probably outside the ISS definition, which is a judgement, not a finding (learning-research L10 and specs/ico-childrens-code-edtech).",rec-children-safeguards.md
```
