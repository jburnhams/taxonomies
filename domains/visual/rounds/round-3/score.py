#!/usr/bin/env python3
"""Score the probe round: judges' shortlist (two of three faithful and plain), then each shortlisted
probe's majority value (M5) on its target's facet, and the totals per thin value across rounds 1-3."""
import csv, collections
from pathlib import Path
H = Path(__file__).parent
D = H.parent.parent
FACET = {"detection": "task", "same-capture": "grounding", "population-only": "grounding",
         "real-photos": "evidence", "theory": "evidence"}
R = ("claude", "openai", "gemini")


def load(p):
    return {r["id"]: r for r in csv.DictReader(open(p))}


drafts = load(D / "probes/drafts.csv")
key = {r["id"]: r["source_id"] for r in csv.DictReader(open(D / "probes/round-3-key.csv"))}
J = {j: load(D / f"probes/judgements/{j}.csv") for j in R}
short = {d for d in drafts if sum(J[j][d]["faithful"] == "yes" and J[j][d]["plain"] == "yes" for j in R) >= 2}
print(f"shortlist: {len(short)} of {len(drafts)}")


def majority(rows, i, f):
    v, n = collections.Counter(rows[r][i][f] for r in R).most_common(1)[0]
    return (v if n >= 2 else "SPLIT"), n


A = {r: load(H / f"answers/{r}.csv") for r in R}
passed = collections.Counter()
for p, d in sorted(key.items(), key=lambda x: x[1]):
    r = drafts[d]
    v, n = majority(A, p, FACET[r["target"]])
    ok = (v == r["target"]) if r["kind"] == "target" else (v not in (r["target"], "SPLIT"))
    if d in short and r["kind"] == "target" and ok:
        passed[r["target"]] += 1
    print(f"{d} {p} {r['kind']:6} {r['target']:15} short={'y' if d in short else 'n'} "
          f"{'/'.join(A[x][p][FACET[r['target']]] for x in R):50} {'pass' if ok else 'FAIL'}")

print("\nvalue | rounds 1-2 | probes passed | total")
for t, f in FACET.items():
    before = 0
    for rd in ("round-1", "round-2"):
        B = {r: load(H.parent / rd / f"answers/{r}.csv") for r in R}
        before += sum(majority(B, i, f)[0] == t for i in B["claude"])
    print(f"{t} | {before} | {passed[t]} | {before + passed[t]}")
