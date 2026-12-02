#!/usr/bin/env python3
"""Generate shuffled per-rater prompts for Stage 2c, Round 1 (framework-role revalidation)."""
import csv
import random
import re
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
DOMAIN_DIR = ROUND_DIR.parent.parent
GLOSSARY = (DOMAIN_DIR / "glossary.md").read_text()

VALS = [
    "national-curriculum",
    "guidance-framework",
    "independent-curriculum",
    "assessment-framework",
    "app-content",
]
QUESTION = "What role does this mapped external framework play?"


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
    rows = list(csv.DictReader((ROUND_DIR / "items-framework-role.csv").open()))
    shuffled = list(VALS)
    rng.shuffle(shuffled)
    lines = [
        "# Learning taxonomy stage 2c, round 1 (framework-role): independent rating task",
        "",
        "Classify every item below using ONLY the definitions provided in this prompt.",
        "Pick exactly ONE value ID per item (or `unsorted` only if no value fits).",
        "Output ONLY a valid CSV block with header: `id,framework-role,note`",
        "Keep `note` empty unless you hesitated between two values (name them briefly without commas).",
        "",
        f"## `framework-role` — {QUESTION}",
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
    for rname, seed in [("claude", 500), ("openai", 520), ("gemini", 540)]:
        (ROUND_DIR / f"framework-role-prompt-{rname}.md").write_text(build_prompt(seed))
    print("Generated stage2c-round-1 framework-role prompts")


if __name__ == "__main__":
    main()
