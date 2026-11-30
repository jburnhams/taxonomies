#!/usr/bin/env python3
"""Write judge-prompt.md from drafts.csv (M9 step 3), as voice's stage-2 probes do.

The judges see each draft, where it cites and the passage it rests on, never `kind`, `target`
or the facets, so they judge the writing and not the taxonomy. Drafts are shuffled so the order
does not group the targets. Usage, from this folder:

    python3 make_judge_prompt.py                                      # pass 1: drafts.csv, seed 121
    python3 make_judge_prompt.py revised.csv judge-prompt-2.md 92     # pass 2: the revision
"""
import csv, io, random, sys
from pathlib import Path

HERE = Path(__file__).parent
src, out, seed = (sys.argv[1:4] + ["drafts.csv", "judge-prompt.md", "121"][len(sys.argv) - 1:])[:3]
rows = list(csv.DictReader(open(HERE / src)))
random.Random(int(seed)).shuffle(rows)
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow(["id", "draft", "cites", "source_passage"])
for r in rows:
    w.writerow([r["id"], r["draft"], r["cites"], r["source_passage"]])

(HERE / out).write_text(f"""# Judge prompt: probe drafts for a research repo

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
{buf.getvalue().strip()}
```
""")
print(len(rows), "drafts")
