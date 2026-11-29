# Judge prompt: probe drafts for a research repo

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
d01,"Every judgement he makes is stored with the display order and how long he took, so a quick tie can be told apart from a slow one.",written-evaluation.md,Jonathan's judgements stored with display order and time taken.
d02,"For each generated draft he answers A, B, tie or neither, and tags the reason he edited it: facts, audience, tone, style, length or taste.",voice-design/data-collection.md §2.3,"For every generated draft: the context, the drafts shown, display order, his choice (A/B/tie/neither), time taken, the edited text actually sent, and a reason class (facts, audience, tone, style, length, taste)."
d03,"He goes through the fixed British word list himself and marks each clip where a BATH, LOT or glottal-t word is not said the way he says it.","spoken-evaluation.md, What we conclude 4","Accent test: a fixed British word list (BATH/TRAP, LOT, non-rhotic r, T-glottalling, his own pronunciations from the PLS lexicon) judged by him."
d04,"A month after a written session he redoes a subset of the same pairs, to see how often his own choice changes.","written-evaluation.md, What we conclude 1",A repeat session a month later on a subset measures his own consistency.
d05,"He hears each system clip beside his own held-out take of the same sentence and says which sounds more like him saying it, in both orders.","spoken-evaluation.md, What we conclude 2","Primary test: Jonathan's blind A/B (""which sounds more like you saying this?"") between system outputs and against his own real take, both orders, ties allowed"
d06,"The teacher is the one he picks most often in blind pairs against his real take, style by style; similarity and WER are reported beside it but do not choose.",voice-design/experiments.md S2; spoken-evaluation.md 6,"Decides by: his blind pairwise choice vs real take per style; accent word list; calibrated similarity; WER read with rate. / Diagnostics beside it: WER (en-GB normaliser), calibrated similarity ..."
d07,"At a milestone, a few people who know his voice score a set of clips on a MUSHRA-style scale, with his real take hidden among them.","spoken-evaluation.md, What we conclude 2","for milestones, a MUSHRA-style test with his real take as hidden reference and a few listeners who know his voice."
d08,"Between his sessions, an audio LLM compares two checkpoints in both orders; its verdict is used only after it has matched his choices on the frozen judging set.",voice-design/spoken.md D13; experiments.md S9,"Audio LLM judges only compare systems or checkpoints, after S9 validates them on his choices; never accept or reject a take. / agreement with his choices on a frozen 50-sentence judging set"
d09,"An authorship score is read between two marks: his held-out messages against his other messages at the top, his correspondents' messages in the same threads at the bottom.","written-evaluation.md, What we conclude 2","same-author ceiling (his held-out messages vs his other messages, same medium and recipient class), cross-author floor (his correspondents' messages in the same threads)"
```
