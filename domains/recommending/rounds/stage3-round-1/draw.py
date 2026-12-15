import re, random, csv, sys
from pathlib import Path
srcs=[("github/recommending-research","design/inputs/framework-v0.1.md",("10.2 Video library","10.4 Early-years")),
("github/recommending-research","rec-item-representation.md",None),("github/recommending-research","rec-implicit-signals.md",None),
("github/recommending-research","rec-outcomes.md",None),("github/recommending-research","design/engine.md",None),
("tubes-engine","src/tubes/viewing.py",None),("tubes-engine","src/tubes/upnext.py",None),("tubes-engine","docs/overview.md",None)]
kw=re.compile(r"\b(video|videos|audiobook|audiobooks|book|books|channel|episode|series|narrator|edition|recording|row|surface|home|search|continue|up next|resum\w*|watch\w*|listen\w*|playback|follow\w*|subscri\w*|popular\w*|chapter|segment|season|autoplay|catalogue)\b",re.I)
out=[]
for repo,f,span in srcs:
    t=Path(repo,f).read_text(encoding="utf-8")
    if span:
        a=t.index("## "+span[0]); b=t.index("## "+span[1]); t=t[a:b]
    for line in t.split("\n"):
        line=line.strip()
        if line.startswith("|"):
            cells=[c.strip() for c in line.strip("|").split("|")]
            if len(cells)==3 and cells[0] not in("Surface","---","---|---|---") and not set(cells[0])<=set("-"): line=f"{cells[0]}: {cells[1]}. Ranking emphasis: {cells[2]}."
            else: continue
        line=re.sub(r"^(- |\d+\. |#+ )","",line); line=re.sub(r"\[([^\]]+)\]\([^)]*\)",r"\1",line).replace("**","")
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z])",line):
            if 8<=len(s.split())<=45 and kw.search(s) and s[0].isupper() and s.rstrip().endswith((".",";")):
                out.append((s.rstrip(";"),f"{repo.split('/')[-1].replace('tubes-engine','tubes')}/{f}"))
random.Random(4401).shuffle(out)
w=csv.writer(open(sys.argv[1],"w",encoding="utf-8"))
for i,(s,f) in enumerate(out): w.writerow([i,s,f])
print(len(out))
