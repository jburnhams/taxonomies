import json, sys, re
import lib
c = json.load(open('candidates.json'))
out = {}
def batch(items):
    lines = "\n".join(f"- {r['id']} | label: {re.sub(r' \(`.*','',r['heading'])} | definition: {r['Definition']} | near miss: {r['Near miss']}" for r in items)
    p = ("You are preparing a rubric for a name test of a taxonomy about learning and education (primary school curricula, early reading, maths, adaptive learning apps). "
         "For each term below write its key idea: one short phrase (at most 20 words) stating the essential meaning a reader must convey for their guess to count as clear. "
         "Use the definition and near miss; keep the distinction the near miss draws if it matters. Reply with only JSON: an object mapping id to key idea string.\n\n" + lines)
    a, rec, raw = lib.call("claude-opus", p)
    a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip()
    return json.loads(a), rec, p
recs = []
for i in range(0, len(c), 45):
    d, rec, p = batch(c[i:i+45]); out.update(d); recs.append(rec)
assert set(out) == {r['id'] for r in c}, set(r['id'] for r in c) - set(out)
json.dump(out, open('../keyideas/keyideas.json', 'w'), indent=1, ensure_ascii=False)
json.dump(recs, open('../keyideas/run-records.json', 'w'), indent=1)
print(len(out))
