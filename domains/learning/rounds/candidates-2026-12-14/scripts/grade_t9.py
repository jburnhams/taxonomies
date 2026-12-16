"""Score T9 guesses against the key ideas (fixed before any guess was read). The grader sees guesses with the
reader hidden and in shuffled order. Usage: grade_t9.py READER... """
import json, random, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
prefix = 'b-' if sys.argv[1] == 'b' else ''
readers = sys.argv[2:] if sys.argv[1] == 'b' else sys.argv[1:]
K = json.load(open('../keyideas/keyideas.json'))
G = {}
for r in readers:
    p = Path(f'../t9/{prefix}{r}.jsonl')
    for l in p.open():
        d = json.loads(l); G.setdefault(d['id'], {})[r] = d
out = Path(f'../t9/{prefix}scores.json')
scores = json.load(open(out)) if out.exists() else {}
ids = [i for i in K if i in G and any(r not in scores.get(i, {}) for r in G[i])]
def batch(chunk):
    for attempt in range(4):
        try:
            return batch1(chunk)
        except (KeyError, AssertionError, ValueError, TypeError):
            continue
    raise RuntimeError('grader kept failing')
def batch1(chunk):
    rng = random.Random(20261214 + len(chunk) + hash(chunk[0]) % 1000)
    lines = []; key = {}
    for i in chunk:
        rs = [r for r in G[i] if r not in scores.get(i, {})]
        rng.shuffle(rs)
        lab = re.sub(r'\s*\(.*','',G[i][rs[0]]['label'])
        lines.append(f"## {i}  (label: {G[i][rs[0]]['label']})\nKey idea: {K[i]}")
        for n, r in enumerate(rs):
            letter = 'ABCDEFGH'[n]; key[(i, letter)] = r
            lines.append(f"{letter}: {G[i][r]['guess']}")
        lines.append('')
    prompt = ("You score name-test guesses. Each term below has a key idea, written beforehand, and several guesses a reader made from the label alone (no definition). "
              "Score each guess `clear` (conveys the key idea, even if worded differently or with extra detail that does not contradict it), `partial` (a related but narrower, broader or shifted sense; or only part of the key idea; or a plausible different sense of the word) or `missed` (a different meaning, or it contradicts the key idea). Give a reason of at most 15 words.\n"
              "Reply with only JSON: an object mapping each term id to an object mapping each guess letter to [score, reason].\n\n" + "\n".join(lines))
    a, rec, raw = lib.call("claude-opus", prompt)
    a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip()
    d = json.loads(a)
    res = {}
    for (i, letter), r in key.items():
        v = d[i][letter]
        s, why = (v['score'], v.get('reason', '')) if isinstance(v, dict) else (v[0], v[-1] if len(v) > 1 else '')
        assert s in ('clear', 'partial', 'missed'), s
        res.setdefault(i, {})[r] = {'score': s, 'why': why}
    return res, rec
chunks = [ids[i:i+12] for i in range(0, len(ids), 12)]
with ThreadPoolExecutor(4) as ex:
    for res, rec in ex.map(batch, chunks):
        for i, v in res.items(): scores.setdefault(i, {}).update(v)
        json.dump(scores, open(out, 'w'), indent=1, ensure_ascii=False)
        Path('../t9/grader.run.json').write_text(json.dumps(rec, indent=2) + '\n')
print('scored', len(ids))
