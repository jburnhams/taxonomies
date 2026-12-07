# Rater prompt: recommending taxonomy, stage 2 (elearning), round 3

You are classifying 48 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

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

- **owner**: Whose call is it? Values: `learner-call`, `grown-up-call`, `recommender-call`, `curriculum-call`, `fixed-safeguard`
- **cadence**: When does it change? Values: `on-review`, `per-answer`, `overnight`, `per-session`

## Definitions of the values

### overnight (`overnight`)

- **Definition**: Overnight is a value of when it changes for something changed by the nightly job and held through the next day.
- **Scope**: Includes refitting the outcome models and the preference vector, the Thompson posterior, and replanning the skill zone and desirability.
- **Aliases**: nightly, refit, daily
- **Near miss**: A refit after each session: `per-session`.

### each answer (`per-answer`)

- **Definition**: Each answer is a value of when it changes for something worked out again during a session, after an answer or before each decision.
- **Scope**: Includes mastery estimates, session state, the eligible set, the pick, a child's refusal and an override.
- **Aliases**: per event, per decision, in session
- **Near miss**: A model's weights used at each decision but refitted only at night: `overnight`.

### curriculum's call (`curriculum-call`)

- **Definition**: Curriculum's call is a value of whose call for an elearning decision made by the curriculum service from the learner model and the skill graph.
- **Scope**: Includes what is eligible, mastery, desirability, the skill zone, reviews due and steps of difficulty. Excludes which eligible activity is offered (`recommender-call`).
- **Aliases**: curriculum call, curriculum, curriculum side
- **Near miss**: A target success band: set by the curriculum, though the recommender reads it, so `curriculum-call`.

### learner's call (`learner-call`)

- **Definition**: Learner's call is a value of whose call for an elearning decision the child makes at the moment.
- **Scope**: Includes picking from a choice screen, refusing an offered activity, stopping, taking an offered break and rating a round.
- **Aliases**: learner call, child's call, learner's choice
- **Near miss**: A grown-up choosing for the child: `grown-up-call`.

### grown-up's call (`grown-up-call`)

- **Definition**: Grown-up's call is a value of whose call for an elearning decision a parent or teacher makes, through a setting or an override.
- **Scope**: Includes session length, how often a choice is offered, switching adaptive choice off, saying a child can already do a skill, and overriding a chosen round.
- **Aliases**: grown-up call, parent's setting, teacher's override
- **Near miss**: A limit no one can change at run time: `fixed-safeguard`.

### recommender's call (`recommender-call`)

- **Definition**: Recommender's call is a value of whose call for an elearning decision made by the recommender's models and policy among activities already eligible.
- **Scope**: Includes predicting willingness and first-try success, the pick, the choice screen's options and order, exploration, the random share and logging. Excludes what may be offered at all (`curriculum-call`).
- **Aliases**: recommender call, recommender, engine side
- **Near miss**: A frustration break after three misses whatever the scores say: written in advance, so `fixed-safeguard`.

### design change (`on-review`)

- **Definition**: Design change is a value of when it changes for something changed only when a person reviews and changes the design, the code or a rubric.
- **Scope**: Includes safeguards, the desirability weight, the random share's size and evidence-counting rules. A rule is classified by when the rule changes, not by each time it fires.
- **Aliases**: on review, by design, reviewed change
- **Near miss**: Thresholds of the in-session move rules, replanned each night: `overnight`.

### each session (`per-session`)

- **Definition**: Each session is a value of when it changes for something set when a session starts or ends and held through that session.
- **Scope**: Includes a grown-up's settings snapshotted at the start, a summary after a session and a refit run at a session's end.
- **Aliases**: per session, session start
- **Near miss**: Settings changed overnight by the nightly job: `overnight`.

### fixed safeguard (`fixed-safeguard`)

- **Definition**: Fixed safeguard is a value of whose call for an elearning rule written in advance that no model and no person changes while the engine runs.
- **Scope**: Includes rest always eligible, no autoplay, no reward counting minutes, features never used for a child, and the break after repeated misses. Changed only by a reviewed design change.
- **Aliases**: safeguard, hard rule
- **Near miss**: A grown-up's session cap: a setting someone changes, so `grown-up-call`.

## Items

```csv
id,item,from
f01,Only a change to the app can alter the rule that a skipped round earns zero stars.,written for this round
f02,"Before submitting a guess, the child taps a different picture to change their choice.",written for this round
f03,"During a round, the teacher records that the child chose the picture with help.",written for this round
f04,"During the nightly job, the learning tracker unlocks counting to five for children who have met the counting-to-three goal.",written for this round
f05,"During a shape round, the child traces the edge of a triangle with a finger.",written for this round
f06,"When a picture is hard to see, the child taps the magnifying glass to enlarge it.",written for this round
f07,Only a change to the app can alter the rule that the back of every memory card shows the same design.,written for this round
f08,"At the end of a session, the teacher pins a missed word for practice next time.",written for this round
f09,"Between rounds, the child presses the pause button to take a break.",written for this round
f10,"During the nightly job, the activity picker reserves one review slot for the child's oldest due word.",written for this round
f11,"At the start of a session, the parent sets a limit of six rounds.",written for this round
f12,"During a sorting round, the child moves a pear into the fruit basket.",written for this round
f13,"During the nightly job, the activity picker shuffles activities that have the same priority.",written for this round
f14,"At the start of a session, the child taps their own portrait on the profile screen.",written for this round
f15,"During a matching round, the child drags a mitten onto its twin.",written for this round
f16,Only a change to the app can alter the rule that a sorting round starts with empty baskets.,written for this round
f17,"During a counting round, the child taps the card that shows three ducks.",written for this round
f18,"During the nightly job, the learning tracker counts how many distinct pictures the child matched for each word that day.",written for this round
f19,"Between rounds, the parent turns down the volume of the spoken clues.",written for this round
f20,"During the nightly job, the activity picker drops activities that need picture sets missing from the child's device.",written for this round
f21,"During the nightly job, the activity picker builds a list of allowed activities for the child's next session.",written for this round
f22,"During a sound round, the child taps the picture of the animal they heard.",written for this round
f23,The app fixes the length of the pause before revealing a missed match at two seconds until developers change it.,written for this round
f24,"At the start of a session, the parent switches the spoken clues to Spanish.",written for this round
f25,"At the end of a session, the child chooses a sticker for the session summary.",written for this round
f26,"At the start of a session, the teacher selects the picture set for today's lesson.",written for this round
f27,Only a change to the app can alter the rule that a pause hides the pictures in a memory round.,written for this round
f28,"Between rounds, the parent switches off the celebration animation.",written for this round
f29,"During the nightly job, the learning tracker updates the child's shape scores using rounds completed without help.",written for this round
f30,Only a change to the app can alter the rule that dragging a card outside a basket returns it to its starting spot.,written for this round
f31,"During the nightly job, the activity picker chooses a backup from the child's allowed activities for use without sound.",written for this round
f32,"During the nightly job, the learning tracker merges duplicate records of the same completed round.",written for this round
f33,Only a change to the app can alter the rule that replaying a clue leaves the score unchanged.,written for this round
f34,The app fixes the minimum width of a tappable picture at 64 screen units until developers change it.,written for this round
f35,"While the pictures are on screen, the child presses the speaker button to hear the clue again.",written for this round
f36,"During the nightly job, the learning tracker records the most recent date the child identified each animal.",written for this round
f37,"At the start of a session, the teacher enables larger picture cards for the child.",written for this round
f38,"During a round, the teacher opens a hint showing the first tile in place.",written for this round
f39,The app fixes the maximum number of picture choices in a round at four until developers change it.,written for this round
f40,"At the end of a session, the parent marks a picture as unfamiliar to the child.",written for this round
f41,"During the nightly job, the activity picker moves activities covering a teacher's pinned words to the front of the list.",written for this round
f42,"At the end of a session, the parent removes a noisy activity from the child's allowed list.",written for this round
f43,The app fixes the number of blank spaces in a pattern round at one until developers change it.,written for this round
f44,"At the end of a session, the teacher adds a note about a shape the child named aloud.",written for this round
f45,The app fixes the maximum length of a recorded picture clue at eight seconds until developers change it.,written for this round
f46,"During a pattern round, the child places a striped tile in the empty space.",written for this round
f47,Only a change to the app can alter the rule that a matching round has exactly one correct pair.,written for this round
f48,"During the nightly job, the learning tracker marks a word as due for review if its review date has arrived.",written for this round
```
