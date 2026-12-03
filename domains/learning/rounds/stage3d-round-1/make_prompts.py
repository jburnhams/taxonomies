#!/usr/bin/env python3
"""Generate independently shuffled prompts for Stage 3d 5-way progression disambiguation.

Reads the frozen round-1 definitions from `definitions-snapshot.json` (rather than live
`glossary.md`) so regenerating prompts always reproduces exactly what the raters saw.
"""
import csv
import json
import random
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
SNAPSHOT = ROUND_DIR / "definitions-snapshot.json"
ITEMS_CSV = ROUND_DIR / "items-progression.csv"

CODES = [
    "progression-level",
    "progression-band",
    "progression",
    "difficulty-step",
    "pacing-gate",
]


def main() -> None:
    defs: dict[str, str] = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    with ITEMS_CSV.open(encoding="utf-8") as f:
        items = list(csv.DictReader(f))

    for name, seed in [("claude", 901), ("gemini", 902), ("openai", 903)]:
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
        (ROUND_DIR / f"prompt-{name}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("Wrote prompt-claude.md, prompt-gemini.md and prompt-openai.md from frozen definitions-snapshot.json")


if __name__ == "__main__":
    main()
