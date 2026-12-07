#!/usr/bin/env python3
"""Write the recommending stage-2 round-1 rater prompts from facets.md, glossary.md and items.csv.

One prompt per rater, values and definitions in a different seeded order (spec T8). Raters see only
each value's definition, scope, aliases and near miss. Usage, from this folder: python3 make_prompts.py
"""
import re, random, subprocess
from pathlib import Path

HERE = Path(__file__).parent
DOMAIN = HERE.parent.parent
RATERS = {"claude": 221, "openai": 222, "gemini": 223}
FACETS = [("owner", "Whose call is it?"), ("cadence", "When does it change?")]

# Read the glossary and facets as they were when the kit was made, so a rerun writes the bytes the raters saw.
KIT = "7adbc82"


def at_kit(name):
    return subprocess.check_output(["git", "show", f"{KIT}:domains/recommending/{name}"], cwd=HERE, text=True,
                                   encoding="utf-8")


gl = at_kit("glossary.md")
entries = {m.group(2): m.group(0).strip() for m in
           re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n.*?(?=^##|\Z)", gl, re.M | re.S)}
fa = at_kit("facets.md")
values = {}
for fid, _ in FACETS:
    m = re.search(rf"^### [\w ']+ \(`{fid}`\)\n.*?^- \*\*Values\*\*: (.*?)$", fa, re.M | re.S)
    values[fid] = re.findall(r"`([\w-]+)`", m.group(1))


def clean(e):
    return "\n".join(l for l in e.split("\n")
                     if not re.match(r"- \*\*(Status|Warrant|History|Example|Matches|Kind|Facet)\*\*", l)).strip()


RULES = """Rules:
- Classify what the item itself describes. If it names several things, classify the first one named.
- owner: who or what makes the call the item describes. What a parent or teacher sets or overrides is `grown-up-call`, even when a rule then applies it. What the child does at that moment is `learner-call`. A rule written in advance that neither a model nor a person changes while the app runs is `fixed-safeguard`. Among activities already allowed, which one to offer, how to predict, explore, order or log is `recommender-call`. What is allowed at all, how well the learner knows a skill, difficulty and how much an activity is worth are `curriculum-call`.
- cadence: when what the item describes next changes. A rule is classified by when the rule itself changes, not by each time it fires. A model is classified by when it is refitted only if the item is about refitting it; a prediction, pick or record made at each decision is `per-answer`."""

items = (HERE / "items.csv").read_text(encoding="utf-8").strip()
n = items.count("\n")
for name, seed in RATERS.items():
    rnd = random.Random(seed)
    qs, defs = [], []
    for fid, q in FACETS:
        vs = values[fid][:]
        rnd.shuffle(vs)
        qs.append(f"- **{fid}**: {q} Values: " + ", ".join(f"`{v}`" for v in vs))
        defs += vs
    rnd.shuffle(defs)
    body = f"""# Rater prompt: recommending taxonomy, stage 2 (elearning), round 1

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

Each item is one decision, rule or behaviour in an elearning app for young children (Flashtap, short rounds of tap-the-right-picture games) and the recommendation engine that picks its next activity. The app has a curriculum service (skills, mastery, what is allowed next), a recommender (which allowed activity to offer), the child, a parent or teacher, and rules fixed in advance. Columns: `id`, `item`, `from` (the document it comes from).

For every item, answer both questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

{RULES}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,owner,cadence,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body, encoding="utf-8")
    print(name, len(body.split()))
