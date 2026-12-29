#!/usr/bin/env python3
"""Retest of the labels that were not clear in name-test/: candidate labels, one per fresh session, OpenAI and Claude.

The key ideas are the ones in name-test/key-ideas.json, written before any reading; CANDIDATES was written after the first
readings and before any reading of a candidate. Usage: python3 run.py prompts | python3 run.py read openai|claude [workers]
"""
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CANDIDATES = {
    "land": ["terrain", "ground or water"],
    "passage": ["access", "way through"],
    "any-aspect": ["all aspects", "whole record"],
    "play-fact": ["playthrough fact", "saved-game fact"],
    "build-rule": ["modelling rule", "data rule"],
    "world-instance": ["individual thing", "tracked thing"],
    "world-graph": ["graph of things and links", "relationship graph"],
    "crossing": ["pedestrian crossing"],
    "anchor": ["attachment point", "placement point"],
    "support": ["standing on", "support link"],
    "attachment": ["fixed to", "attachment link"],
    "openness": ["degree of opening", "how far open"],
    # Added after Claude's reading of the first 81 names, before any reading of these: Claude alone missed part of the idea.
    "condition": ["current state", "state"],
    "world-fact": ["fact of one world", "starting fact"],
    "permitted-use": ["possible use", "available action"],
    # Added third: "ground or water" was clear, but spec T3 allows no "or" in a label.
    "land*": ["landscape", "world surface"],
    # A new term, added after round 2. Key idea, written before any reading: "the sun, moon, clouds and weather over a world".
    "sky": ["sky"],
}
PROMPT = re.search(r'PROMPT = """(.*?)"""', (HERE.parent / "name-test" / "run.py").read_text(encoding="utf-8"), re.S)[1]
LABELS = [(t, label, re.sub(r"\W+", "-", label)) for t, ls in CANDIDATES.items() for label in ls]


def read(family, slug):
    out = f"answers/{family}-{slug}.md"
    if (HERE / out).exists():
        return None
    tool = ["cli", "codex"] if family == "openai" else ["cli", "claude", "--model", "claude-opus-5-6"]
    r = subprocess.run([sys.executable, str(ROOT / "tools/run_rater.py"), *tool[:2], f"prompt-{slug}.md", *tool[2:], "--run-json",
                        f"runs/{family}-{slug}.json", "--out", out], cwd=HERE, capture_output=True, text=True)
    return None if r.returncode == 0 else f"{family} {slug}: {(r.stderr or r.stdout).strip()[-200:]}"


if sys.argv[1] == "prompts":
    for _, label, slug in LABELS:
        (HERE / f"prompt-{slug}.md").write_text(PROMPT.format(label), encoding="utf-8")
    print(len(LABELS), "prompts")
else:
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as ex:
        bad = [b for b in ex.map(lambda x: read(sys.argv[2], x[2]), LABELS) if b]
    print(f"{sys.argv[2]}: {len(LABELS) - len(bad)}/{len(LABELS)} answered", *bad, sep="\n")
    sys.exit(bool(bad))
