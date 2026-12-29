#!/usr/bin/env python3
"""Write judge-prompt.md from drafts.csv (M9 step 3). The judges never see the target, the key or the facets."""
import csv, io, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "drafts.csv").open(encoding="utf-8")))
random.Random(501).shuffle(rows)
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow(["id", "draft", "cites", "source_passage"])
w.writerows([r["id"], r["draft"], r["cites"], r["source_passage"]] for r in rows)
(HERE / "judge-prompt.md").write_text(f"""# Judge prompt: probe drafts for made-up game worlds

You are checking short draft sentences before they are used as test items. Do not look anything up and do not read any files.

The drafts are the kind of thing that is said about made-up towns in a family of games: the town's data (streets, buildings, rooms, furniture, forks in a drawer), what is typical of a kind of thing, what has happened while somebody plays, and how the data is kept. Each comes with a passage it rests on (`source_passage`, quoted from a design document, a data file or the games' code, with `cites`). A passage may be only the name of a thing in the town, or a list of the states or uses recorded for a kind of thing.

Score every draft on three questions:

- **faithful** (`yes` or `no`): could this sentence belong in these projects, given the passage? An invented instance (which player, which moment, a made-up small detail) is fine. `no` if the passage contradicts it, or it is about a thing or rule the passage gives no ground for.
- **plain** (`yes` or `no`): is it written in ordinary words, as somebody describing the town or the game would write it? `no` if it reads like a definition or a label being illustrated.
- **ambiguous** (`1`, `2` or `3`): how much would a careful reader have to think to say what size of thing it is about, what it tells you about that thing, and how widely it holds true? 1 = obvious, 3 = needs thought.

Then, if you would change the wording, give a **rewrite** (one sentence, same point); otherwise leave it empty.

Answer as CSV only, one row per draft, in the order given, quoting any field that contains a comma:

```
id,faithful,plain,ambiguous,rewrite,note
```

## Drafts

```csv
{buf.getvalue().strip()}
```
""", encoding="utf-8")
print(len(rows), "drafts")
