"""Round 1 only (superseded: run `../stage2-round-2/apply.py` after it, or it resets 207 labels). Final subject-group labels and the concepts file for pictures stage 2 (round 1).

Where the two drafting families (claude, gemini) agreed, their label stands; for the 38 where they differed the
drafting agent decided, the ids and labels being in `ADJ` below. Aliases are flashtap's tags.
"""
import csv, json, collections
ADJ = {4:"play-celebration",8:"tool-device",24:"play-celebration",29:"play-celebration",41:"play-celebration",60:"play-celebration",
75:"play-celebration",220:"play-celebration",260:"household-office",262:"food",335:"food",337:"household-office",465:"tool-device",
495:"clothing",510:"household-office",533:"tool-device",565:"household-office",600:"household-office",614:"tool-device",625:"tool-device",
628:"vehicle",642:"tool-device",655:"tool-device",659:"household-office",660:"tool-device",665:"household-office",703:"place",
713:"household-office",721:"place",736:"place",798:"place",826:"place",828:"tool-device",833:"clothing",887:"household-office",
888:"household-office",894:"clothing",898:"play-celebration"}
SENSE = json.load(open("senses.json")) if __import__("os").path.exists("senses.json") else {}
rows=list(csv.DictReader(open("../../concepts-snapshot.csv",encoding="utf-8")))
d=json.load(open("drafts.json")); c,g=d["claude"],d["gemini"]
out=[]
for r in rows:
    i=r["id"]
    assert c[i][0]==g[i][0] or int(i) in ADJ, f'{i} needs an adjudicated label'
    grp = ADJ[int(i)] if int(i) in ADJ else c[i][0]
    heading = SENSE.get(i, r["name"])
    near=[x for x in {c[i][2],g[i][2]} if x!="none"]
    out.append({"id":i,"name":r["name"],"heading":heading,"plural":r["plural"],"subject_group":grp,
                "aliases":r["tags"],"same_as_ids":" ".join(sorted(near)),"flashtap_category":r["category"]})
with open("../../concepts.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(collections.Counter(o["subject_group"] for o in out))
