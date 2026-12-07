# Rater prompt: recommending taxonomy, stage 2 (elearning), round 2

You are classifying 37 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

Each item is one decision, rule or behaviour in an elearning app for young children (Flashtap, short rounds of tap-the-right-picture games) and the recommendation engine that picks its next activity. The app has a curriculum service (skills, mastery, what is allowed next), a recommender (which allowed activity to offer), the child, a parent or teacher, and rules fixed in advance. Columns: `id`, `item`, `from` (the document it comes from).

For every item, answer both questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself describes. If it names several things, classify the first one named.
- owner: who or what makes the call the item describes. What a parent or teacher sets or overrides is `grown-up-call`, even when a rule then applies it. What the child does at that moment is `learner-call`. A rule written in advance that neither a model nor a person changes while the app runs is `fixed-safeguard`. Among activities already allowed, which one to offer, how to predict, explore, order or log is `recommender-call`. What is allowed at all, how well the learner knows a skill, difficulty and how much an activity is worth are `curriculum-call`.
- cadence: when what the item describes next changes. A rule is classified by when the rule itself changes, not by each time it fires. A model is classified by when it is refitted only if the item is about refitting it; a prediction, pick or record made at each decision is `per-answer`.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,owner,cadence,note
```

## The questions and their values

- **owner**: Whose call is it? Values: `recommender-call`, `fixed-safeguard`, `grown-up-call`, `curriculum-call`, `learner-call`
- **cadence**: When does it change? Values: `on-review`, `overnight`, `per-session`, `per-answer`

## Definitions of the values

### design change (`on-review`)

- **Definition**: Design change is a value of when it changes for something changed only when a person reviews and changes the design, the code or a rubric.
- **Scope**: Includes safeguards, the desirability weight, the random share's size and evidence-counting rules. A rule is classified by when the rule changes, not by each time it fires.
- **Aliases**: on review, by design, reviewed change
- **Near miss**: Thresholds of the in-session move rules, replanned each night: `overnight`.

### curriculum's call (`curriculum-call`)

- **Definition**: Curriculum's call is a value of whose call for an elearning decision made by the curriculum service from the learner model and the skill graph.
- **Scope**: Includes what is eligible, mastery, desirability, the skill zone, reviews due and steps of difficulty. Excludes which eligible activity is offered (`recommender-call`).
- **Aliases**: curriculum call, curriculum, curriculum side
- **Near miss**: A target success band: set by the curriculum, though the recommender reads it, so `curriculum-call`.

### each session (`per-session`)

- **Definition**: Each session is a value of when it changes for something set when a session starts or ends and held through that session.
- **Scope**: Includes a grown-up's settings snapshotted at the start, a summary after a session and a refit run at a session's end.
- **Aliases**: per session, session start
- **Near miss**: Settings changed overnight by the nightly job: `overnight`.

### each answer (`per-answer`)

- **Definition**: Each answer is a value of when it changes for something worked out again during a session, after an answer or before each decision.
- **Scope**: Includes mastery estimates, session state, the eligible set, the pick, a child's refusal and an override.
- **Aliases**: per event, per decision, in session
- **Near miss**: A model's weights used at each decision but refitted only at night: `overnight`.

### recommender's call (`recommender-call`)

- **Definition**: Recommender's call is a value of whose call for an elearning decision made by the recommender's models and policy among activities already eligible.
- **Scope**: Includes predicting willingness and first-try success, the pick, the choice screen's options and order, exploration, the random share and logging. Excludes what may be offered at all (`curriculum-call`).
- **Aliases**: recommender call, recommender, engine side
- **Near miss**: A frustration break after three misses whatever the scores say: written in advance, so `fixed-safeguard`.

### learner's call (`learner-call`)

- **Definition**: Learner's call is a value of whose call for an elearning decision the child makes at the moment.
- **Scope**: Includes picking from a choice screen, refusing an offered activity, stopping, taking an offered break and rating a round.
- **Aliases**: learner call, child's call, learner's choice
- **Near miss**: A grown-up choosing for the child: `grown-up-call`.

### fixed safeguard (`fixed-safeguard`)

- **Definition**: Fixed safeguard is a value of whose call for an elearning rule written in advance that no model and no person changes while the engine runs.
- **Scope**: Includes rest always eligible, no autoplay, no reward counting minutes, features never used for a child, and the break after repeated misses. Changed only by a reviewed design change.
- **Aliases**: safeguard, hard rule
- **Near miss**: A grown-up's session cap: a setting someone changes, so `grown-up-call`.

### overnight (`overnight`)

- **Definition**: Overnight is a value of when it changes for something changed by the nightly job and held through the next day.
- **Scope**: Includes refitting the outcome models and the preference vector, the Thompson posterior, and replanning the skill zone and desirability.
- **Aliases**: nightly, refit, daily
- **Near miss**: A refit after each session: `per-session`.

### grown-up's call (`grown-up-call`)

- **Definition**: Grown-up's call is a value of whose call for an elearning decision a parent or teacher makes, through a setting or an override.
- **Scope**: Includes session length, how often a choice is offered, switching adaptive choice off, saying a child can already do a skill, and overriding a chosen round.
- **Aliases**: grown-up call, parent's setting, teacher's override
- **Near miss**: A limit no one can change at run time: `fixed-safeguard`.

## Items

```csv
id,item,from
q01,"Still failing at the lowest step (`skip_wrong` of the last `skip_window` answers there, 3 of 4): skip it, and move on.",flashtap/docs/player.md
q02,"Thompson sampling explores only among eligible, in-band candidates.",recommending-research/design/flashtap-next-activity.md
q03,The stop or rest activity is always eligible and offered neutrally; no reward term counts minutes; no notification or re-engagement prompt driven by inactivity; no autoplay of the next activity for a child.,recommending-research/rec-children-safeguards.md
q04,"Context limited to what play shows (recent misses, response time, position in session); no affect detection, demographics, location, raw pointer traces or cross-device identity (§5.2, §12.4).",recommending-research/rec-children-safeguards.md
q05,"Write a short data protection note (DPIA-style) in `docs/` saying the engine's profiling is intrinsic, what is stored (nickname, attempts), and offering a grown-up's ""fixed order"" setting.",learning-research/learning-safety-privacy.md
q06,"Done: session settings for the grown-up (rounds and minutes in a session, break every, their choice every, ask how it was every",flashtap/docs/implementation-plan.md
q07,A run of the same activity in a session counts as one decision for evaluation.,recommending-research/design/flashtap-next-activity.md
q08,Models of choice are trained within the slate that was shown.,recommending-research/design/engine.md
q09,"Engagement sits beside learning as acceptance and a guardrail, never as the reward.",recommending-research/rec-elearning.md
q10,"LLM-written profiles are for adults only, every sentence citing raw event IDs, and are never trained on engagement.",recommending-research/design/engine.md
q11,"With adaptive choice switched off, the engine falls back to the curriculum's fixed order (learning-research S3's grown-up setting) and still produces a valid session.",recommending-research/design/flashtap-next-activity.md
q12,The recommender still chooses only among what the zone makes eligible.,recommending-research/design/flashtap-next-activity.md
q13,"Choice of two activities, a 3-point face rating, hesitation and retry patterns shown as hypotheses (§11), parent session limits; and (from a spec review) a grown-up's overrides of a skill's state with source-labelled evidence (§13, §15).",flashtap/docs/implementation-plan.md
q14,"Every decision is logged from the first release: time, eligible pool, every shown item with slot and inclusion propensity, a random-or-deterministic flag, overrides and their rule, policy and model versions, presentation (chosen, assigned, autoplay), visibility, and the outcome, including ""none chosen"".",recommending-research/design/engine.md
q15,Stopping is always one tap and keeps progress; nothing pulls a child back.,learning-research/learning-motivation.md
q16,"Planned by the engine. `plan` runs the engine's own scoring (`policy.decide`) once over the learner's whole log, both players' answers and the grown-ups' overrides included, for a session starting now.",flashtap/docs/player.md
q17,A grown-up can clear it on Flashtap and the next sync resets it.,flashtap/docs/player.md
q18,"Play and Break show it as two big pills, adding each answer the moment it is kept, offline too, and taking off any the server refuses (`web/src/score.tsx`).",flashtap/docs/implementation-plan.md
q19,The rule's numbers (`rule_for`) follow the engine's confidence.,flashtap/docs/player.md
q20,"A uniform random slice of 5-10% of decisions, drawn among a small safe shortlist (3-6 already eligible items), from phase 2 onwards.",recommending-research/design/engine.md
q21,"Closed-form state updates stay per event, because they are cheap and deterministic: the curriculum's mastery update (BKT or Elo), ""already shown"", and a rule that prunes a mechanic refused several times today.",recommending-research/design/engine.md
q22,Cheers name what was right; no reward for a tap that is not an answer.,learning-research/learning-motivation.md
q23,"Ratings and picks become a per-kind preference (shrunk towards nothing, `engagement.preferences`) that nudges the enjoyment term (weight 0.3), never the estimates: engagement is kept apart from mastery.",flashtap/docs/implementation-plan.md
q24,"Reviews are up to 3 known skills the engine would bring back or keep going, each at its own step.",flashtap/docs/player.md
q25,"Overnight: the curriculum service replans the learning path (which skills are open, the review schedule, D and Φ for each template) and the recommender refits P(accept), P(first-try correct), the per-child preference vector and the Thompson posterior, as one versioned snapshot.",recommending-research/design/flashtap-next-activity.md
q26,"A nightly job that writes the snapshot of F8, and the snapshot version in every decision record.",recommending-research/design/flashtap-next-activity.md
q27,Engagement is never a reason to lengthen a session.,recommending-research/rec-children-safeguards.md
q28,"The round source has no `pick`: a choice of two kinds is Flashtap's engine session, which the player's journeys do not have.",flashtap/docs/player.md
q29,"A new learner's journey holds only the four first steps (Same animal, colour, shape and number), because the engine opens every other kind only once the learner has shown the skills it stands on.",flashtap/docs/player.md
q30,"Every few rounds the engine offers two activities (`choice`: its best candidate and the best of another mechanic, else another kind, both logged with their rationale); the learner picks one (`POST /api/v1/sessions/{id}/decisions/{seq}/pick`, once, and only while it is the latest decision).",flashtap/docs/implementation-plan.md
q31,"Every few rounds Play shows three faces after the answer (`POST /api/attempts/{event_id}/rating`, once, skippable).",flashtap/docs/implementation-plan.md
q32,"Child records stay out of adult media profiles: no transfer of a child's data into the video or audiobook models, and a child profile in those libraries gets the same defaults.",recommending-research/rec-children-safeguards.md
q33,"During a session the curriculum service applies those rules per answer, so a child can move up, step back or switch track without a refit; only the shape of the zone (which skills are in it, the thresholds, D) changes overnight.",recommending-research/design/flashtap-next-activity.md
q34,"At query time the policy reads that snapshot, builds request-time features from current state (D5: this session's answers, recent misses and refusals, time in session, what is already shown), applies the eligible set, scores, draws, and logs the snapshot version with each decision (D1).",recommending-research/design/engine.md
q35,"In-session accuracy, hints, response time and choosing to continue are a progressive trace, never the reward.",recommending-research/design/flashtap-next-activity.md
q36,"Rest is a real option with its own predicted value, offered neutrally; no autoplay of the next activity; no data-driven prompt to keep playing.",recommending-research/design/flashtap-next-activity.md
q37,"Topics are the kinds the engine would place, introduce, practise or check in a new form, best first: up to 8, no two of one area running where another area has one, and at most 2 new skills.",flashtap/docs/player.md
```
