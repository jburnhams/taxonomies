"""Score the old-against-new test: python3 score.py [answers folder]. Rules in README.md, written before the run.

Answers are answers/<reader>/<task>-<version>-<order>.csv; a missing or unknown answer counts as a mistake.
"""
import csv, itertools, random, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
FOLDER = HERE / (sys.argv[1] if len(sys.argv) > 1 else "answers")
gone = (HERE / "dropped.txt").read_text().split() if (HERE / "dropped.txt").exists() else []
KEY = {r["id"]: r["key"] for t in ("choose", "use") for r in csv.DictReader(open(HERE / f"{t}.csv"), delimiter="|") if r["id"] not in gone}
TERMS = {r["key"] for r in csv.DictReader(open(HERE / "choose.csv"), delimiter="|")}  # every one of the 44 is a key
A = defaultdict(dict)  # (version, case) -> {(reader, order): answer}
for f in sorted(FOLDER.glob("*/*.csv")):
    task, version, order = f.stem.split("-")
    got = {r[0].strip(): r[1].strip().strip("`").lower() for r in csv.reader(open(f)) if len(r) > 1}
    want = [k for k in KEY if k[0] == {"choose": "a", "use": "b"}[task]]
    if miss := [k for k in want if k not in got]:
        print(f"{f.parent.name}/{f.name}: {len(miss)} unanswered")
    for k in want:
        a = got.get(k, "?")
        # an id that an entry only mentions (`truncation`) is not on offer: it says that none of the 44 fits
        A[version, k][f.parent.name, order] = "none" if task == "choose" and a not in TERMS and a != "?" else a
readers = sorted({r for d in A.values() for r, _ in d})


def wrong(v, k, only=None):
    x = [a != KEY[k] for (r, _), a in A[v, k].items() if only in (None, r)]
    return sum(x) / len(x)


def split(v, k):  # pairs of different readers with the same order, so a reader is not compared with itself
    p = [a != b for ((r, o), a), ((s, q), b) in itertools.combinations(A[v, k].items(), 2) if r != s and o == q]
    return sum(p) / len(p) if p else 0


def compare(f, v, cases):
    d = [f(v, k) - f("old", k) for k in cases]
    rng = random.Random(0)
    n = len(d)
    boot = sorted(sum(rng.choices(d, k=n)) / n for _ in range(10_000))
    return sum(d) / n, boot[250], boot[9749]


versions = [v for v in ("old", "new", "matched") if any(x == v for x, _ in A)]
assert versions, "no answers found"
sets = {"all": list(KEY), "choose": [k for k in KEY if k[0] == "a"], "use": [k for k in KEY if k[0] == "b"]}
for name, f in (("mistakes", wrong), ("disagreements", split)):
    for s, cases in sets.items():
        cases = [k for k in cases if all((v, k) in A for v in versions)]
        line = "  ".join(f"{v} {100 * sum(f(v, k) for k in cases) / len(cases):.1f}%" for v in versions)
        for v in versions[1:]:
            m, lo, hi = compare(f, v, cases)
            line += f"  | {v}-old {100 * m:+.1f} points ({100 * lo:+.1f} to {100 * hi:+.1f})"
        print(f"{name:13} {s:6} {len(cases)} cases  {line}")
print("\nmistakes by reader")
for r in readers:
    print(f"  {r:24}" + "  ".join(f"{v} {100 * sum(wrong(v, k, r) for k in KEY) / len(KEY):.1f}%" for v in versions))
print("\ncases most often missed, or that moved")
for k in sorted(KEY, key=lambda k: -max(wrong(v, k) for v in versions))[:25]:
    print(f"  {k} {KEY[k]:18}" + "  ".join(f"{v} {wrong(v, k):.2f}" for v in versions))
