# Recommending taxonomy: scope

**In one line**: the vocabulary for `jburnhams/recommending-research` (an adaptive, desirability-guided
recommender for video, audiobooks and elearning), built in stages: first the core words of the decision
engine and the questions that sort every source and finding, then the elearning use, where it meets the
`learning` domain.

**In plain words**: recommending-research reads recommender-system papers, industry reports and standards for
one engine that chooses what to offer a person. The field uses many words for one thing (item, activity,
candidate, arm, action; user, subject, learner, profile; desirability, value, utility, reward, objective,
score) and one word for several ("value" is the worth a domain assigns, the RL value of a future state, and a
feature's value; "policy" is the engine's decision rule, an RL policy, and a privacy or editorial policy;
"subject" is a person here and a school subject in `learning`). This folder fixes one word per idea, so the
research, the design and the agents that write Flashtap's selection code say the same thing the same way.

Built with the method in [`design/process.md`](../../design/process.md) (version 1) and
[`design/spec.md`](../../design/spec.md), with the large-domain changes of
[`design/method-v1.1.md`](../../design/method-v1.1.md) (M1-M9, proposed), as `voice`, `agents` and
`learning` are.

- **Context**: [`jburnhams/recommending-research`](https://github.com/jburnhams/recommending-research)
  (private): the agenda, the topic docs (`rec-*.md`), `design/` (including Jonathan's
  `design/inputs/framework-v0.1.md`) and the source READMEs (`papers/`, `reports/`, `specs/`, `repos/`).
  Also read by [`jburnhams/flashtap`](https://github.com/jburnhams/flashtap) (public) where its engine chooses
  the next activity. Short context name: `recommending`.
- **Purpose**: to name the concepts of an adaptive recommender once, and sort every source and finding the
  repo holds by the questions a research pass or a design asks of it: which part of the engine it is about,
  which use it applies to, how strong its evidence is, and at what scale it was shown.
- **Readers**, in priority order (◆ J9, recommendation followed): Jonathan first; then the agents that write
  recommending-research and Flashtap. Where they conflict, Jonathan's reading wins.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; Jonathan reviews
  [`changelog.md`](./changelog.md) and can veto (J8, spec G1).
- **Status**: `in use`, 2026-11-30 (stage 1 adopted by Jonathan). Steps 0 to 11 done: facet set A ([`facets.md`](./facets.md)), 61 approved entries ([`glossary.md`](./glossary.md)), rounds 1-4 ([`rounds/`](./rounds/)). Stage 2 (elearning) in use since 2026-12-07; stage 3 (media) in use since 2026-12-14, subject to veto.

## Step 0: start, and reuse

- **The domain is being worked in**: recommending-research was started on 2026-11-29 with a 14,600-word
  framework document and a manifest of 101 sources (J10).
- **Existing vocabularies to reuse** (Z39.19 §11.1.1; Noy and McGuinness step 2):
  - The framework's own entities (§4.1: Domain, Subject, Entity, Item, Segment, Activity, FeatureDefinition,
    Observation, Episode, Evidence, Outcome, DesirabilityEstimate, RecommendationRequest, Decision, Exposure,
    Policy, ModelArtifact) and modes (rank, slate, select, sequence; choice, assigned, autoplay, mixed).
  - The field's standard words (prior knowledge, unchecked, to check against the stored surveys): implicit and
    explicit feedback, candidate generation and ranking, position bias, propensity, inverse propensity
    scoring, off-policy evaluation, contextual bandit, arm, regret, slate, calibration (two senses), diversity,
    novelty, serendipity, cold start.
  - Event standards: xAPI (actor, verb, object, result, context), Caliper (Event, Entity, Action, profiles),
    1EdTech CASE (CFItem, CFAssociation), Schema.org `LearningResource`. These keep their own names (see Out
    of scope); the glossary maps to them.
  - The `learning` glossary for learners, skills, attempts and assessment; `agents` for language models,
    evals and judges; `voice` for `reward` and `preference data` (both `candidate` there).

## Stages (proposal M1)

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel | the words every part uses (activity, item, person, observation, exposure, evidence, outcome, desirability, utility, policy, slate, exploration, propensity, ...) and the sorting questions | in use since 2026-11-30 |
| 2. Elearning | where the engine meets the `learning` domain: activity kinds, the curriculum service's desirability, instrumental value, recovery and rest, assigned versus chosen | in use since 2026-12-07: facets `owner` and `cadence`, 25 entries (Jonathan can veto) |
| 3. Media | video and audiobook words: work, edition, recording, surface, row, autoplay, resumption | in use since 2026-12-14: facets `grain` and `surface`, 25 entries (Jonathan can veto) |

## Competency questions (stage 1)

Answered from `facets.md` and `glossary.md` alone (T10).

1. Which sources and findings are about candidate retrieval, which about predicting outcomes, which about choosing (policy, exploration, slates), and which about evaluating?
2. Which findings were shown at industrial scale, which on public datasets, which in small or classroom studies, and which only in simulation?
3. Which findings apply to elearning, which to media, and which to any use?
4. What is the difference between an item, an activity, a candidate and an arm?
5. What is the difference between a decision, an exposure, an examination and a selection?
6. What is the difference between an observation, evidence, an outcome and a reward?
7. What is the difference between desirability, utility, reward and the RL value of a state?
8. What is the difference between engagement, fulfilment, satisfaction and benefit (and, for a learner, learning gain)?
9. What is the difference between a recommendation policy, the logging policy, a policy preset and an RL policy?
10. What is the difference between ranking, a slate, selecting one activity and planning a sequence?
11. What is the difference between exploration, novelty and serendipity?
12. What is the difference between a propensity, a confidence and an uncertainty?
13. Which words here mean the same as a `learning`, `voice` or `agents` term, and which only look the same?

## Competency questions (stage 2: elearning)

14. Which elearning decisions belong to the curriculum service, the recommender, the child or a grown-up, and which are fixed safeguards?
15. Which change after each answer, which once a session, which overnight, and which only by review?
16. What is the difference between the eligible set, the skill zone, an open skill and `learning`'s pacing gate?
17. What is the difference between willingness, first-try success, `learning`'s engagement and mastery?
18. What is the difference between instrumental value, readiness potential, a recovery activity and Flashtap's breather?
19. What is the difference between reward, learning progress and the next-session check?
20. What runs when adaptive choice is switched off?

## Competency questions (stage 3: media)

21. What level of thing does a statement name: a creator, one work, a version of it, a collection of works, or a part of one?
22. Which screen is a statement about: home, up next, related, a creator's page, a theme's page, search, continue, or every one alike?
23. What is the difference between a play, a resumption, a repeat play and a series continuation?
24. What is the difference between watch time, coverage and completion (`fulfilment`)?
25. What is the difference between popularity, desirability and a follow?
26. What is the difference between a row, a slate and a work collection?

## Out of scope

- **Standards' own names**: xAPI, Caliper, CASE and Schema.org terms keep their spelling; an entry maps them.
- **Learner and curriculum words**: skill, mastery, attempt, curriculum objective, learner model belong to
  `learning`; this domain links them (map.md) and does not redefine them.
- **Model and agent words** (language model, eval, benchmark, judge): `agents`.
- **Code identifiers** in Flashtap's engine keep their names; an entry may list one as a hidden label.
- **Stored copies and quotes** keep their authors' words.

## Neighbours

- **learning**: the curriculum service supplies desirability for elearning; shared or clashing words: item,
  evidence, engagement, sequencing, subject, feedback, assessment.
- **voice**: `reward`, `preference data`.
- **agents**: model, eval, benchmark, LLM judge (LLM enrichment and LLM-written profiles).
- **ux**: surfaces, rows, cards and explanations shown to people.

## Ending conditions (each stage)

As `learning` (J23 and method v1.1), on the same round: T1-T6 clean; T7 on a fresh sample of five per value of
the largest facet with at most 3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on every facet across three raters from
three model families, and Cohen's κ ≥ 0.6 between the two non-Claude raters; T9 at least 80% of preferred
labels guessed right; T10 every competency question answered in `changelog.md`; T11 no unmarked synonym or
missing facet; no facet added, split or merged in the last round.
