#!/usr/bin/env python3
"""Quoted probe items (method v1.1 M9 step 1): every item recommending-research has now that was
not in stage 1's population (commit 1b3f3bd), drawn by sample.py's own rules.

All new items are taken, not picked for a value, so the probe round does not tell raters
which value it is testing. Usage: python3 probes/quote.py <recommending-research now> <recommending-research at 1b3f3bd>
"""
import csv, difflib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sample import sources, findings  # noqa: E402

now, old = Path(sys.argv[1]), Path(sys.argv[2])
seen = {(k, t) for k, t, _ in list(sources(old)) + list(findings(old))}
# Only new folders and new bullets count. A source folder that existed is not new even if its
# summary changed; a finding that is a light edit of one in the same doc (ratio >= 0.8, well
# above two different bullets under one heading) is the old item reworded, so it is not new either.
seen_from = {f for _, _, f in sources(old)}
old_findings: dict[str, list[str]] = {}
for _, t, f in findings(old):
    old_findings.setdefault(f, []).append(t)


def edited(t, f):
    return any(difflib.SequenceMatcher(None, t, o).ratio() >= 0.8 for o in old_findings.get(f, []))


new = [x for x in list(sources(now)) + list(findings(now))
       if (x[0], x[1]) not in seen
       and not (x[0] == "source" and x[2] in seen_from)
       and not (x[0] == "finding" and edited(x[1], x[2]))]
w = csv.writer(sys.stdout)
w.writerow(["id", "item", "kind", "from"])
for i, (k, t, f) in enumerate(new, 1):
    w.writerow([f"q{i:02d}", t, k, f])
print(f"{len(new)} new items", file=sys.stderr)
