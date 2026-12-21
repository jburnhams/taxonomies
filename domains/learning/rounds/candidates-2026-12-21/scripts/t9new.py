"""T9 name test for the 2026-12-21 intake: new learning candidates (frames a and b) and new agents labels (frame c).
One label per fresh session, no definitions; guesses scored by Claude Opus against key ideas written here beforehand.
Run from scripts/: python3 t9new.py"""
import json, re, random
from concurrent.futures import ThreadPoolExecutor
import lib
from t9new_consts import KI, T  # key ideas and prompts live in one place, shared with t9alt.py
LABELS = {  # label -> frames
 **{l: "ab" for l in "quadrilateral pentagon".split()},
 **{l: "ab" for l in "item generator|template revision|template input|word list|scaffolding stage|template role|template overlay|parametric manipulative".split("|")},
 **{l: "c" for l in "artifact|artifact revision|starter|acceptance policy|kill switch|effort level".split("|")},
}
ALTS = {"starter": ["artifact starter", "starting artifact", "first-draft source"]}
for a in ALTS["starter"]: KI[a] = KI["starter"]; LABELS[a] = "c"
READERS = ["claude", "neon", "opencode"]
jobs = [(r, l, f) for r in READERS for l, fs in LABELS.items() for f in fs]
def one(j):
    r, l, f = j
    a, rec, raw = lib.call(r, T[f].replace("{label}", l))
    return dict(reader=r, label=l, frame=f, guess=a.strip(), model=rec["model"], date_utc=rec["date_utc"], prompt_sha256=rec["prompt_sha256"])
with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, jobs))
json.dump(res, open("../t9/guesses.json", "w"), indent=1, ensure_ascii=False)
random.seed(21); lines = []; key = {}; groups = {}
for x in res: groups.setdefault((x["label"], x["frame"]), []).append(x)
for (l, f), xs in groups.items():
    random.shuffle(xs); lines.append(f"## {l}|{f}\nKey idea: {KI[l]}")
    for n, x in enumerate(xs): L = "ABCDEFG"[n]; key[(l, f, L)] = x["reader"]; lines.append(f"{L}: {x['guess']}")
    lines.append("")
p = ("You score name-test guesses. Each label has a key idea, written beforehand, and guesses made from the label alone. Score each guess clear / partial / missed (clear: conveys the key idea; partial: related, narrower, broader or a plausible other sense; missed: a different meaning). Reason at most 15 words. Reply with only JSON: heading (as written after `## `) -> {letter: [score, reason]}.\n\n" + "\n".join(lines))
a, rec, raw = lib.call("claude-opus", p)
a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip(); d = json.loads(a)
out = {}
for (l, f, L), r in key.items():
    v = d[f"{l}|{f}"][L]; out.setdefault(f"{l}|{f}", {})[r] = {"score": v[0], "why": v[-1]}
json.dump(out, open("../t9/scores.json", "w"), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, {r: x["score"] for r, x in v.items()})
