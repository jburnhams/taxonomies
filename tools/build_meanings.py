#!/usr/bin/env python3
"""Build data/meanings/ from the readers' choices, Open English WordNet and a Wikidata snapshot (data/meanings/README.md).

    pip install wn==1.1.1
    python3 tools/build_meanings.py            # rebuild (downloads the two wordnets into wn's own folder the first time)
    python3 tools/build_meanings.py --refresh  # also take a new Wikidata snapshot, dated today

readings.csv holds what each reader chose; everything else here is worked out from it, so a correction is made
there (or in overrides.csv) and never in the generated tables.
"""
import argparse
import collections
import csv
import datetime
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "meanings"
SNAPSHOT = OUT / "snapshot" / "wikidata.json"
AGENT = {"User-Agent": "build-meanings/1.0", "Accept": "application/json"}
MEANINGS = ["id", "part_of_speech", "words", "definition", "topic", "kind_of", "wikidata"]
LINKS = ["list", "id", "label", "relation", "meaning", "use", "settled_by"]
NONE = ("none", "")


def rows(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, fields, out):
    with open(OUT / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(out)


def choice(cell):
    """`exact oewn-1-n oewn-2-n` as (("exact", "oewn-1-n"), ["oewn-2-n"]): the main meaning, then the others."""
    if cell == "none":
        return NONE, []
    relation, main, *also = cell.split()
    return (relation, main), also


def settle(cells):
    """What the readers' choices come to: (relation, main meaning, other meanings, how it was settled).

    Two readers read everything; a third read only what they disagreed on, and a sample of the rest. Two votes for
    one meaning win. With three different answers the third reader's stands, and is marked so it can be looked at.
    """
    read = [choice(c) for c in cells if c]
    votes = collections.Counter(main for (_, main), _ in read)
    main, count = votes.most_common(1)[0]
    if count < 2:
        main = read[-1][0][1]
    relations = collections.Counter(r for (r, m), _ in read if m == main)
    relation, agreed = relations.most_common(1)[0]
    if agreed < 2:
        relation = next(r for (r, m), _ in reversed(read) if m == main)
    named = collections.Counter(m for (_, first), also in read for m in dict.fromkeys([first, *also]) if m and m != main)
    others = [m for m, n in named.items() if n >= 2][:2] if main else []
    how = "third reader" if count < 2 else "all" if count == len(read) and agreed == count else "majority"
    return relation, main, others, how


def sparql(query):
    data = urllib.parse.urlencode({"query": query, "format": "json"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://query.wikidata.org/sparql", data, AGENT), timeout=120) as r:
        found = json.load(r)["results"]["bindings"]
    return [{k: v["value"].removeprefix("http://www.wikidata.org/entity/") for k, v in row.items()} for row in found]


def snapshot(offsets):
    """The Wikidata items that give one of these WordNet 3.1 ids (P8814), with their English names."""
    items = []
    todo = sorted(offsets)
    for n in range(0, len(todo), 800):
        values = " ".join(f'"{o}"' for o in todo[n:n + 800])
        items += sparql(f"""SELECT ?synset ?item (GROUP_CONCAT(DISTINCT ?n; separator="|") AS ?names) WHERE {{
          VALUES ?synset {{ {values} }} ?item wdt:P8814 ?synset.
          OPTIONAL {{ ?item rdfs:label|skos:altLabel ?n. FILTER(lang(?n) IN ("en", "en-gb")) }} }} GROUP BY ?synset ?item""")
    return {"date": datetime.date.today().isoformat(),
            "items": sorted(({**i, "names": "|".join(sorted(i.get("names", "").split("|")))} for i in items),
                            key=lambda i: (i["synset"], i["item"]))}


def fold(name):
    return re.sub(r"[\W_]+", "", name.casefold())


def wikidata_ids(found, words):
    """One item for each WordNet 3.1 id. The link is kept only when item and meaning share a name, and nothing else fits:
    Wikidata's own links include a dolphin that is the fish mahi-mahi."""
    by_synset = collections.defaultdict(set)
    for i in found:
        if {fold(n) for n in i["names"].split("|")} & {fold(w) for w in words.get(i["synset"], ())}:
            by_synset[i["synset"]].add(i["item"])
    used = collections.Counter(i for items in by_synset.values() for i in items)
    return {s: next(iter(items)) for s, items in by_synset.items() if len(items) == 1 and used[next(iter(items))] == 1}


def build(refresh):
    import wn  # only the build needs it: the check reads the tables

    for lexicon in ("oewn:2024", "omw-en31:1.4"):
        if not wn.lexicons(lexicon=lexicon):
            wn.download(lexicon)
    wordnet, old = wn.Wordnet("oewn:2024", expand=""), wn.Wordnet("omw-en31:1.4", expand="")
    offset = {s.ili: s.id.removeprefix("omw-en31-").replace("-s", "-a") for s in old.synsets() if s.ili}

    links = []

    def link(kind, i, label, relation, meaning, use, how):
        links.append(dict(zip(LINKS, (kind, i, label, relation, meaning, use, how))))

    overrides = {(o["list"], o["id"]): o for o in rows(OUT / "overrides.csv")}
    for r in rows(OUT / "readings.csv"):
        if o := overrides.pop((r["list"], r["id"]), None):
            relation, main, others, how = o["relation"], o["meaning"], o["also"].split(), "override"
        elif r["reader_1"] == "unlisted":
            relation, main, others, how = "none", "", [], "not in WordNet"
        else:
            relation, main, others, how = settle([r["reader_1"], r["reader_2"], r["reader_3"]])
        link(r["list"], r["id"], r["label"], relation, main, "main" if main else "", how)
        for m in others:
            link(r["list"], r["id"], r["label"], "exact", m, "also", how)
    if overrides:
        sys.exit(f"overrides.csv names rows that readings.csv lacks: {sorted(overrides)}")

    # Places: every one that WordNet names as a particular place, joined through Wikidata's own link.
    places = {p["id"]: p for p in rows(ROOT / "data" / "places" / "places.csv")}
    names = {n["id"]: n["name"] for n in rows(ROOT / "data" / "places" / "names.csv") if n["use"] == "preferred"}
    geographic = {offset[s.ili]: s for s in wordnet.synsets(pos="n")
                  if s.ili in offset and s.lexfile() in ("noun.location", "noun.object")}
    chosen = {l["meaning"] for l in links if l["meaning"]}

    # Every kind above a chosen meaning is kept too, so "is a kind of" can be followed to the top.
    keep, todo = {}, [wordnet.synset(m) for m in sorted(chosen)]
    if refresh:
        SNAPSHOT.parent.mkdir(exist_ok=True)
        wanted = {offset[s.ili] for s in todo if s.ili in offset} | set(geographic)
        SNAPSHOT.write_text(json.dumps(snapshot(wanted), indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    found = json.loads(SNAPSHOT.read_text(encoding="utf-8"))["items"]
    by_place = collections.defaultdict(set)
    for i in found:
        if i["item"] in places and i["synset"] in geographic:
            by_place[i["item"]].add(i["synset"])
    for pid, synsets in sorted(by_place.items(), key=lambda x: int(x[0][1:])):
        if len(synsets) == 1:
            s = geographic[next(iter(synsets))]
            link("place", pid, names[pid], "exact", s.id, "main", "wikidata")
            todo.append(s)
    while todo:
        s = todo.pop()
        if s.id not in keep:
            keep[s.id] = s
            todo += parents(s)

    words = {offset[s.ili]: s.lemmas() for s in keep.values() if s.ili in offset}
    items = wikidata_ids(found, words)
    items |= {next(iter(s)): p for p, s in by_place.items() if len(s) == 1}
    write("links", LINKS, links)
    write("meanings", MEANINGS, [
        {"id": s.id, "part_of_speech": {"n": "noun", "v": "verb", "r": "adverb"}.get(s.pos, "adjective"),
         "words": "|".join(s.lemmas()), "definition": s.definition(), "topic": (s.lexfile() or "").partition(".")[2],
         "kind_of": "|".join(p.id for p in parents(s)), "wikidata": items.get(offset.get(s.ili, ""), "")}
        for _, s in sorted(keep.items())])


def parents(synset):
    return synset.hypernyms() + synset.get_related("instance_hypernym")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("--refresh", action="store_true")
    build(args.parse_args().refresh)
