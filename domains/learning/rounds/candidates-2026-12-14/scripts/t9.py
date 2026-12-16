"""T9 name test: one label per fresh session, no definitions. Usage: t9.py READER [WORKERS]"""
import json, re, sys, hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
reader = sys.argv[1]; workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
frame = sys.argv[3] if len(sys.argv) > 3 else 'a'
prefix = '' if frame == 'a' else 'b-'
c = json.load(open('candidates.json'))
TEMPLATE = open('t9-prompt-template.md' if frame == 'a' else 't9-prompt-template-b.md').read()
out = Path(f'../t9/{prefix}{reader}.jsonl')
done = {json.loads(l)['id'] for l in out.open()} if out.exists() else set()
def one(r):
    label = re.sub(r' \(`.*', '', r['heading'])
    p = TEMPLATE.replace('{label}', label)
    a, rec, raw = lib.call(reader, p)
    return dict(id=r['id'], label=label, guess=a.strip(), prompt_sha256=rec['prompt_sha256'], model=rec['model'], date_utc=rec['date_utc'], _rec=rec)
todo = [r for r in c if r['id'] not in done]
with ThreadPoolExecutor(workers) as ex, out.open('a') as f:
    for res in ex.map(one, todo):
        rec = res.pop('_rec')
        if not (Path('../t9') / f'{prefix}{reader}.run.json').exists():
            Path('../t9').joinpath(f'{prefix}{reader}.run.json').write_text(json.dumps(rec, indent=2) + '\n')
        f.write(json.dumps(res, ensure_ascii=False) + '\n'); f.flush()
print(reader, 'done', len(todo))
