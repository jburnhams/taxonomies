# Judge prompt (pass 2, revised drafts): probe drafts for a research repo

You are checking short draft sentences before they are used as test items. Do not look anything up and do not read any files.

The drafts describe a research repo about cloning one person's voice (Jonathan's), spoken and written: a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. Each draft restates one point from the repo, and comes with the passage it rests on (`source_passage`, quoted from the repo, with `cites`).

Score every draft on three questions:

- **faithful** (`yes` or `no`): does the source passage say what the draft says? `no` if the draft adds a claim, a number or a rule the passage does not give, or changes who does what.
- **plain** (`yes` or `no`): is it written as the repo would write it, in ordinary words, without sounding like a definition or a classification exercise? `no` if it reads like a label being illustrated.
- **ambiguous** (`1`, `2` or `3`): how much would a careful reader have to think to say what kind of thing the draft is about, and who or what does the judging in it? 1 = obvious, 3 = needs thought.

Then, if you would change the wording, give a **rewrite** (one sentence, faithful to the passage, same point); otherwise leave it empty.

Answer as CSV only, one row per draft, in order, quoting any field that contains a comma:

```
id,faithful,plain,ambiguous,rewrite,note
```

## Drafts

```csv
id,draft,cites,source_passage
r01,Each of his judgements is stored with its display order and how long he took.,written-evaluation.md,Jonathan's judgements stored with display order and time taken.
r02,"For each pair of generated drafts, the log keeps his choice (A, B, tie or neither), the text he actually sent and a reason class: facts, audience, tone, style, length or taste.",voice-design/data-collection.md §2.3,"For every generated draft: the context, the drafts shown, display order, his choice (A/B/tie/neither), time taken, the edited text actually sent, and a reason class (facts, audience, tone, style, length, taste)."
r03,"For the accent test, he judges the system's clips on a fixed British word list: BATH/TRAP, LOT, non-rhotic r, T-glottalling, and his own pronunciations from the PLS lexicon.","spoken-evaluation.md, What we conclude 4","Accent test: a fixed British word list (BATH/TRAP, LOT, non-rhotic r, T-glottalling, his own pronunciations from the PLS lexicon) judged by him."
r04,"A month after a session he repeats a subset of its pairs, to measure his own consistency.","written-evaluation.md, What we conclude 1",A repeat session a month later on a subset measures his own consistency.
r05,"In blind A/B pairs, played in both orders with ties allowed, he hears a system clip against his own real take and says which sounds more like him saying it.","spoken-evaluation.md, What we conclude 2","Primary test: Jonathan's blind A/B (""which sounds more like you saying this?"") between system outputs and against his own real take, both orders, ties allowed"
r07,"At a milestone, a few people who know his voice score a set of clips on a MUSHRA-style scale, with his real take hidden among them.","spoken-evaluation.md, What we conclude 2","for milestones, a MUSHRA-style test with his real take as hidden reference and a few listeners who know his voice."
r08,An audio LLM judge may compare systems or checkpoints only after its agreement with his choices has been checked on a frozen 50-sentence judging set; it never accepts or rejects a take.,voice-design/spoken.md D13; experiments.md S9,"Audio LLM judges only compare systems or checkpoints, after S9 validates them on his choices; never accept or reject a take. / agreement with his choices on a frozen 50-sentence judging set"
r09,The ceiling for an authorship score compares his held-out messages with his other messages in the same medium and recipient class; the floor uses his correspondents' messages in the same threads.,"written-evaluation.md, What we conclude 2","same-author ceiling (his held-out messages vs his other messages, same medium and recipient class), cross-author floor (his correspondents' messages in the same threads)"
```
