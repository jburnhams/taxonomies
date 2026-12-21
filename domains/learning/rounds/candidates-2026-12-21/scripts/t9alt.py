"""Alternative labels for `template role` (missed by 2 of 3 readers in frame a). Same method as t9new.py."""
import json, re, random
from concurrent.futures import ThreadPoolExecutor
import lib
from t9new_consts import T, KI
ALTS = ["template scheduling role", "template use", "template purpose"]
key = KI["template role"]
jobs = [(r, l) for r in ["claude", "neon", "opencode"] for l in ALTS]
def one(j):
    r, l = j
    a, rec, raw = lib.call(r, T["a"].replace("{label}", l))
    return dict(reader=r, label=l, guess=a.strip(), model=rec["model"], date_utc=rec["date_utc"])
with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, jobs))
json.dump(res, open("../t9/alt-template-role-guesses.json", "w"), indent=1, ensure_ascii=False)
random.seed(22); lines = []; k = {}
for l in ALTS:
    xs = [x for x in res if x["label"] == l]; random.shuffle(xs); lines.append(f"## {l}\nKey idea: {key}")
    for n, x in enumerate(xs): L = "ABC"[n]; k[(l, L)] = x["reader"]; lines.append(f"{L}: {x['guess']}")
    lines.append("")
p = ("You score name-test guesses. Each label has a key idea, written beforehand, and guesses made from the label alone. Score each guess clear / partial / missed (clear: conveys the key idea; partial: related, narrower, broader or a plausible other sense; missed: a different meaning). Reason at most 15 words. Reply with only JSON: heading -> {letter: [score, reason]}.\n\n" + "\n".join(lines))
a, rec, raw = lib.call("claude-opus", p)
d = json.loads(re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip())
out = {}
for (l, L), r in k.items(): v = d[l][L]; out.setdefault(l, {})[r] = {"score": v[0], "why": v[-1]}
json.dump(out, open("../t9/alt-template-role-scores.json", "w"), indent=1, ensure_ascii=False)
for l, v in out.items(): print(l, {r: x["score"] for r, x in v.items()})
