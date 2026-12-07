#!/usr/bin/env python3
"""Stage 3e round 1: freeze the definitions raters see, then build the per-rater prompts.

  python3 make_prompts.py snapshot   # read the glossary once, write definitions-snapshot.json
  python3 make_prompts.py prompts    # build prompt-<rater>.md from that snapshot only

Prompts are built from the frozen snapshot, never the live glossary, so regenerating them cannot
put different words beside the same ratings (tools/check_round.py checks the hashes).
"""
import csv
import json
import random
import re
import sys
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
GLOSSARY = ROUND_DIR.parents[3] / "domains/learning/glossary.md"
SNAPSHOT = ROUND_DIR / "definitions-snapshot.json"
ITEMS_CSV = ROUND_DIR / "items-progression.csv"
CODES = ["progression-level", "progression-band", "progression", "difficulty-step", "pacing-gate"]
SEEDS = [("claude", 911), ("gemini", 912), ("openai", 913)]


def snapshot() -> None:
    text = GLOSSARY.read_text(encoding="utf-8")
    out = {}
    for code in CODES:
        m = re.search(rf"^### [^\n]+\(`{re.escape(code)}`\)\n\n(.*?)(?=\n### |\n## |\Z)", text, re.M | re.S)
        if not m:
            raise SystemExit(f"no glossary entry for {code}")
        keep = ("- **Definition**:", "- **Scope**:", "- **Near miss**:")
        out[code] = "\n".join(ln for ln in m.group(1).strip().splitlines() if ln.startswith(keep))
    SNAPSHOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", SNAPSHOT.name)


def prompts() -> None:
    defs = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    with ITEMS_CSV.open(encoding="utf-8") as f:
        items = list(csv.DictReader(f))
    for name, seed in SEEDS:
        rng = random.Random(seed)
        codes = list(CODES)
        rng.shuffle(codes)
        shuffled = list(items)
        rng.shuffle(shuffled)
        out = [
            "# Stage 3e Round 1: Progression & Pacing Concept Disambiguation",
            "",
            "Classify each item into **exactly one** of the 5 controlled terms below, or `Unsorted` if none fits.",
            "Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,concept` (no markdown fences, no commentary).",
            "",
            "## Terms",
            "",
        ]
        for code in codes:
            out += [f"### `{code}`", defs[code], ""]
        out += ["## Items", ""] + [f"- `{r['id']}`: {r['text']}" for r in shuffled]
        (ROUND_DIR / f"prompt-{name}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote prompt-claude.md, prompt-gemini.md, prompt-openai.md from", SNAPSHOT.name)


if __name__ == "__main__":
    {"snapshot": snapshot, "prompts": prompts}[sys.argv[1]]()
