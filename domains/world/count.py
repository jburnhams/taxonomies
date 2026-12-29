#!/usr/bin/env python3
"""Count candidate words over what we have written about game worlds (process step 3).

Whole words, singular and plural, any case; hyphen, space and underscore count as the same; every sense counts.
Two columns: `public` (the design docs and code below) and `notes` (learning-research's town, StrataVille, driving and
freight notes, which are private, so only their counts are here).

Usage: python3 domains/world/count.py ../strata-game ../strata-python ../strata-taxonomy ../learning-research word ...
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def corpora(game, python, taxonomy, research):
    m = python / "src/strata_python/model3d"
    public = [ROOT / "design/strataville.md", game / "docs/world-plan.md", game / "docs/overview.md", game / "src/strata_game/world.py",
              *(m / f"{n}.py" for n in ("town", "floorplan", "placement", "usd")), taxonomy / "docs/overview.md", taxonomy / "src/taxonomy/world.py"]
    notes = [f for d in ("strataville", "driving", "town", "freight-shift") for f in sorted((research / "games" / d).glob("*.md"))]
    return public, notes


IRREGULAR = {"person": "people", "shelf": "shelves"}


def forms(word):
    """The word and its plural, each part joined by a hyphen, a space, an underscore or nothing."""
    parts = re.split(r"[-\s_]+", word.lower().strip())
    last = parts[-1]
    plurals = [IRREGULAR[last]] if last in IRREGULAR else [last[:-1] + "ies"] if re.search(r"[^aeiou]y$", last) else [last + "s", last + "es"]
    return "|".join(r"[-\s_]?".join(map(re.escape, [*parts[:-1], end])) for end in [last, *plurals])


def count(word, texts):
    pat = re.compile(rf"(?<![a-z])(?:{forms(word)})(?![a-z])")
    n = [len(pat.findall(t)) for t in texts]
    return sum(n), sum(1 for x in n if x)


if __name__ == "__main__":
    sides = [[f.read_text(encoding="utf-8").lower() for f in c] for c in corpora(*map(Path, sys.argv[1:5]))]
    print(f"public {len(sides[0])} files, {sum(len(t.split()) for t in sides[0])} words; notes {len(sides[1])} files, {sum(len(t.split()) for t in sides[1])} words")
    for w in sys.argv[5:]:
        (a, fa), (b, fb) = (count(w, s) for s in sides)
        print(f"{w}|{a} / {fa}|{b} / {fb}")
