"""T9 (frame a) on alternative labels for the terms read as missed. Usage: t9alt.py READER [frame]. Output t9/alt-<frame>-<reader>.jsonl"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
reader = sys.argv[1]; frame = sys.argv[2] if len(sys.argv) > 2 else 'a'
T = open('t9-prompt-template.md' if frame == 'a' else 't9-prompt-template-b.md').read()
alts = json.load(open(sys.argv[3] if len(sys.argv) > 3 else 'alts.json'))
out = Path(f'../t9/alt-{frame}-{reader}.jsonl')
done = {(json.loads(l)['id'], json.loads(l)['label']) for l in out.open()} if out.exists() else set()
todo = [(i, a) for i, v in alts.items() for a in v if (i, a) not in done]
def one(t):
    i, a = t
    ans, rec, raw = lib.call(reader, T.replace('{label}', a))
    return dict(id=i, label=a, guess=ans.strip(), model=rec['model'], prompt_sha256=rec['prompt_sha256'], date_utc=rec['date_utc'])
with ThreadPoolExecutor(5) as ex, out.open('a') as f:
    for r in ex.map(one, todo): f.write(json.dumps(r, ensure_ascii=False) + '\n'); f.flush()
print(reader, frame, len(todo))
