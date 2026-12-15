#!/usr/bin/env python3
"""Write the recommending stage-3 (media) rater prompts from facets.md, glossary.md and items.csv.

One prompt per rater, values and definitions in a different seeded order (spec T8). Raters see only each value's
definition, scope, aliases and near miss. The glossary and facets are read at the kit commit, so a rerun writes the bytes
the raters saw. Usage, from this folder: python3 make_prompts.py
"""
import random, re, subprocess
from pathlib import Path

HERE = Path(__file__).parent
KIT = "cc61af0"
SEEDS = {"claude": 311, "openai": 312, "gemini": 313}
FACETS = [("grain", "What level of thing does it name?"), ("surface", "Which screen is it about?")]


def at_kit(name):
    return subprocess.check_output(["git", "show", f"{KIT}:domains/recommending/{name}"], cwd=HERE, text=True, encoding="utf-8")


gl, fa = at_kit("glossary.md"), at_kit("facets.md")
entries = {m.group(2): m.group(0).strip() for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n.*?(?=^##|\Z)", gl, re.M | re.S)}
values = {}
for fid, _ in FACETS:
    m = re.search(rf"^### [\w ']+ \(`{fid}`\)\n.*?^- \*\*Values\*\*: (.*?)$", fa, re.M | re.S)
    values[fid] = re.findall(r"`([\w-]+)`", m.group(1))


def clean(e):
    return "\n".join(l for l in e.split("\n") if not re.match(r"- \*\*(Status|Warrant|History|Example|Matches|Kind|Facet)\*\*", l)).strip()


RULES = """Rules:
- Classify what the item itself describes. If it names several things, classify the first one named.
- grain: the level of the thing the item is about. A rule about what a person does with one film, book or video is `media-work`. A statement about channels, authors or narrators is `creator`. About editions, recordings, translations or cuts is `work-version`. About series, seasons, playlists, themes or groups is `work-collection`. About chapters, scenes or segments inside one work is `work-part`.
- surface: the one screen the item is about (home page, up next, a related list on a work's own page, a creator's page, a theme's page, search, the list of what was started and not finished). A statement that holds for every screen, or names none, is `every-surface`."""

items = (HERE / "items.csv").read_text(encoding="utf-8").strip()
n = items.count("\n")
for name, seed in SEEDS.items():
    rnd = random.Random(seed)
    qs, defs = [], []
    for fid, q in FACETS:
        vs = values[fid][:]
        rnd.shuffle(vs)
        qs.append(f"- **{fid}**: {q} Values: " + ", ".join(f"`{v}`" for v in vs))
        defs += vs
    rnd.shuffle(defs)
    body = f"""# Rater prompt: recommending taxonomy, stage 3 (media), {HERE.name}

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

Each item is one decision, rule, fact or finding about a home app that keeps a library of videos and audiobooks and recommends from it. Columns: `id`, `item`, `from` (the document it comes from).

For every item, answer both questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

{RULES}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,grain,surface,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body, encoding="utf-8")
    print(name, len(body.split()))
