#!/usr/bin/env python3
"""Generate shuffled per-rater prompts for Stage 2b, Round 1 (4 facets + 24-label T9 name test)."""
import csv
import random
import re
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
DOMAIN_DIR = ROUND_DIR.parent.parent
GLOSSARY = (DOMAIN_DIR / "glossary.md").read_text()

SECTIONS = [
    ("cognitive", "cognitive-demand", "What level of cognitive processing does this node demand?",
     ["remember", "understand", "apply", "analyse", "evaluate", "create"], "items-cognitive.csv"),
    ("alignment", "alignment", "How closely does the external objective match the mapped canonical node(s)?",
     ["exact-match", "partial-match", "broader-than", "narrower-than", "enrichment-source", "out-of-scope"], "items-alignment.csv"),
    ("themes", "applied-theme", "Which cross-cutting applied capability theme does this item develop?",
     ["digital-ai-literacy", "financial-literacy", "media-literacy", "learning-how-to-learn", "oracy", "numeracy-across-curriculum"], "items-themes.csv"),
    ("frameworks", "framework-role", "What role does this mapped external framework play?",
     ["national-curriculum", "guidance-framework", "assessment-framework", "app-content"], "items-frameworks.csv"),
]


def parse_glossary(text: str) -> dict[str, dict]:
    recs = {}
    for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n(.*?)(?=^### |\Z)", text, re.M | re.S):
        label, rid, body = m.groups()
        f = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", body, re.M))
        recs[rid] = {"label": label, **f}
    return recs


def build_prompt(section_key: str, fid: str, question: str, vals: list[str], items_file: str, seed: int) -> str:
    rng = random.Random(seed)
    G = parse_glossary(GLOSSARY)
    rows = list(csv.DictReader((ROUND_DIR / items_file).open()))
    shuffled = list(vals)
    rng.shuffle(shuffled)
    lines = [
        f"# Learning taxonomy stage 2b, round 1 ({fid}): independent rating task",
        "",
        "Classify every item below using ONLY the definitions provided in this prompt.",
        "Pick exactly ONE value ID per item (or `unsorted` only if no value fits).",
        f"Output ONLY a valid CSV block with header: `id,{fid},note`",
        "Keep `note` empty unless you hesitated between two values (name them briefly without commas).",
        "",
        f"## `{fid}` — {question}",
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


def build_name_test() -> str:
    G = parse_glossary(GLOSSARY)
    labels = sorted(r["label"] for r in G.values() if r.get("Status") == "candidate")
    lines = [
        "# Learning taxonomy stage 2b, round 1: name test (T9)",
        "",
        f"You are a fresh reader seeing these {len(labels)} terms from an education / curriculum taxonomy for the first time, with no glossary.",
        "For EACH term below, write ONE short sentence guessing what it means in the context of a school curriculum and learning graph.",
        "Format each line as: `- **<term>**: <one-sentence guess>`",
        "",
    ]
    for lab in labels:
        lines.append(f"- **{lab}**")
    lines.append("")
    return "\n".join(lines)


def main():
    (ROUND_DIR / "answers").mkdir(exist_ok=True)
    (ROUND_DIR / "name-test").mkdir(exist_ok=True)
    for idx, (skey, fid, q, vals, ifile) in enumerate(SECTIONS):
        for rname, base in [("claude", 300), ("openai", 320), ("gemini", 340)]:
            (ROUND_DIR / f"{skey}-prompt-{rname}.md").write_text(
                build_prompt(skey, fid, q, vals, ifile, base + idx)
            )
    (ROUND_DIR / "name-test" / "prompt.md").write_text(build_name_test())
    print("Generated stage2b-round-1 prompts and name-test/prompt.md")


if __name__ == "__main__":
    main()
