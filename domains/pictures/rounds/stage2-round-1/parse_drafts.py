import json,csv,glob,re,collections
names={r["id"]:r["name"] for r in csv.DictReader(open("../../concepts-snapshot.csv"))}
cat={r["id"]:r["category"] for r in csv.DictReader(open("../../concepts-snapshot.csv"))}
def load(fam):
    out={}
    for n in range(7):
        raw=open(f"runs/draft-{fam}-{n}.raw.txt").read()
        j=json.loads(raw)
        text=j["result"] if fam=="claude" else j["candidates"][0]["content"]["parts"][0]["text"]
        for ln in text.splitlines():
            p=[x.strip() for x in ln.split(",")]
            if len(p)==4 and p[0].isdigit(): out[p[0]]=p[1:]
    return out
c,g=load("claude"),load("gemini")
print(len(c),len(g))
agree=sum(c[i][0]==g[i][0] for i in names if i in c and i in g); print("group agree",agree)
conf=collections.Counter((c[i][0],g[i][0]) for i in names if c[i][0]!=g[i][0]); print(conf.most_common(15))
json.dump({"claude":c,"gemini":g},open("drafts.json","w"))
