import json, random, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
frame = sys.argv[1]; readers = sys.argv[2:]
K = json.load(open('../keyideas/keyideas.json'))
G = {}
for r in readers:
    for l in open(f'../t9/alt-{frame}-{r}.jsonl'):
        d = json.loads(l); G.setdefault((d['id'], d['label']), {})[r] = d
out = Path(f'../t9/alt-{frame}-scores.json')
scores = json.load(open(out)) if out.exists() else {}
keys = [k for k in G if f'{k[0]}|{k[1]}' not in scores]
def batch1(chunk):
    rng = random.Random(7 + len(chunk)); lines = []; key = {}
    for (i, lab) in chunk:
        rs = list(G[(i, lab)]); rng.shuffle(rs)
        lines.append(f"## {i}|{lab}  (label: {lab})\nKey idea: {K[i]}")
        for n, r in enumerate(rs):
            L = 'ABCDEFGH'[n]; key[(i, lab, L)] = r; lines.append(f"{L}: {G[(i, lab)][r]['guess']}")
        lines.append('')
    p = ("You score name-test guesses. Each label below has a key idea, written beforehand, and several guesses a reader made from the label alone (no definition). "
         "Score each guess `clear` (conveys the key idea, even if worded differently or with extra detail that does not contradict it), `partial` (a related but narrower, broader or shifted sense; only part of the key idea; or a plausible different sense of the word) or `missed` (a different meaning, or it contradicts the key idea). Reason: at most 15 words.\n"
         "Reply with only JSON: an object mapping each heading (the text after `## ` up to the two spaces, as written, e.g. `face|face of a shape`) to an object mapping each guess letter to [score, reason].\n\n" + "\n".join(lines))
    a, rec, raw = lib.call("claude-opus", p)
    a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip(); d = json.loads(a); res = {}
    for (i, lab, L), r in key.items():
        v = d[f'{i}|{lab}'][L]; s, why = (v['score'], v.get('reason', '')) if isinstance(v, dict) else (v[0], v[-1] if len(v) > 1 else '')
        assert s in ('clear', 'partial', 'missed'); res.setdefault(f'{i}|{lab}', {})[r] = {'score': s, 'why': why}
    return res
def batch(c):
    for _ in range(4):
        try: return batch1(c)
        except (KeyError, AssertionError, ValueError, TypeError): pass
    raise RuntimeError('grader failing')
chunks = [keys[i:i+12] for i in range(0, len(keys), 12)]
with ThreadPoolExecutor(3) as ex:
    for res in ex.map(batch, chunks): scores.update(res); json.dump(scores, open(out, 'w'), indent=1, ensure_ascii=False)
print('scored', len(keys))
