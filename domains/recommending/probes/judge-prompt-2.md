# Judge prompt: probe drafts for a research repo

You are checking short draft items before they are used as test items. Do not look anything up and do not read any files.

The drafts describe a research repo for one recommendation engine that learns what a person is likely to engage with and steers them towards activities the application values, for a video library, an audiobook library and elearning (choosing which activity Flashtap, an app of short learning rounds for young children, shows next). The repo covers the decision machinery: signals, models, exploration, evaluation, logging and the rules a children's app must keep. Each draft is written as one finding from one of the repo's topic docs: the text in [brackets] names the doc and its heading, and the sentence after it restates one point. It comes with the passage it rests on (`source_passage`, quoted from the repo, with `cites`).

Score every draft on three questions:

- **faithful** (`yes` or `no`): does the source passage say what the draft says? `no` if the draft adds a claim, a number or a rule the passage does not give, or changes who was studied, how, or who does what.
- **plain** (`yes` or `no`): is it written as the repo would write it, in ordinary words, without sounding like a definition or a classification exercise? `no` if it reads like a label being illustrated.
- **ambiguous** (`1`, `2` or `3`): how much would a careful reader have to think to say what part of the engine the draft is about (what it would change), and what kind of evidence stands behind it (a live test, logged data, a study with real people, a simulation, a proof, a description, or the repo's own proposal)? 1 = obvious, 3 = needs thought.

Then, if you would change the wording, give a **rewrite** (one sentence after the same [bracketed] heading, faithful to the passage, same point); otherwise leave it empty.

Answer as CSV only, one row per draft, in the order given, quoting any field that contains a comma:

```
id,faithful,plain,ambiguous,rewrite,note
```

## Drafts

```csv
id,draft,cites,source_passage
w09,"[Educational recommenders and the next activity (Q11) / Evidence] 215 undergraduates practised 80 French verb items at a predicted success rate in one of five bands between 0.4 and 0.9, or a random mix; the band had no significant effect on learning or on motivation after the session.",papers/r33-2016-easy-boring,"215 Flemish undergraduates, mostly first-year educational-science students, practised 80 French verb-conjugation items with correct-answer feedback at a Rasch-predicted success probability of 0.4-0.5, 0.5-0.6, 0.6-0.7, 0.7-0.8, 0.8-0.9 or a random mix of 0.4-0.9; the condition had no significant effect on pre-post learning (F(5,205) = 1.34, p = 0.248) or on post-session motivation"
w14,"[Educational recommenders and the next activity (Q11) / Evidence] On ASSISTments logs, linear Thompson sampling rewarded by each exercise's BKT skill gain reached a mean reward of 0.198, against 0.172 for plain Thompson sampling.",papers/benoit-2026-contextual-ts-education,"Linear Thompson sampling with a separate linear model per exercise, fed learner features (proficiency, detected affect, demographics) and rewarded by the BKT skill gain of each exercise, reached a mean reward of 0.198 against 0.172 for plain Thompson sampling and 0.164-0.170 for collaborative filtering on ASSISTments logs"
w13,"[Evaluating with tens of users (Q13) / Evidence] In simulated experiments with two equal conditions, assigning students by Thompson sampling found a significant difference 9.4% of the time, against 5.0% under uniform assignment.",papers/rafferty-2019-bandit-experiments Sec. 4.2.2,"Type I (Sec. 4.2.2, Fig. 5): 9.4% of TS simulations found a significant difference between equal conditions, 5.0% under uniform."
w12,"[Educational recommenders and the next activity (Q11) / Evidence] With about 400 pupils in 11 schools, ZPDES and RiARiT both reached harder money exercises sooner than the expert sequence, in a single session.",learning-research papers/clement-2015-bandits-its via rec-elearning.md,"With about 400 pupils in 11 schools, both reached harder money exercises sooner than the expert sequence (χ² p < .001 on three of four types), and the simpler ZPDES did best with real children although RiARiT did best in simulation. One session"
```
