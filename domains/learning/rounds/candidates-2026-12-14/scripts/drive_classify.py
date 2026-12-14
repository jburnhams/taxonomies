import subprocess, sys, time, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from clusters import CLUSTERS
READERS = sys.argv[1:]
def go(name):
    while not Path(f'../items/draft-{name}.json').exists(): time.sleep(20)
    subprocess.run(['python3', 'filter_items.py'], capture_output=True)
    if all(Path(f'../classify/{name}/{r}.json').exists() for r in READERS): return name
    r = subprocess.run(['python3', 'classify.py', name] + READERS, capture_output=True, text=True)
    print(name, r.stdout.strip().replace('\n', '; '), r.stderr[-300:], flush=True)
    return name
with ThreadPoolExecutor(3) as ex: list(ex.map(go, CLUSTERS))
print('all done')
