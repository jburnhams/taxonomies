import subprocess, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from clusters import CLUSTERS
os.environ['ITEMS'] = 'items-hard'
jobs = [(c, r) for c in CLUSTERS for r in ('gneon', 'gcarbon') if not Path(f'../classify-hard/{c}/{r}.json').exists()]
def go(j):
    c, r = j
    p = subprocess.run(['python3', 'classify.py', c, r], capture_output=True, text=True, env=os.environ)
    print(c, r, 'ok' if p.returncode == 0 else p.stderr[-120:], flush=True)
with ThreadPoolExecutor(2) as ex: list(ex.map(go, jobs))
print('fill done')
