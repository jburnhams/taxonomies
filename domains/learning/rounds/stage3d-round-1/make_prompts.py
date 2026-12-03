#!/usr/bin/env python3
"""Generate independently shuffled prompts for Stage 3d 5-way progression disambiguation."""
import csv
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
GLOSSARY = ROOT / "domains/learning/glossary.md"
ROUND_DIR = Path(__file__).resolve().parent
ITEMS_CSV = ROUND_DIR / "items-progression.csv"

CODES = [
    "progression-level",
    "progression-band",
    "progression",
    "difficulty-step",
    "pacing-gate",
]


def extract_defs(text: str) -> dict[str, str]:
    defs: dict[str, str] = {}
    for code in CODES:
        m = re.search(
            rf"^### [^\n]+\(`{re.escape(code)}`\)\n\n(.*?)(?=\n### |\n## |\Z)",
            text,
            re.M | re.S,
        )
        if not m:
            raise ValueError(f"Missing glossary entry for {code}")
        lines = [
            ln
            for ln in m.group(1).strip().splitlines()
            if ln.startswith(("- **Definition**:", "- **Scope**:", "- **Near miss**:"))
        ]
        defs[code] = "\n".join(lines)
    return defs


def main() -> None:
    defs = extract_defs(GLOSSARY.read_text())
    with ITEMS_CSV.open() as f:
        items = list(csv.DictReader(f))

    for name, seed in [("claude", 901), ("gemini", 902)]:
        rng = random.Random(seed)
        codes = list(CODES)
        rng.shuffle(codes)
        shuffled_items = list(items)
        rng.shuffle(shuffled_items)

        out = [
            "# Stage 3d Round 1: Progression & Pacing Concept Disambiguation",
            "",
            "Classify each item into **exactly one** of the 5 controlled terms below, or `Unsorted` if none fits.",
            "Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,concept` (no markdown fences, no commentary).",
            "",
            "## Terms",
            "",
        ]
        for code in codes:
            out.append(f"### `{code}`")
            out.append(defs[code])
            out.append("")
        out.append("## Items")
        out.append("")
        for row in shuffled_items:
            out.append(f"- `{row['id']}`: {row['text']}")
        (ROUND_DIR / f"prompt-{name}.md").write_text("\n".join(out) + "\n")
    print("Wrote prompt-claude.md and prompt-gemini.md")


if __name__ == "__main__":
    main()
