# Recommending taxonomy: harvest

**In one line**: the words the framework document uses for its concepts, with counts, grouped into synonym
sets and homonyms (process step 3, first pass); redone over the source READMEs and topics once they are written.

**In plain words**: before choosing any word we counted how often each candidate is used, which words name the
same idea, and which word names more than one. The counts are the warrant each glossary entry will cite.

**How counted**: `grep -oiE '\b<word>'` over `design/inputs/framework-v0.1.md` at recommending-research
`a90227b` (branch `claude/project-thread-118554`) (14,604 words). Counts are prefix counts (`activit`,
`desirab`, `resum`) and count every sense. One document, one author: warrant from the field's literature
comes in the second pass.

## Counts (candidate words)

| Word | Uses | Note |
|---|---|---|
| model | 100 | the three logical models (state, desirability, policy) and every fitted predictor (homonym 3) |
| recommend- | 85 | |
| desirab- | 79 | the domain-supplied value of an activity (set 3) |
| predict- | 66 | |
| item | 66 | stable content or template; also a test item in `learning` (set 1, homonym 6) |
| evidence | 62 | the framework's derived `Evidence` record; research evidence (homonym 5) |
| value | 59 | four senses (homonym 1) |
| state | 59 | user state, session state, RL state (homonym 2) |
| user | 56 | the person (set 2) |
| domain | 56 | an application area (video, audiobooks, learning); a taxonomy domain here (homonym 7) |
| outcome | 54 | a registered result with horizon and censoring (set 5) |
| select- | 53 | the `select` mode; a person's choice (homonym 8) |
| rank | 53 | the `rank` mode; a position |
| policy | 53 | three senses (homonym 4) |
| candidate | 52 | an activity in the retrieved set (set 1) |
| activit- | 52 | anything the system could offer, including rest or stop (set 1) |
| preference | 50 | (set 7) |
| feature | 47 | |
| choice | 47 | a person's choice; the `choice` presentation; a choice model |
| event | 44 | (set 5) |
| exposure | 43 | (set 4) |
| engagement | 38 | (set 6) |
| context | 34 | |
| weight | 33 | five families (§7.4): evidence, predictive, ensemble, policy objective, constraint |
| uncertain- | 33 | (set 9) |
| slate | 33 | |
| decision | 32 | (set 4) |
| resum- | 31 | |
| observation | 31 | (set 5) |
| explor- | 30 | (set 10) |
| calibrat- | 28 | of predictions (reliability) and Steck's calibrated recommendations (proportions of interests) (homonym 9) |
| retriev- | 28 | |
| session | 27 | |
| score | 26 | (set 3) |
| subject | 23 | the person's profile (§4.1); a school subject in `learning` (homonym 10) |
| completion | 23 | (set 6) |
| prior | 22 | Bayesian prior; "prior interpretation" |
| entity | 21 | typed semantic node (topic, author, skill) |
| profile | 20 | (set 2) |
| benefit | 20 | (set 6) |
| affinity | 20 | (set 7) |
| feedback | 19 | implicit feedback (signal from a person); feedback to a learner in `learning` (homonym 11) |
| rest | 18 | an activity (a break); "the rest" |
| recovery | 17 | an activity role |
| novelty | 15 | (set 10) |
| examination | 15 | (set 4) |
| diversity | 15 | |
| confidence | 15 | (set 9) |
| lambda | 14 | strength of the desirability bias |
| utility | 13 | (set 3) |
| fulfil- | 13 | (set 6) |
| reward | 9 | (set 3); `voice:reward` is a candidate |
| propensit- | 9 | (set 9) |
| instrumental | 5 | value of an activity through what it makes possible later |

## Synonym sets (several words, one concept, or near enough to confuse)

1. **What can be offered**: activity 52, item 66, candidate 52, arm 3, action 6. The framework separates them
   (§4.1: an item is stable content or a template; an activity is item + parameters, or rest; a candidate is an
   activity in the retrieved set); bandit papers say arm, RL says action. Needs one entry each with near misses.
2. **The person**: user 56, subject 23, learner 10, child 20, profile 20, account. §4.1: "Subject: individual
   profile; distinct from account, household and device". `subject` clashes with `learning:subject`; a label
   choice for Jonathan.
3. **Worth**: desirability 79, value 59, benefit 20, utility 13, score 26, reward 9, objective 9. The
   framework's split: desirability is supplied by the domain; utility is the policy's combined score; reward is
   what a learner (bandit) is trained on; objective is the policy's target. Highest-risk set.
4. **What happened on screen**: decision 32, exposure 43, impression 3, examination 15, presentation 13,
   selection. §4.4: "A decision is not an impression. An impression is not necessarily examination."
5. **What was recorded**: observation 31, event 44, evidence 62, signal 10, feedback 19, outcome 54. §4.1:
   observation is raw and immutable; evidence is derived and confidence-weighted; an outcome is a registered
   result with a horizon.
6. **Doing it well**: engagement 38, fulfilment 13, completion 23, satisfaction 9, persistence 8, benefit 20.
7. **Liking**: preference 50, affinity 20, interest 18, taste.
8. **What is chosen and how**: rank, slate, select, sequence (modes) versus choice, assigned, autoplay, mixed
   (presentation). §8.2: "Presentation mode ... is independent of selection mode."
9. **How sure**: uncertainty 33, confidence 15, propensity 9, effective sample size. §4.2: "Source confidence,
   effective sample size and predictive uncertainty are different quantities."
10. **Trying the unfamiliar**: exploration 30, novelty 15, serendipity 3, discovery.

## Homonyms (one word, several concepts)

1. **value**: (a) desirability or worth to the domain; (b) `V(s)`, the RL value of a future state (§7.3);
   (c) a feature's value (§4.2 `FeatureValue`); (d) values as in public-service values (§2.1, R27).
2. **state**: (a) user state, the registered estimates (§6.1); (b) session state; (c) the RL state `s`.
3. **model**: (a) the three logical models of §1.3 (state, desirability, policy), which are components, not
   fitted models; (b) a fitted predictor in the model ladder (§6.3).
4. **policy**: (a) the recommendation policy (§1.3); (b) the logging policy whose logs are evaluated (§9.4);
   (c) a policy preset (§7.5); (d) privacy, editorial or retention policy.
5. **evidence**: (a) the `Evidence` record (§4.4); (b) research evidence for a claim (this repo's CLAUDE.md);
   (c) `learning`'s evidence of ability.
6. **item**: (a) a catalogue item or template (§4.1); (b) `learning:item`, an assessment item.
7. **domain**: (a) an application area; (b) a taxonomy domain in this repo.
8. **select**: (a) the `select` mode (one activity); (b) a person's selection (§5.1).
9. **calibration**: (a) predicted probabilities match frequencies; (b) recommendations in the proportions of a
   person's interests (Steck 2018); (c) "shared utility calibration" across domains (§7.1).
10. **subject**: (a) a person (§4.1); (b) `learning:subject`, maths or literacy.
11. **feedback**: (a) implicit or explicit feedback, a signal from a person; (b) feedback to a learner after an
    answer (`learning`).

## Words to watch in the second pass

Arm, regret, propensity, logging policy, position bias, off-policy, counterfactual, cold start, candidate
generation, retrieval, two-tower, multitask, slate, row, surface, autoplay, sample, preview, work, edition,
recording, censoring, horizon, guardrail, shadow mode.
