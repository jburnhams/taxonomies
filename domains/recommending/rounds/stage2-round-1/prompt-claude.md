# Rater prompt: recommending taxonomy, stage 2 (elearning), round 1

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

- **owner**: Whose call is it? Values: `learner-call`, `fixed-safeguard`, `curriculum-call`, `grown-up-call`, `recommender-call`
- **cadence**: When does it change? Values: `per-session`, `per-answer`, `on-review`, `overnight`

## Definitions of the values

### curriculum call (`curriculum-call`)

- **Definition**: Curriculum call is a value of whose call for an elearning decision made by the curriculum service from the learner model and the skill graph.
- **Scope**: Includes what is eligible, mastery, desirability, the learning zone, reviews due and steps of difficulty. Excludes which eligible activity is offered (`recommender-call`).
- **Aliases**: curriculum, curriculum side
- **Near miss**: A target success band: set by the curriculum, though the recommender reads it, so `curriculum-call`.

### fixed safeguard (`fixed-safeguard`)

- **Definition**: Fixed safeguard is a value of whose call for an elearning rule written in advance that no model and no person changes while the engine runs.
- **Scope**: Includes rest always eligible, no autoplay, no reward counting minutes, features never used for a child, and the break after repeated misses. Changed only by a reviewed design change.
- **Aliases**: safeguard, hard rule
- **Near miss**: A grown-up's session cap: a setting someone changes, so `grown-up-call`.

### grown-up call (`grown-up-call`)

- **Definition**: Grown-up call is a value of whose call for an elearning decision a parent or teacher makes, through a setting or an override.
- **Scope**: Includes session length, how often a choice is offered, switching adaptive choice off, saying a child can already do a skill, and overriding a chosen round.
- **Aliases**: parent's setting, teacher's override
- **Near miss**: A limit no one can change at run time: `fixed-safeguard`.

### learner call (`learner-call`)

- **Definition**: Learner call is a value of whose call for an elearning decision the child makes at the moment.
- **Scope**: Includes picking from a choice screen, refusing an offered activity, stopping, taking an offered break and rating a round.
- **Aliases**: child's call, learner's choice
- **Near miss**: A grown-up choosing for the child: `grown-up-call`.

### recommender call (`recommender-call`)

- **Definition**: Recommender call is a value of whose call for an elearning decision made by the recommender's models and policy among activities already eligible.
- **Scope**: Includes predicting willingness and first-try success, the pick, the choice screen's options and order, exploration, the random share and logging. Excludes what may be offered at all (`curriculum-call`).
- **Aliases**: recommender, engine side
- **Near miss**: A frustration break after three misses whatever the scores say: written in advance, so `fixed-safeguard`.

### each answer (`per-answer`)

- **Definition**: Each answer is a value of when it changes for something worked out again during a session, after an answer or before each decision.
- **Scope**: Includes mastery estimates, session state, the eligible set, the pick, a child's refusal and an override.
- **Aliases**: per event, per decision, in session
- **Near miss**: A model's weights used at each decision but refitted only at night: `overnight`.

### overnight (`overnight`)

- **Definition**: Overnight is a value of when it changes for something changed by the nightly job and held through the next day.
- **Scope**: Includes refitting the outcome models and the preference vector, the Thompson posterior, and replanning the learning zone and desirability.
- **Aliases**: nightly, refit, daily
- **Near miss**: A refit after each session: `per-session`.

### on review (`on-review`)

- **Definition**: On review is a value of when it changes for something changed only when a person reviews and changes the design, the code or a rubric.
- **Scope**: Includes safeguards, the desirability weight, the random share's size and evidence-counting rules. A rule is classified by when the rule changes, not by each time it fires.
- **Aliases**: by design, reviewed change
- **Near miss**: Thresholds of the in-session move rules, replanned each night: `overnight`.

### each session (`per-session`)

- **Definition**: Each session is a value of when it changes for something set when a session starts or ends and held through that session.
- **Scope**: Includes a grown-up's settings snapshotted at the start, a summary after a session and a refit run at a session's end.
- **Aliases**: per session, session start
- **Near miss**: Settings changed overnight by the nightly job: `overnight`.

## Items

```csv
id,item,from
e01,"Struggling in one area slows the difficulty ramps in other areas, through a prior on overall ability.",learning-research design/flashtap-changes.md
e02,A parent gets a short summary of what was practised once a session ends.,learning-research design/flashtap-changes.md
e03,"One or two skills per strand are opened, up to the cap, so there are parallel tracks to switch between when one stalls.",design/flashtap-next-activity.md
e04,"A refit of each person's vector after every session is the next step, taken only if the simulator shows the nightly refit losing.",design/engine.md
e05,A prompt reminds the parent how long the child has played in this sitting.,learning-research design/flashtap-changes.md
e06,"The two prediction models, each child's preference vector and the Thompson posterior are refitted together as one versioned set.",design/flashtap-next-activity.md
e07,"For every eligible candidate, the chance the child will start it and the chance their first answer is right are predicted.",design/flashtap-next-activity.md
e08,"The child can decline the round put in front of them, and a second refusal in a row ends the session.",Flashtap docs/choosers.md
e09,Repeated right answers on one template and step count for less as evidence of knowing the skill.,learning-research design/flashtap-changes.md
e10,On a fixed share of decisions the pick is uniform among a safe shortlist and flagged in the log; the share is kept apart from the explorer.,design/flashtap-next-activity.md
e11,The learned scheduler's weights are fitted from the previous day's play and served only if an offline check and a play-off on simulated learners pass.,Flashtap
e12,"After three first answers missed in a row, a break is offered whatever the scores say.",Flashtap
e13,"Every eligible pair or triple of games is scored with a 'none' option, and the best pair is shown in a randomised tile order.",design/flashtap-next-activity.md
e14,No child data goes to a language model or into adult media profiles.,design/engine.md
e15,"A parent sets how many rounds and minutes a session may last, and the setting is copied into the session when it starts.",Flashtap
e16,"Difficulty ramps a step on every right answer until the first miss at a level, then holds at about 75-80% success.",learning-research design/flashtap-changes.md
e17,No term in the reward counts minutes played.,design/engine.md
e18,After a round the child may tap a face to say how it was; this is kept apart from what they know.,Flashtap
e19,"Each template's worth to the curriculum is supplied on a fixed scale, refreshed with the night's plan; the recommender never changes it.",design/flashtap-next-activity.md
e20,The child can end the session from the rest screen instead of playing another round.,rec-children-safeguards.md
e21,"A parent can switch adaptive choice off, and sessions then follow the curriculum's fixed order.",learning-research design/flashtap-changes.md
e22,"Each offered configuration is marked eligible or not: prerequisites met, under the cap on open skills, inside the target success band.",design/flashtap-next-activity.md
e23,"A parent can say the child can already do a skill, and the learner model takes that as evidence straight away.",Flashtap
e24,"No autoplay of the next activity, and no data-driven prompt to keep playing.",design/flashtap-next-activity.md
e25,"Stopping is always among the options for a child, offered neutrally.",design/flashtap-next-activity.md
e26,"When a break is offered, the child takes it or carries on with another round.",Flashtap
e27,"Each decision's record holds the eligible set, the scores, the sampled propensities, the order shown, the versions and the outcome.",design/flashtap-next-activity.md
e28,"The engine never changes mastery or eligibility, and the curriculum never reads the engine's predictions of play as evidence of learning.",design/flashtap-next-activity.md
e29,"After each answer the learner's mastery of the skill is updated, so the very next decision already uses it.",design/flashtap-next-activity.md
e30,"The learning path is replanned: which skills are open, the review schedule, and how much each template is worth now.",design/flashtap-next-activity.md
e31,A teacher's override of the round the engine chose is logged with the rule it broke.,design/engine.md
e32,"Linear Thompson sampling draws the shared parameters afresh for each decision, takes the best scoring candidate, and estimates its propensity by repeated draws.",design/flashtap-next-activity.md
e33,A parent sets how often a choice of two is offered and how often the child is asked to rate a round.,Flashtap
e34,The weight on desirability is set by the application; changing it means passing a fixed review set of rated rows.,design/engine.md
e35,"No affect, demographic, location or pointer-trace features enter any model for a child profile.",design/engine.md
e36,In free play the child chooses which game to open from the home screen.,learning-research design/flashtap-changes.md
e37,"On a choice of two, the child picks the round; that pick, not the engine's draw, decides what is played.",Flashtap
```
