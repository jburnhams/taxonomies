#!/usr/bin/env python3
"""Write the world round's rater prompts from facets.md, glossary.md and this folder's items.csv.

One prompt per rater, values and definitions in a different seeded order (spec T8). Raters see only each value's
definition, scope, aliases and near miss. The rules are the facets' own Principle lines. Run once, before the raters:
the saved prompts are what they saw. Usage: python3 make_prompts.py
"""
import random, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOMAIN = HERE.parent.parent
SEEDS = {"claude": 301, "openai": 302, "gemini": 303}
FACETS = ["level", "aspect", "standing"]

gl, fa = (DOMAIN / "glossary.md").read_text(encoding="utf-8"), (DOMAIN / "facets.md").read_text(encoding="utf-8")
entries = {m[2]: m[0].strip() for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n.*?(?=^##|\Z)", gl, re.M | re.S)}


def facet(fid):
    body = re.search(rf"^### [\w ]+ \(`{fid}`\)\n(.*?)(?=^###|^## |\Z)", fa, re.M | re.S)[1]
    get = lambda k: re.search(rf"^- \*\*{k}\*\*: (.*)$", body, re.M)[1]
    return get("Question"), get("Principle"), re.findall(r"`([\w-]+)`", get("Values"))


def clean(e):
    return "\n".join(l for l in e.split("\n") if re.match(r"###|- \*\*(Definition|Scope|Aliases|Near miss)\*\*|$", l)).strip()


items = (HERE / "items.csv").read_text(encoding="utf-8").strip()
n = items.count("\n")
info = {f: facet(f) for f in FACETS}
for name, seed in SEEDS.items():
    rnd = random.Random(seed)
    qs, defs = [], []
    for f in FACETS:
        q, _, vals = info[f]
        vs = vals[:]
        rnd.shuffle(vs)
        qs.append(f"- **{f}**: {q} Values: " + ", ".join(f"`{v}`" for v in vs))
        defs += vs
    rnd.shuffle(defs)
    rules = "\n".join(f"- {f}: {info[f][1]}" for f in FACETS)
    body = f"""# Rater prompt: world taxonomy, round 2, second set

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the projects they come from.

Each item is one statement, record or question about made-up game worlds and the things in them, from motorways down to the cutlery in a drawer. Columns: `id`, `item`, `from` (the file or standard it comes from, which is part of the item).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says. If it says several things, classify the first one named.
{rules}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,level,aspect,standing,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body, encoding="utf-8")
    print(name, len(body.split()))
