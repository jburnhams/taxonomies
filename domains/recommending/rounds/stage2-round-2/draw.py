# Usage, from this folder: python3 draw.py CANDIDATES.csv  (writes items.csv and key.csv here).
# CANDIDATES.csv has no header: number,sentence,repo/path. The numbers are the keys below. It was made by splitting into
# sentences recommending-research 682ac3f (design/engine.md, design/flashtap-next-activity.md, rec-elearning.md,
# rec-children-safeguards.md), learning-research design/flashtap-changes.md and Flashtap's docs, keeping those of 8 to 45
# words with a decision keyword, shuffled with seed 3307. items.csv holds the verbatim result.
import csv, random, re, sys
from pathlib import Path
cur, rec, lea, gro, fix = "curriculum-call","recommender-call","learner-call","grown-up-call","fixed-safeguard"
A,S_,N,D = "per-answer","per-session","overnight","on-review"
cand={r[0]:(r[1],r[2]) for r in csv.reader(open(sys.argv[1]))}
extra={
"208":("Still failing at the lowest step (`skip_wrong` of the last `skip_window` answers there, 3 of 4): skip it, and move on.","flashtap/docs/player.md"),
"211":("A grown-up can clear it on Flashtap and the next sync resets it.","flashtap/docs/player.md"),
"218":("Every few rounds Play shows three faces after the answer (`POST /api/attempts/{event_id}/rating`, once, skippable).","flashtap/docs/implementation-plan.md"),
"228":("Write a short data protection note (DPIA-style) in `docs/` saying the engine's profiling is intrinsic, what is stored (nickname, attempts), and offering a grown-up's \"fixed order\" setting.","learning-research/learning-safety-privacy.md"),
"233":("Cheers name what was right; no reward for a tap that is not an answer.","learning-research/learning-motivation.md"),
"234":("Stopping is always one tap and keeps progress; nothing pulls a child back.","learning-research/learning-motivation.md"),
}
cand.update(extra)
key={
"0":(cur,N),"20":(cur,A),"80":(cur,A),"84":(cur,A),"122":(cur,N),"88":(cur,A),"15":(cur,N),"208":(cur,A),
"7":(rec,D),"18":(rec,A),"61":(rec,N),"68":(rec,A),"74":(rec,A),"1":(rec,A),"76":(rec,N),"81":(rec,D),"26":(rec,A),
"218":(lea,A),"49":(lea,A),"78":(lea,A),
"73":(gro,S_),"109":(gro,S_),"228":(gro,S_),"56":(gro,S_),"211":(gro,N),
"67":(fix,D),"71":(fix,D),"121":(fix,D),"45":(fix,D),"98":(fix,D),"108":(fix,D),"16":(fix,D),"234":(fix,D),"233":(fix,D),"60":(fix,D),
"53":(cur,A),"120":(rec,D),
}
items=[(cand[k][0],cand[k][1],v) for k,v in key.items()]
random.Random(3308).shuffle(items)
with open("items.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","item","from"])
    for i,(t,src,_) in enumerate(items,1): w.writerow([f"q{i:02d}",t,src])
with open("key.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","owner","cadence"])
    for i,(_,_,v) in enumerate(items,1): w.writerow([f"q{i:02d}",*v])
print(len(items))
