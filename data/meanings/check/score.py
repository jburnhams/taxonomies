"""Compare our meanings with two readers from other model families: python3 score.py [rest]. Writes doubts.csv or doubts-rest.csv."""
import csv, glob, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
REST = sys.argv[1:] == ["rest"]
rows = list(csv.DictReader(open(HERE / ("rest.csv" if REST else "sample.csv"))))
got = defaultdict(dict)
for f in glob.glob(str(HERE / f"readers/*/{'rest' if REST else 'part'}-*.csv")):
    for r in csv.DictReader(open(f)):
        got[Path(f).parent.name][r["id"]] = (r["answer"].strip(), (r["also"] or "").split())
names = sorted(got)
MEANING = {r["id"]: r["definition"] for r in csv.DictReader(open(HERE.parent / "meanings.csv"))}
tally, doubts = defaultdict(Counter), []
for r in rows:
    ids = dict(x.split("=") for x in r["letters"].split())
    a = [(ids.get(got[n][r["n"]][0], "none"), [ids.get(x) for x in got[n][r["n"]][1]]) for n in names]
    main = [m == r["ours"] for m, _ in a]
    near = [r["ours"] in [m, *also] for m, also in a]
    k = "both agree" if all(main) else "one agrees" if any(main) else "both differ, one calls ours as good" if any(near) else "both differ, same answer" if a[0][0] == a[1][0] else "both differ, two answers"
    for s in ((r["list"], r["settled_by"]), "total"):
        tally[s][k] += 1
    if not any(main):
        doubts.append([r["list"], r["id"], r["label"], r["settled_by"], k, r["ours"], *[m for m, _ in a]])
print(names)
for s, c in tally.items():
    print(s, sum(c.values()), dict(c))
with open(HERE / ("doubts-rest.csv" if REST else "doubts.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["list", "id", "label", "settled_by", "result", "ours", *names])
    w.writerows(doubts)
