import json, re, sys
from concurrent.futures import ThreadPoolExecutor
import lib
KI = {"lesson": "A short spoken non-fiction text stating a few claims or explaining one idea, from which exercises are generated (not a class period)",
 "story": "A short invented text of events and characters, from which read-aloud exercises are generated",
 "read-aloud-text": "A short text spoken to a learner who does not read it (a story or a lesson), from which exercises are derived",
 "claim": "One true statement in a lesson that the learner is meant to keep, with its source",
 "diagram-brief": "A written description of a diagram wanted, precise enough for an agent to draw it and a judge to check it"}
LABELS = {"lesson": ["lesson", "spoken lesson", "read-aloud lesson"], "story": ["story", "read-aloud story"], "read-aloud-text": ["read-aloud text"],
 "claim": ["claim", "lesson claim", "key claim"], "diagram-brief": ["diagram brief"]}
T = open('t9-prompt-template.md').read(); TB = open('t9-prompt-template-b.md').read()
jobs = [(r, i, l, f) for r in ['claude', 'neon', 'opencode'] for i, ls in LABELS.items() for l in ls for f in 'ab']
def one(j):
    r, i, l, f = j
    a, rec, raw = lib.call(r, (T if f == 'a' else TB).replace('{label}', l))
    return dict(reader=r, id=i, label=l, frame=f, guess=a.strip(), model=rec['model'], date_utc=rec['date_utc'])
with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, jobs))
json.dump(res, open('../t9/newterms-guesses.json', 'w'), indent=1, ensure_ascii=False)
# grade
import random
random.seed(5); lines = []; key = {}
groups = {}
for x in res: groups.setdefault((x['id'], x['label'], x['frame']), []).append(x)
for (i, l, f), xs in groups.items():
    random.shuffle(xs); lines.append(f"## {i}|{l}|{f}\nKey idea: {KI[i]}")
    for n, x in enumerate(xs): L = 'ABCDEFG'[n]; key[(i, l, f, L)] = x['reader']; lines.append(f"{L}: {x['guess']}")
    lines.append('')
p = ("You score name-test guesses. Each label has a key idea, written beforehand, and guesses made from the label alone. Score each guess clear / partial / missed (clear: conveys the key idea; partial: related, narrower, broader or a plausible other sense; missed: a different meaning). Reason at most 15 words. Reply with only JSON: heading (as written after `## `) -> {letter: [score, reason]}.\n\n" + "\n".join(lines))
a, rec, raw = lib.call('claude-opus', p)
a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip(); d = json.loads(a)
out = {}
for (i, l, f, L), r in key.items():
    v = d[f'{i}|{l}|{f}'][L]; out.setdefault(f'{i}|{l}|{f}', {})[r] = {'score': v[0], 'why': v[-1]}
json.dump(out, open('../t9/newterms-scores.json', 'w'), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, {r: x['score'] for r, x in v.items()})
