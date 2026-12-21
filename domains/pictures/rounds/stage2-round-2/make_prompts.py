#!/usr/bin/env python3
"""Stage 2 round 2 (pictures): freeze the subject-group definitions, sample fresh items, build the per-rater prompts.

  python3 make_prompts.py snapshot   # definitions-snapshot.json from glossary.md (Definition, Scope, Near miss)
  python3 make_prompts.py items      # items-subject-group.csv: six names per value (16 values), from the final labels in concepts.csv
  python3 make_prompts.py prompts    # prompt-<rater>.md from the snapshot and the items only
"""
import csv, json, random, re, sys
from pathlib import Path
RD = Path(__file__).resolve().parent
GLOSSARY = RD.parents[1] / "glossary.md"
CONCEPTS = RD.parents[1] / "concepts.csv"
SNAP = RD / "definitions-snapshot.json"
ITEMS = RD / "items-subject-group.csv"
VALUES = ["animal","plant","sky-weather","food","place","vehicle","clothing","tool-device","home","office","money","sport","toy-game","award","party-festival","time"]
SEEDS = [("claude", 21), ("gemini", 22), ("openai", 23)]

def snapshot():
    text = GLOSSARY.read_text(encoding="utf-8"); out = {}
    for v in VALUES:
        m = re.search(rf"^### [^\n]+\(`{re.escape(v)}`\)\n\n(.*?)(?=\n### |\n## |\Z)", text, re.M | re.S)
        keep = ("- **Definition**:", "- **Scope**:", "- **Near miss**:")
        out[v] = "\n".join(ln for ln in m.group(1).strip().splitlines() if ln.startswith(keep))
    SNAP.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def items():
    rows = list(csv.DictReader(CONCEPTS.open(encoding="utf-8")))
    # fresh: not an example or near-miss name in the glossary
    gl = GLOSSARY.read_text(encoding="utf-8").lower()
    rng = random.Random(20261221); pick = []
    for v in VALUES:
        pool = [r for r in rows if r["subject_group"] == v and r["name"].lower() not in gl]
        pick += [(v, r["name"]) for r in rng.sample(pool, 6)]
    rng.shuffle(pick)
    with ITEMS.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "text", "intended"])
        for n, (v, name) in enumerate(pick, 1): w.writerow([f"p{n:02d}", name, v])

def prompts():
    defs = json.loads(SNAP.read_text(encoding="utf-8")); its = list(csv.DictReader(ITEMS.open(encoding="utf-8")))
    for name, seed in SEEDS:
        rng = random.Random(seed); vs = list(VALUES); rng.shuffle(vs); sh = its[:]; rng.shuffle(sh)
        out = ["# Pictures stage 2, round 2: subject group", "",
               "Each item is the name of a picture a caller asks an illustration library for. Classify each into **exactly one** of the 16 values of `subject-group` below, or `Unsorted` if none fits.",
               "Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,subject-group` (no markdown fences, no commentary), one row per item, sorted by id.", "", "## Values", ""]
        for v in vs: out += [f"### `{v}`", defs[v], ""]
        out += ["## Items", ""] + [f"- `{r['id']}`: {r['text']}" for r in sh]
        (RD / f"prompt-{name}.md").write_text("\n".join(out) + "\n", encoding="utf-8")

{"snapshot": snapshot, "items": items, "prompts": prompts}[sys.argv[1]]()
