#!/usr/bin/env python3
"""Generate shuffled rating prompts for Stage 3 (pedagogical-purpose + scoring-mode) from glossary.md."""
import csv
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GLOSSARY = ROOT.parents[1] / "glossary.md"
ITEMS_CSV = ROOT / "items-exercises.csv"

FACETS = {
    "pedagogical-purpose": [
        "exploration",
        "guided-practice",
        "fluency-retrieval",
        "transfer-application",
        "diagnostic-probe",
        "creative-expression",
    ],
    "scoring-mode": [
        "exact-auto",
        "tolerance-auto",
        "ai-rubric",
        "adult-observed",
        "self-assessed",
        "unscored-exploratory",
    ],
}


def load_defs():
    text = GLOSSARY.read_text()
    wanted = {v for vals in FACETS.values() for v in vals}
    defs = {}
    for block in re.split(r"\n(?=### )", text):
        m = re.match(r"^### [^\n]+\(`([^`]+)`\)", block)
        if not m:
            continue
        tid = m.group(1)
        if tid not in wanted:
            continue
        d = re.search(r"- \*\*Definition\*\*: (.*)", block).group(1).strip()
        s = re.search(r"- \*\*Scope\*\*: (.*)", block).group(1).strip()
        ex = re.search(r"- \*\*Example\*\*: (.*)", block).group(1).strip()
        nm = re.search(r"- \*\*Near miss\*\*: (.*)", block).group(1).strip()
        defs[tid] = f"- `{tid}`: {d} {s} Example: {ex} Near miss: {nm}"
    assert len(defs) == len(wanted), f"Missing defs: {wanted - set(defs)}"
    return defs


def main():
    defs = load_defs()
    with ITEMS_CSV.open() as f:
        items = list(csv.DictReader(f))
    for rater, seed in [("claude", 800), ("openai", 820), ("gemini", 840)]:
        rng = random.Random(seed)
        pp_order = FACETS["pedagogical-purpose"][:]
        sm_order = FACETS["scoring-mode"][:]
        i_order = items[:]
        rng.shuffle(pp_order)
        rng.shuffle(sm_order)
        rng.shuffle(i_order)
        lines = [
            "You are an independent taxonomy rater. Do NOT use any tools or web search.",
            "For each of the 30 educational-exercise items below, assign EXACTLY ONE value for `pedagogical-purpose` and EXACTLY ONE value for `scoring-mode` (or `Unsorted` if none fits).",
            "",
            "Allowed values for `pedagogical-purpose`:",
            *[defs[v] for v in pp_order],
            "",
            "Allowed values for `scoring-mode`:",
            *[defs[v] for v in sm_order],
            "",
            "Output ONLY CSV lines starting with the exact header `id,pedagogical-purpose,scoring-mode`, followed by the 30 rows sorted by `id` (`x01` to `x30`), with no extra commentary.",
            "",
            "Items:",
            *[f"{row['id']}: {row['item']}" for row in i_order],
            "",
        ]
        (ROOT / f"exercises-prompt-{rater}.md").write_text("\n".join(lines))
    print("Generated 3 shuffled Stage 3 prompts.")


if __name__ == "__main__":
    main()
