"""Relabel the 207 concepts of the two split groups (round 2). Where Claude and OpenAI agreed (188), that stands; the
other 19 are decided by the drafting agent (ADJ). Writes ../../concepts.csv."""
import csv, json
ADJ = {4:"party-festival",32:"sport",43:"home",67:"toy-game",78:"home",84:"home",86:"home",426:"toy-game",447:"home",457:"party-festival",
470:"party-festival",497:"home",506:"home",583:"office",611:"office",616:"home",686:"home",697:"tool-device",888:"home"}
A = json.load(open("drafts.json")); c, o = A["claude"], A["openai"]
rows = list(csv.DictReader(open("../../concepts.csv"))); n = 0
for r in rows:
    i = r["id"]
    if i in c:
        r["subject_group"] = c[i] if c[i] == o[i] else ADJ[int(i)]; n += 1
with open("../../concepts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections; print(n, sorted(collections.Counter(r["subject_group"] for r in rows).items()))
