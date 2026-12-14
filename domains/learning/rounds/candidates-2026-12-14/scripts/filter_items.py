"""Mechanical guard on drafted probe items: no label or alias in an item, and no run of 4+ words shared with any
definition, scope, example or near miss the raters will see (check_round's leakage rule). Writes items/items-<cluster>.json."""
import json, os, re, sys
IT = os.environ.get('ITEMS', 'items')
from pathlib import Path
from clusters import CLUSTERS
G = {r['id']: r for r in json.load(open('glossary-all.json'))}
CONTEXT = {"structure": "parameter-dimension parameter-scope difficulty-step progression curriculum-mapping learner-state pacing-gate prerequisite".split()}
def words(t): return re.findall(r"[a-z0-9]+", t.lower().replace("’", "'"))
def stem(w): return w[:-1] if w.endswith('s') and len(w) > 3 else w
def label(r): return re.sub(r' \(`.*', '', r['heading'])
def names(i):
    r = G[i]; out = {label(r).lower()}
    for a in re.split(r'[;,]', r['Aliases']):
        a = a.strip().strip('"“”').lower()
        if a and not a.startswith('"'): out.add(a)
    return out
def run(a, b):
    best = 0; sb = set(tuple(b[k:k+4]) for k in range(len(b)-3))
    n = 0
    for k in range(len(a)-3):
        if tuple(a[k:k+4]) in sb: return 4
    return 0
report = {}
for name, ids in CLUSTERS.items():
    p = Path(f'../{IT}/draft-{name}.json')
    if not p.exists(): continue
    items = json.load(open(p))
    seen = ids + CONTEXT.get(name, [])
    corpus = {}
    for i in seen:
        r = G[i]; corpus[i] = words(' '.join([r['Definition'], r['Scope'], r['Example'], r['Near miss']]))
    keep = []; drop = []
    for it in items:
        why = None
        w = words(it['text']); ws = [stem(x) for x in w]; joined = ' ' + ' '.join(ws) + ' '
        for i in {it['term'], it['belongs_to']} - {'none'}:
            if i not in G: continue
            for n in names(i):
                nw = ' '.join(stem(x) for x in words(n))
                if nw and ' ' + nw + ' ' in joined and (len(nw) > 3):
                    why = f'contains the name of {i}: {n}'
        if not why:
            for i, c in corpus.items():
                if run(w, c): why = f'4+ words shared with {i}'; break
        if it['belongs_to'] != 'none' and it['belongs_to'] not in seen: why = 'belongs_to not in the group'
        (drop if why else keep).append(dict(it, why=why) if why else it)
    report[name] = (len(items), len(keep), drop)
    json.dump(keep, open(f'../{IT}/items-{name}.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(drop, open(f'../{IT}/dropped-{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(items), 'kept', len(keep), 'dropped', len(drop))
