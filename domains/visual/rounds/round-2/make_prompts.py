#!/usr/bin/env python3
"""Write the visual stage-1 round-2 rater prompts from facets.md, glossary.md and items.csv.

One prompt per rater, each with the values and definitions in a different seeded order
(spec T8: shuffle values for model raters), as voice's round 2 does. Usage, from this
folder: python3 make_prompts.py
"""
import re, random, subprocess
from pathlib import Path

HERE = Path(__file__).parent
DOMAIN = HERE.parent.parent
RATERS = {"claude": 61, "openai": 62, "gemini": 63}
FACETS = [("task", "Which task is it about?"),
          ("grounding", "What subject-specific evidence does the method or output rest on?"),
          ("evidence", "What kind of support stands behind it?")]

# Round 1 is archived: read the glossary and facets as they were at the kit commit, so a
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


# The rules say how to read an item, not which value it gets: each settles a case the build
# sample showed raters could read two ways (harvest.md homonyms; facets.md value notes).
RULES = """Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `faces-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- task: the task whose output would change if the item were acted on. A method used inside another task takes the task it is used for in the item (an identity score used to judge restorers is `evaluation`). An item that reports how well a method works takes the method's task; `evaluation` is for how to measure (a metric, a protocol, a test design). A dataset or a licence takes the task it serves. A review loop takes the task whose output it improves. An Open, "not stored" or correction note takes the task of the question its doc answers.
- grounding: the widest source of evidence about the subject that the item uses, widest first: `same-subject`, `same-capture`, `single-image`, `population-only`, `none`. The subject is what the output is about: the photo for a photo-level output (a date, a capture type), the person for a person-level output (identity, age, a portrait). Knowledge a model learned from other people's images, including its training data, is not evidence about the subject. `none` only when the item involves no image of a subject; a method, an Open note or a correction about a method that processes images takes at least `single-image`.
- evidence: the strongest support the item itself reports, strongest first: `real-photos`, `benchmark`, `theory`, `account`, `proposal`. Take the item as written: a finding that describes a method without its numbers is `account`, even if the paper has numbers; a measured number the item states makes it `benchmark` (or `real-photos`), even if the data are not named. A finding under "What we conclude", "Experiments this suggests", "Where the agenda needs correcting" or "Open", and anything from `design/`, is `proposal` unless it quotes a measured result; then it takes that result's support. `theory` only when the item itself gives or reports the proof; a conclusion that cites a theorem stays `proposal`.
- A source that could not be read takes the task and grounding of what its item says it was cited for, and `account`.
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
    body = f"""# Rater prompt: visual taxonomy, stage 1, round 2

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a private research repo on visual AI for one person's projects. Its first area is longitudinal faces: recognising, dating and ageing faces across a family photo archive (scans of prints and negatives, and digital photos), restoring damaged or small faces, and making portraits of a person at a given age, while keeping track of which details are supported by evidence. An item is either one source the repo has read (its title and one-line summary) or one finding, decision or experiment from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

{RULES}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,task,grounding,evidence,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body)
    print(name, len(body.split()))
