#!/usr/bin/env python3
"""Generate shuffled per-rater prompts for Stage 2d, Round 1 (subject facet extension)."""
import csv
import random
import re
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
DOMAIN_DIR = ROUND_DIR.parent.parent
GLOSSARY = (DOMAIN_DIR / "glossary.md").read_text()

VALS = [
    "maths",
    "literacy",
    "oral-language",
    "science",
    "computing",
    "geography",
    "history",
    "music",
    "art",
    "design-technology",
    "physical-education",
    "cross-subject",
]
QUESTION = "Which subject is it about?"


def parse_glossary(text: str) -> dict[str, dict]:
    recs = {}
    for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n(.*?)(?=^### |\Z)", text, re.M | re.S):
        label, rid, body = m.groups()
        f = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", body, re.M))
        recs[rid] = {"label": label, **f}
    return recs


def build_prompt(seed: int) -> str:
    rng = random.Random(seed)
    G = parse_glossary(GLOSSARY)
    rows = list(csv.DictReader((ROUND_DIR / "items-subject.csv").open()))
    shuffled = list(VALS)
    rng.shuffle(shuffled)
    lines = [
        "# Learning taxonomy stage 2d, round 1 (subject): independent rating task",
        "",
        "Classify every item below using ONLY the definitions provided in this prompt.",
        "Pick exactly ONE value ID per item (or `unsorted` only if no value fits).",
        "Output ONLY a valid CSV block with header: `id,subject,note`",
        "Keep `note` empty unless you hesitated between two values (name them briefly without commas).",
        "",
        f"## `subject` — {QUESTION}",
        "",
    ]
    for v in shuffled:
        r = G[v]
        lines.append(f"- **`{v}`** ({r['label']}): {r['Definition']} {r['Scope']} Near miss: {r['Near miss']}")
    lines.append("")
    lines.append(f"## Items ({len(rows)} items)")
    lines.append("")
    for r in rows:
        lines.append(f"- **{r['id']}**: {r['item']}")
    lines.append("")
    return "\n".join(lines)


def main():
    (ROUND_DIR / "answers").mkdir(exist_ok=True)
    for rname, seed in [("claude", 600), ("openai", 620), ("gemini", 640)]:
        (ROUND_DIR / f"subject-prompt-{rname}.md").write_text(build_prompt(seed))
    print("Generated stage2d-round-1 subject prompts")


if __name__ == "__main__":
    main()
