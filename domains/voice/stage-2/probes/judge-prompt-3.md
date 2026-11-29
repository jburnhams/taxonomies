# Judge prompt (batch 2): probe drafts for a research repo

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
n01,"He makes a blind pairwise choice between drafts, answering ""which would you rather send?"" with A, B, tie or neither, and his real replies are mixed in as one arm.","written-evaluation.md, What we conclude 1","Primary outcome: Jonathan's blind pairwise choice (""which would you rather send?"" and ""which sounds like you?""), A/B/tie/neither, both display orders across the set, real replies mixed in as one arm."
n02,"A month after a session, he repeats a subset of it to measure his own consistency.","written-evaluation.md, What we conclude 1",A repeat session a month later on a subset measures his own consistency.
n03,"For the accent test, he judges pronunciations on a fixed British word list covering BATH/TRAP, LOT, non-rhotic r, T-glottalling and his own pronunciations from the PLS lexicon.","spoken-evaluation.md, What we conclude 4","Accent test: a fixed British word list (BATH/TRAP, LOT, non-rhotic r, T-glottalling, his own pronunciations from the PLS lexicon) judged by him."
n04,LLM judges are validated on a human-labelled set of his real-vs-generated pairs before they are used.,"written-evaluation.md, What we conclude 4","LLM judges only pairwise, both orders, explanation first, a different model family from the generator, never shown the production profile, validated on a human-labelled set of his real-vs-generated pairs."
n05,"Beside the primary test, WER is reported with the en-GB normaliser.","spoken-evaluation.md, What we conclude 6","Diagnostics beside it: WER (en-GB normaliser), calibrated similarity, F0/rate/pause distributions per style against his, real-time factor and size"
```
