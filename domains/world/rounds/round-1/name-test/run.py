#!/usr/bin/env python3
"""Name test (process step 9, spec T9): one label per fresh session, read by OpenAI and a second family.

key-ideas.json was committed before any reader saw a label. `prompts` writes one prompt per label; `read FAMILY` runs every
label not answered yet, a few at a time, through tools/run_rater.py. A failed label is left for the next `read`.
Usage: python3 run.py prompts | python3 run.py read openai|gemini|claude [workers]
Gemini read 11 labels before its free quota ran out (2026-12-29), so Claude reads all 81 as the second family.
"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
LABELS = {m[2]: m[1] for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)$", (HERE.parents[2] / "glossary.md").read_text(encoding="utf-8"), re.M)}
KEYS = json.loads((HERE / "key-ideas.json").read_text(encoding="utf-8"))
PROMPT = """You are a fresh reader for a taxonomy name test. You have no glossary and no other context. The taxonomy is about describing made-up game worlds, everything in them from motorways down to the cutlery in a drawer. Do not use any tools. Based only on the label, say in one or two sentences what the term most likely means.

Label: {}

Reply with only your guess.
"""


def read(family, tid):
    out = f"answers/{family}-{tid}.md"
    if (HERE / out).exists():
        return None
    route = {"openai": ["cli", "codex"], "gemini": ["api", "gemini"], "claude": ["cli", "claude", "--model", "claude-opus-5-6"]}[family]
    r = subprocess.run([sys.executable, str(ROOT / "tools/run_rater.py"), *route[:2], f"prompt-{tid}.md", *route[2:], "--run-json",
                        f"runs/{family}-{tid}.json", "--out", out], cwd=HERE, capture_output=True, text=True)
    return None if r.returncode == 0 else f"{family} {tid}: {(r.stderr or r.stdout).strip()[-200:]}"


if sys.argv[1] == "prompts":
    assert set(LABELS) == set(KEYS), set(LABELS) ^ set(KEYS)
    for tid, label in LABELS.items():
        (HERE / f"prompt-{tid}.md").write_text(PROMPT.format(label), encoding="utf-8")
    print(len(LABELS), "prompts")
else:
    fam, workers = sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4
    with ThreadPoolExecutor(workers) as ex:
        bad = [b for b in ex.map(lambda t: read(fam, t), LABELS) if b]
    print(f"{fam}: {len(LABELS) - len(bad)}/{len(LABELS)} answered", *bad, sep="\n")
    sys.exit(bool(bad))
