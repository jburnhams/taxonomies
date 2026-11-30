#!/usr/bin/env python3
"""Write the recommending stage-1 round-3 rater prompts from facets.md, glossary.md and items.csv.

One prompt per rater, each with the values and definitions in a different seeded order
(spec T8: shuffle values for model raters), as voice's round 1 does. Usage, from this
folder: python3 make_prompts.py
"""
import re, random, subprocess
from pathlib import Path

HERE = Path(__file__).parent
DOMAIN = HERE.parent.parent
RATERS = {"claude": 131, "openai": 132, "gemini": 133}
FACETS = [("area", "Which part of the engine is it about?"),
          ("use", "Which use does it apply to?"),
          ("evidence", "What kind of evidence stands behind it?")]

# Round 3 is archived: read the glossary and facets as they were at the kit commit, so a
# rerun reproduces the prompts the raters saw, not the definitions revised after its results.
KIT = None  # set to the kit commit once committed


def at_kit(name):
    if KIT is None:
        return (DOMAIN / name).read_text()
    rel = (DOMAIN / name).resolve().relative_to(Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip()))
    return subprocess.check_output(["git", "show", f"{KIT}:{rel.as_posix()}"], cwd=HERE, text=True)


gl = at_kit("glossary.md")
entries = {m.group(2): m.group(0).strip() for m in
           re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n.*?(?=^##|\Z)", gl, re.M | re.S)}
fa = at_kit("facets.md")
values = {}
for fid, _ in FACETS:
    m = re.search(rf"^### \w+ \(`{fid}`\)\n.*?^- \*\*Values\*\*: (.*?)$", fa, re.M | re.S)
    values[fid] = re.findall(r"`([\w-]+)`", m.group(1))


def clean(e):
    return "\n".join(l for l in e.split("\n")
                     if not re.match(r"- \*\*(Status|Warrant|History|Example|Matches)\*\*", l)).strip()


# Round 2 (after round 1): an order for "strongest", corrections are `proposal` unless they quote a result,
# a method without proof or data is `account`, and a media dataset does not make a finding `media`.
# The rules say how to read an item, not which value it gets: each settles a case the build
# sample showed raters could read two ways (harvest.md homonyms; facets.md value notes).
RULES = """Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `reports/`, `specs/` and `repos/` are sources; `rec-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- area: the part of the engine that would change if the item were acted on. A ranker's learned scoring model and its features are `prediction`; combining predictions into an order, a slate or a page is `selection`; choosing for an activity's effect on the person's next state is `planning`; choosing in order to learn about uncertain options is `exploration`; the uniform random slice kept for measuring is `evaluation`; what is logged and in what format, and datasets, are `records`. An Open or "not stored" note takes the area of the question its doc answers.
- use: `elearning` if acting on it changes how a learner's next activity is chosen (Flashtap); `media` if it changes the video or audiobook libraries only; `any` only if it would change the engine the same way for every use. Where the evidence comes from (a video platform, a classroom) does not decide the use. A model comparison or baseline run on a film, book or video dataset whose claim is about models in general is `any`.
- evidence: the strongest support the item itself reports, strongest first in this order: `live-test`, `offline-data`, `small-study`, `simulation`, `theory`, `account`, `proposal`. A source's item takes the source's own method. A topic-doc finding under "Evidence" takes the method of the source it reports. A finding under "For us", "Corrections to the framework" or "Open", and anything from `design/`, is `proposal` (a correction of a source's authors, licence or contents included), unless it quotes a measured result read in a source, then it takes that result's method. A method or formula stated without a proof or data is `account`.
- If an item names several things, classify the first one named."""

items = (HERE / "items.csv").read_text().strip()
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
    body = f"""# Rater prompt: recommending taxonomy, stage 1, round 3 (probe)

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo for one recommendation engine that learns what a person is likely to engage with and steers them towards activities the application values. It has three uses: a video library, an audiobook library (hundreds of thousands of items, tens of users), and elearning, first choosing which activity Flashtap (an app of short learning rounds for young children) shows next. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

{RULES}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,use,evidence,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body)
    print(name, len(body.split()))
