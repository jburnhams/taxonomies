import json, os, sys, csv, collections
IT = os.environ.get('ITEMS', 'items'); CL = 'classify' if IT == 'items' else 'classify-hard'; SUF = '' if IT == 'items' else '-hard'
from pathlib import Path
from clusters import CLUSTERS
READERS = ['claude', 'gneon', 'gcarbon', 'opencode', 'neon', 'carbon']
def load(c):
    d = Path(f'../{CL}/{c}')
    if not (d / 'items.json').exists(): return None
    items = json.load(open(d / 'items.json')); ans = {}
    for r in READERS:
        f = d / f'{r}.answer.md'
        if f.exists():
            ans[r] = {l.split(',', 1)[0]: l.strip().split(',', 1)[1].strip() for l in f.read_text().splitlines()[1:] if ',' in l}
    return items, ans
def fleiss(rows, cats):
    n = len(rows[0]); N = len(rows)
    pj = collections.Counter(x for r in rows for x in r)
    pe = sum((v / (N * n)) ** 2 for v in pj.values())
    P = sum((sum(c * c for c in collections.Counter(r).values()) - n) / (n * (n - 1)) for r in rows) / N
    return (P - pe) / (1 - pe) if pe < 1 else 1.0
summary = {}; probs = []
for c in CLUSTERS:
    x = load(c)
    if not x: continue
    items, ans = x; rs = [r for r in READERS if r in ans]
    gold = {i['id']: i['belongs_to'] for i in items}
    acc = {r: sum(ans[r].get(i) == g for i, g in gold.items()) / len(gold) for r in rs}
    rows = [[ans[r].get(i, '?') for r in rs] for i in gold]
    k = fleiss(rows, None) if len(rs) >= 3 else None
    unan = sum(len(set(r)) == 1 for r in rows)
    maj_ok = 0
    for i, g in gold.items():
        votes = collections.Counter(ans[r].get(i) for r in rs)
        if votes.most_common(1)[0][0] == g and votes.most_common(1)[0][1] > len(rs) / 2: maj_ok += 1
    summary[c] = dict(n=len(items), raters=rs, accuracy={r: round(a, 3) for r, a in acc.items()}, fleiss=None if k is None else round(k, 3), unanimous=unan, majority_correct=maj_ok)
    for it in items:
        votes = {r: ans[r].get(it['id']) for r in rs}
        if any(v != it['belongs_to'] for v in votes.values()):
            probs.append(dict(cluster=c, id=it['id'], term=it['term'], kind=it['kind'], gold=it['belongs_to'], text=it['text'], votes=votes))
json.dump(summary, open(f'../classify-summary{SUF}.json', 'w'), indent=1)
json.dump(probs, open(f'../classify-disagreements{SUF}.json', 'w'), indent=1, ensure_ascii=False)
for c, s in summary.items(): print(c, s)
print(len(probs), 'items with any miss')
