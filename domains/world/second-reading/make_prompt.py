#!/usr/bin/env python3
"""Write prompt.md for the second reader of the outside matches (design/reuse.md, "Two readers").

The reader sees every glossary term (definition and scope) and every outside term of standards.csv, and never
matches.sssom.tsv or the first reader's comments. It answers for all 81 terms, so it also covers those the first reader
did not look up. Usage: python3 make_prompt.py
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
gl = (HERE.parent / "glossary.md").read_text(encoding="utf-8")
ours = []
for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n(.*?)(?=^##|\Z)", gl, re.M | re.S):
    f = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", m[3], re.M))
    ours.append(f"- `{m[2]}` ({m[1]}): {f['Definition']} {f['Scope']}")
theirs = [f"- `{r['source']}:{r['term'].replace(' ', '-')}`: {r['note']}" for r in csv.DictReader((HERE.parent / "standards.csv").open(encoding="utf-8"))]
(HERE / "prompt.md").write_text(f"""# Second reading: our words for a game world against outside standards

Below are {len(ours)} terms of a vocabulary for made-up game worlds, and {len(theirs)} terms from outside standards, each with what it means. For each of our terms, find the outside terms that match it. Use only the texts below; do not look anything up and do not read any files.

Relations, always read from our term to theirs:

- `exact`: no example fits one definition and not the other.
- `close`: mostly the same things, but you can name an example that fits one and not the other.
- `broad`: theirs is wider: everything ours covers is also theirs, and more.
- `narrow`: theirs is narrower: everything theirs covers is also ours, and we have more.
- `none`: nothing here matches.

A shared word is not a match. A wider term counts only when our definition could be written as theirs plus what differs. Give at most two matches for one term, the best first, on separate rows. A term with no match gets one row with `none` and an empty `theirs`.

Answer as CSV only, in the order of our terms, quoting any field that contains a comma. In `differs`, name the example that fits one and not the other, in a few words.

```
id,relation,theirs,differs
```

## Our terms

{chr(10).join(ours)}

## Outside terms

{chr(10).join(theirs)}
""", encoding="utf-8")
print(len(ours), len(theirs))
