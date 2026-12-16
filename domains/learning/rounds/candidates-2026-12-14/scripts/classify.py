"""Probe round: raters sort each cluster's items into the cluster's terms (definitions in view) or `none`.
Usage: classify.py CLUSTER READER [READER...]   Writes classify/<cluster>/<reader>.csv, prompts and run records."""
import csv, io, json, os, random, re, sys
IT = os.environ.get('ITEMS', 'items'); CL = 'classify' if IT == 'items' else 'classify-hard'
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
from clusters import CLUSTERS
G = {r['id']: r for r in json.load(open('glossary-all.json'))}
CONTEXT = {"structure": "parameter-dimension parameter-scope difficulty-step progression curriculum-mapping learner-state pacing-gate prerequisite".split()}
def label(r): return re.sub(r' \(`.*', '', r['heading'])
def build(cluster, seed):
    ids = CLUSTERS[cluster] + CONTEXT.get(cluster, [])
    rng = random.Random(seed); order = ids[:]; rng.shuffle(order)
    items = json.load(open(f'../{IT}/items-{cluster}.json'))
    for n, it in enumerate(items): it['id'] = f'{cluster[:3]}{n+1:03d}'
    shuf = items[:]; random.Random(seed + 1).shuffle(shuf)
    terms = "\n".join(f"### `{i}`\n- **Definition**: {G[i]['Definition']}\n- **Scope**: {G[i]['Scope']}\n- **Near miss**: {G[i]['Near miss']}\n" for i in order)
    lst = "\n".join(f"{it['id']}: {it['text']}" for it in shuf)
    p = (f"# Probe round: {cluster}\n\nClassify each item into **exactly one** of the {len(ids)} terms below (use the term's id exactly as written), or `none` if no term fits. "
         "Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).\n\n## Terms\n\n" + terms + "\n## Items\n\n" + lst + "\n")
    return items, p, ids
def run(cluster, reader):
    seed = {'claude': 11, 'neon': 12, 'carbon': 13, 'free': 14, 'claude-opus': 15, 'openai': 16, 'opencode': 17, 'gneon': 18, 'gcarbon': 19}[reader] + sum(map(ord, cluster))
    items, p, ids = build(cluster, seed)
    d = Path(f'../{CL}/{cluster}'); d.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):
        a, rec, raw = lib.call(reader, p)
        a = re.sub(r"^```(?:csv)?|```$", "", a.strip(), flags=re.M).strip()
        rows = list(csv.reader(io.StringIO(a)))
        got = {r[0].strip(): r[1].strip().strip('`') for r in rows[1:] if len(r) >= 2}
        if all(it['id'] in got for it in items): break
    else:
        raise RuntimeError(f'{cluster}/{reader}: incomplete answer')
    lib.save(d, reader, p, "id,term\n" + "\n".join(f"{it['id']},{got[it['id']]}" for it in items), rec, raw)
    json.dump(items, open(d / 'items.json', 'w'), indent=1, ensure_ascii=False)
    return cluster, reader
if __name__ == '__main__':
    cluster = sys.argv[1]; readers = sys.argv[2:]
    with ThreadPoolExecutor(len(readers)) as ex:
        for c, r in ex.map(lambda r: run(cluster, r), readers): print('done', c, r)
