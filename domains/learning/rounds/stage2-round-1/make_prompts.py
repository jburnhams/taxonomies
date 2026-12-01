#!/usr/bin/env python3
"""Generate per-rater prompts (shuffled values & definitions) for Stage 2, Round 1.
Generates:
  - nodes-prompt-{claude,openai,gemini}.md (35 node items x 3 facets: inclusion-role, knowledge-form, teachability)
  - edges-prompt-{claude,openai,gemini}.md (35 edge items x 1 facet: relation)
  - name-test/prompt.md (all 33 stage 2 candidate labels in alphabetical order)
"""
import csv
import random
import re
from pathlib import Path

ROUND_DIR = Path(__file__).resolve().parent
DOMAIN_DIR = ROUND_DIR.parent.parent
GLOSSARY = (DOMAIN_DIR / "glossary.md").read_text()

NODE_FACETS = {
    "inclusion-role": ("Why is this node in our curriculum?", ["statutory-core", "official-guidance", "depth-enrichment", "breadth-enrichment", "prerequisite-bridge"]),
    "knowledge-form": ("What form of knowledge does this node represent?", ["factual", "conceptual", "procedural", "disciplinary", "metacognitive"]),
    "teachability": ("What is the PRIMARY medium required to teach and observe this node?", ["digital-interactive", "hands-on-practical", "adult-mediated", "extended-creation"]),
}
EDGE_FACETS = {
    "relation": ("How does the FROM curriculum node connect to the TO curriculum node?", ["prerequisite-strong", "facilitates", "part-of", "spirals-into", "cross-link", "confounded-by", "misconception-of"]),
}


def parse_glossary(text: str) -> dict[str, dict]:
    recs = {}
    for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n(.*?)(?=^### |\Z)", text, re.M | re.S):
        label, rid, body = m.groups()
        f = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", body, re.M))
        recs[rid] = {"label": label, **f}
    return recs


def build_prompt(kind: str, facets: dict, items_path: Path, seed: int) -> str:
    rng = random.Random(seed)
    G = parse_glossary(GLOSSARY)
    rows = list(csv.DictReader(items_path.open()))
    lines = [
        f"# Learning taxonomy stage 2, round 1 ({kind}): independent rating task",
        "",
        "Classify every item below using ONLY the facet definitions provided in this prompt.",
        "Pick exactly ONE value ID per facet (or `unsorted` only if no value fits).",
        "Output ONLY a valid CSV block with header:",
        f"`id,{','.join(facets.keys())},note`",
        "Keep `note` empty unless you hesitated between two values (if so, name them briefly without commas).",
        "",
        "## Facet definitions",
        "",
    ]
    for fid, (q, vals) in facets.items():
        shuffled = list(vals)
        rng.shuffle(shuffled)
        lines.append(f"### `{fid}` — {q}")
        lines.append("")
        for v in shuffled:
            r = G[v]
            lines.append(f"- **`{v}`** ({r['label']}): {r['Definition']} {r['Scope']} Near miss: {r['Near miss']}")
        lines.append("")
    lines.append(f"## Items to classify ({len(rows)} items)")
    lines.append("")
    for r in rows:
        lines.append(f"- **{r['id']}**: {r['item']}")
    lines.append("")
    return "\n".join(lines)


def build_name_test() -> str:
    G = parse_glossary(GLOSSARY)
    stage2_labels = sorted(
        r["label"]
        for r in G.values()
        if r.get("Status") == "candidate"
    )
    lines = [
        "# Learning taxonomy stage 2, round 1: name test (T9)",
        "",
        "You are a fresh reader seeing these 33 terms from an education / curriculum taxonomy for the first time, with no glossary.",
        "For EACH term below, write ONE short sentence guessing what it means in the context of a school curriculum and learning graph.",
        "Format each line as: `- **<term>**: <one-sentence guess>`",
        "",
    ]
    for lab in stage2_labels:
        lines.append(f"- **{lab}**")
    lines.append("")
    return "\n".join(lines)


def main():
    (ROUND_DIR / "answers").mkdir(exist_ok=True)
    (ROUND_DIR / "name-test").mkdir(exist_ok=True)
    for name, seed in [("claude", 201), ("openai", 202), ("gemini", 203)]:
        (ROUND_DIR / f"nodes-prompt-{name}.md").write_text(
            build_prompt("nodes", NODE_FACETS, ROUND_DIR / "nodes-items.csv", seed)
        )
        (ROUND_DIR / f"edges-prompt-{name}.md").write_text(
            build_prompt("edges", EDGE_FACETS, ROUND_DIR / "edges-items.csv", seed + 10)
        )
    (ROUND_DIR / "name-test" / "prompt.md").write_text(build_name_test())
    print("Generated stage2-round-1 prompts and name-test/prompt.md")


if __name__ == "__main__":
    main()
