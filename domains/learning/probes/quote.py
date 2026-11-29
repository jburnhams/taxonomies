#!/usr/bin/env python3
"""Quoted probe items (method v1.1 M9 step 1): every item learning-research has now that was
not in stage 1's population (commit d6e1959), drawn by sample.py's own rules.

All new items are taken, not picked for a value, so the probe round does not tell raters
which value it is testing. Usage: python3 probes/quote.py <learning-research now> <learning-research at d6e1959>
"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sample import sources, findings  # noqa: E402

now, old = Path(sys.argv[1]), Path(sys.argv[2])
seen = {(k, t) for k, t, _ in list(sources(old)) + list(findings(old))}
# a finding whose text was edited after d6e1959 is not new; only new folders and new bullets count
seen_from = {f for _, _, f in sources(old)}
new = [x for x in list(sources(now)) + list(findings(now)) if (x[0], x[1]) not in seen and not (x[0] == "source" and x[2] in seen_from)]
w = csv.writer(sys.stdout)
w.writerow(["id", "item", "kind", "from"])
for i, (k, t, f) in enumerate(new, 1):
    w.writerow([f"q{i:02d}", t, k, f])
print(f"{len(new)} new items", file=sys.stderr)
