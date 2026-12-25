"""Draw a sample of settled meanings and write blind prompts for readers from other model families.

  pip install wn==1.1.1; python3 data/meanings/check/sample.py

A reader sees every meaning WordNet has for the word, in WordNet's order, and not which one was chosen here.
"""
import collections, csv, random, re
from pathlib import Path

import wn

HERE = Path(__file__).parent
SIZE = {("word", "all"): 100, ("word", "majority"): 60, ("word", "third reader"): 30, ("picture", "all"): 40, ("picture", "majority"): 30}
PER_PROMPT = 65
ASK = """For each numbered item choose the ONE listed meaning that fits best.

- A `word` item: the meaning a child in the UK aged about 4 to 9 meets most often. If the word is only an inflected form (such as a plural or past tense), choose for its base word.
- A `picture` item: the meaning of the thing the picture shows. The name and category are all you are told about it. A meaning that is wider than the picture is fine if it is the closest one listed.
- Answer `none` if no listed meaning fits.
- If a second listed meaning would do just as well, name it too; otherwise leave that empty.

Use only what is written here and no tools. Reply with CSV and nothing else: a header `id,answer,also`, then one line per item, using the letters. Example: `m001,b,`"""


def senses(w, name, pictures_only):
    seen, out = set(), []
    for form in dict.fromkeys([name, name.lower()]):
        for ss in w.synsets(form):
            if ss.id not in seen and not (pictures_only and ss.pos != "n"):
                seen.add(ss.id)
                out.append(ss)
    return out


def main():
    w = wn.Wordnet("oewn:2024")
    links = [r for r in csv.DictReader(open(HERE.parent / "links.csv")) if r["use"] == "main" and (r["list"], r["settled_by"]) in SIZE]
    concepts = {r["id"]: r for r in csv.DictReader(open(HERE.parents[2] / "domains/pictures/concepts.csv"))}
    rng = random.Random("meanings-check-1")
    strata = collections.defaultdict(list)
    skipped = collections.Counter()
    for r in links:
        s = senses(w, r["label"], r["list"] == "picture")
        if not s and r["list"] == "picture":
            s = senses(w, concepts[r["id"]]["heading"], True)
        if r["meaning"] in [x.id for x in s] and len(s) > 1:
            strata[r["list"], r["settled_by"]].append((r, s))
        else:  # one meaning only, or chosen by another name: nothing to choose blind
            skipped[r["list"], r["settled_by"]] += 1
    picked = [x for k, n in SIZE.items() for x in rng.sample(strata[k], n if n < len(strata[k]) else len(strata[k]))]
    rng.shuffle(picked)
    with open(HERE / "sample.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["n", "list", "id", "label", "settled_by", "ours", "letters"])
        blocks = []
        for i, (r, s) in enumerate(picked, 1):
            letters = [chr(97 + j) if j < 26 else "a" + chr(71 + j) for j in range(len(s))]
            out.writerow([f"m{i:03}", r["list"], r["id"], r["label"], r["settled_by"], r["meaning"], " ".join(f"{a}={x.id}" for a, x in zip(letters, s))])
            c = concepts[r["id"]] if r["list"] == "picture" else None
            head = f"m{i:03} {r['list']}: {r['label']}" + (f" (category: {c['subject_group']})" if c else "")
            blocks.append(head + "\n" + "\n".join(f"  {a}. [{x.pos}] {', '.join(x.lemmas()[:5])}: {x.definition()}" for a, x in zip(letters, s)))
    for p in range(0, len(blocks), PER_PROMPT):
        (HERE / "prompts" / f"part-{p // PER_PROMPT + 1}.md").write_text(ASK + "\n\n" + "\n\n".join(blocks[p : p + PER_PROMPT]) + "\n")
    print("could be drawn:", {k: len(v) for k, v in strata.items()}, "\nnot drawn:", dict(skipped), "\npicked:", len(picked))


main()
