"""Probe items (M9 step 2): a writer drafts items per cluster from the definitions. Usage: write_items.py WRITER"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lib
from clusters import CLUSTERS
writer = sys.argv[1]
G = {r['id']: r for r in json.load(open('glossary-all.json'))}
CONTEXT = {"structure": "parameter-dimension parameter-scope difficulty-step progression curriculum-mapping learner-state pacing-gate prerequisite".split()}
def label(r): return re.sub(r' \(`.*', '', r['heading'])
def block(i):
    r = G[i]
    return f"### `{i}` ({label(r)})\n- Definition: {r['Definition']}\n- Scope: {r['Scope']}\n- Near miss: {r['Near miss']}\n"
def prompt(name, ids):
    ctx = CONTEXT.get(name, [])
    n_t = 2
    return f"""You write probe items for testing a glossary about primary and early-years learning (phonics, maths, science, geography, art, music, computing) and the apps and curricula built around it. An item is ONE terse line, 6 to 22 words, in the register of a real curriculum objective, a scheme-of-work line or a worksheet instruction, with no explanation in it. These are HARD probe items: a careful reader with the glossary must be able to decide which one term the item is about, but keyword matching must not work. Use plain words where a technical word from the definitions would give the answer away. Many real objectives are close to two terms at once; write those.

Terms in this group (write items for the first set; the second set is context only):
{chr(10).join(block(i) for i in ids)}
{('Context terms (items for these are not needed, but a near miss may belong to one):' + chr(10) + chr(10).join(block(i) for i in ctx)) if ctx else ''}
For EACH term in the first set write:
- {n_t} **target** items, each clearly about that term and varied in form (an objective, an exercise, a classroom moment, a question to a learner). Different terms must not share wording.
- 2 **near** items, each different: it looks like it could be about this term but actually belongs to a different term in the first set (or to a context term) according to that term's scope or near miss; give that term as `belongs_to`. If nothing in the group fits, use `none`.

Hard rules: a near item must lean towards this term's topic but be decided by the scope or near miss of another term (or by none); do not write the same item shape twice; never use the term's label or its aliases in a target item; never copy four or more words in a row from any definition, scope, example or near miss above; do not write the answer into the item; no markdown; British spelling.

Reply with only a JSON list of objects: {{"term": "<id the item was written for>", "kind": "target" or "near", "belongs_to": "<id or none>", "text": "<the item>"}}. For a target, belongs_to equals term."""
def one(name):
    ids = CLUSTERS[name]
    a, rec, raw = lib.call(writer, prompt(name, ids))
    a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip()
    items = json.loads(a)
    return name, items, rec
out = Path('../items-hard'); out.mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as ex:
    for name, items, rec in ex.map(one, list(CLUSTERS)):
        json.dump(items, open(out / f'draft-{name}.json', 'w'), indent=1, ensure_ascii=False)
        (out / 'writer.run.json').write_text(json.dumps(rec, indent=2) + '\n')
        print(name, len(items))
