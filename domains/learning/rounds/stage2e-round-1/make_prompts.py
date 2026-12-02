#!/usr/bin/env python3
"""Generate shuffled rating prompts for Stage 2e inclusion-role round directly from glossary.md."""
import csv
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GLOSSARY = ROOT.parents[1] / "glossary.md"
ITEMS_CSV = ROOT / "items-inclusion-role.csv"

VALUES = [
    "statutory-core",
    "official-guidance",
    "depth-enrichment",
    "breadth-enrichment",
    "prerequisite-bridge",
    "optional-track",
]


def load_defs():
    text = GLOSSARY.read_text()
    defs = {}
    for block in re.split(r"\n(?=### )", text):
        m = re.match(r"^### [^\n]+\(`([^`]+)`\)", block)
        if not m:
            continue
        tid = m.group(1)
        if tid not in VALUES:
            continue
        d = re.search(r"- \*\*Definition\*\*: (.*)", block).group(1).strip()
        s = re.search(r"- \*\*Scope\*\*: (.*)", block).group(1).strip()
        ex = re.search(r"- \*\*Example\*\*: (.*)", block).group(1).strip()
        nm = re.search(r"- \*\*Near miss\*\*: (.*)", block).group(1).strip()
        defs[tid] = f"- `{tid}`: {d} {s} Example: {ex} Near miss: {nm}"
    assert len(defs) == len(VALUES), f"Missing defs: {set(VALUES) - set(defs)}"
    return defs


def main():
    defs = load_defs()
    with ITEMS_CSV.open() as f:
        items = list(csv.DictReader(f))
    for rater, seed in [("claude", 700), ("openai", 720), ("gemini", 740)]:
        rng = random.Random(seed)
        v_order = VALUES[:]
        rng.shuffle(v_order)
        i_order = items[:]
        rng.shuffle(i_order)
        lines = [
            "You are an independent taxonomy rater. Do NOT use any tools or web search.",
            "Classify each of the 30 curriculum items below into EXACTLY ONE value of `inclusion-role` (or `Unsorted` if none fits).",
            "",
            "Allowed values:",
            *[defs[v] for v in v_order],
            "",
            "Output ONLY CSV lines starting with the header `id,inclusion-role`, followed by the 30 rows sorted by `id` (`e01` to `e30`), with no extra commentary.",
            "",
            "Items:",
            *[f"{row['id']}: {row['item']}" for row in i_order],
            "",
        ]
        (ROOT / f"inclusion-role-prompt-{rater}.md").write_text("\n".join(lines))
    print("Generated 3 shuffled prompts.")


if __name__ == "__main__":
    main()
