#!/usr/bin/env python3
"""Write the learning stage-1 round-4 (written probe) rater prompts from facets.md, glossary.md and items.csv.

One prompt per rater, each with the values and definitions in a different seeded order
(spec T8: shuffle values for model raters), as voice's round 1 does. Usage, from this
folder: python3 make_prompts.py
"""
import re, random, subprocess
from pathlib import Path

HERE = Path(__file__).parent
DOMAIN = HERE.parent.parent
RATERS = {"claude": 101, "openai": 102, "gemini": 103}
FACETS = [("area", "Which part of the work is it about?"),
          ("subject", "Which subject is it about?"),
          ("authority", "How far does it bind Flashtap?"),
          ("population", "Which learners does the evidence come from?")]

# Round 4 is archived: read the glossary and facets as they were at the kit commit, so a
# rerun reproduces the prompts the raters saw (pinned once its answers were in, as rounds 1-3).
KIT = "7531e38"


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


# Round 4 is a probe round (M9) on written items. After round 3, `subject` no longer counts the
# bracketed heading (as `population` since round 2): every round-3 split on `subject` was that case.
# Round 3 is a probe round (M9) on quoted items, with round 2's rules unchanged.
# Round 2 (after round 1): `subject` is exempt from the first-named rule, and a heading is not a population.
# The rules say how to read an item, not which value it gets: each settles a case the build
# sample showed raters could read two ways (harvest.md homonyms; facets.md value notes).
RULES = """Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/` and `repos/` are sources; `curriculum-*.md` and `learning-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading: a heading of "For Flashtap" means the item is the repo's own conclusion.
- area: the part of teaching a child through Flashtap that would change if the item were acted on. A curriculum's list of objectives or their order is `content`; a test or test framework, even one that lists content, is `assessment`. A tool or model takes the area of what it is used for: software that chooses the next activity, its difficulty or when to review (a scheduler, a policy, a bandit) is `sequencing`; a model that estimates what a learner knows or has forgotten is `learner-model`; the learning effect a scheduler rests on (spacing, retrieval) is `practice`. Whether a programme or product improves learning (a trial, an effect on attainment) is `evaluation`, unless the item says which teaching method made the difference, then it takes that method's area.
- subject: the subject the item names. Reading, phonics, spelling and writing are `literacy`; talk and vocabulary are `oral-language`. Use `cross-subject` when the item names no subject, or names two or more subjects (numeracy and literacy, say), whichever comes first; the first-named rule below does not apply to `subject`. The doc and heading in [brackets] set the doc's scope and do not name the item's subject; a subject's own vocabulary (science words) is that subject.
- authority: who stands behind the item. A source's item takes the source's kind (law or a statutory framework: `statute`; non-binding official or professional advice: `guidance`; a synthesis of many studies: `review`; one study, model or tool: `research`). A topic-doc finding under "Evidence" takes the authority of the source it reports; one under "For Flashtap", and anything from `design/`, is `proposal`.
- population: the learners the evidence comes from or the curriculum is written for, by its own labels. Up to the end of KS1, Year 2, Grade 2 or age 7: `early-years`; older pupils only: `school-age`; both: `mixed-age`; adults or university students: `adult`; no learners named (a model, a rule, a proposal that names none): `unstated`. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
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
    body = f"""# Rater prompt: learning taxonomy, stage 1, round 4 (written probe)

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo behind Flashtap, an app of tap-the-right-picture rounds for young learners that chooses what comes next from evidence of ability. The repo covers the curriculum (the early years to Key Stage 1 in England, and other English-speaking and international curricula) and learning science and adaptive learning. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all four questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

{RULES}

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,subject,authority,population,note
```

## The questions and their values

{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
    (HERE / f"prompt-{name}.md").write_text(body)
    print(name, len(body.split()))
