#!/usr/bin/env python3
"""Check data/meanings/ holds together and still matches the lists it links. Exit 1 with a line per problem."""
import collections
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RELATIONS = ("exact", "close", "broad", "none")


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(meanings, links, wanted):
    """`wanted`: for each list, the ids that must have a link row (a word with no meaning still has one saying none)."""
    bad = []
    ids = {m["id"] for m in meanings}
    bad += [f"{i}: {n} rows for one meaning" for i, n in collections.Counter(m["id"] for m in meanings).items() if n > 1]
    bad += [f"{m['id']}: its parent {p} has no row" for m in meanings for p in m["kind_of"].split("|") if p and p not in ids]
    items = collections.Counter(m["wikidata"] for m in meanings if m["wikidata"])
    bad += [f"{i}: {n} meanings share this Wikidata item" for i, n in items.items() if n > 1]
    first = collections.Counter()
    for x in links:
        name = f"{x['list']} {x['id']}"
        if x["relation"] not in RELATIONS:
            bad.append(f"{name}: unknown relation {x['relation']!r}")
        if (x["relation"] == "none") != (x["meaning"] == ""):
            bad.append(f"{name}: relation {x['relation']} with meaning {x['meaning']!r}")
        if x["meaning"] and x["meaning"] not in ids:
            bad.append(f"{name}: unknown meaning {x['meaning']}")
        if x["use"] != "also":
            first[(x["list"], x["id"])] += 1
    bad += [f"{kind} {i}: {n} main meanings" for (kind, i), n in first.items() if n > 1]
    twice = collections.Counter((x["list"], x["id"], x["meaning"]) for x in links)
    bad += [f"{kind} {i}: {m} listed {n} times" for (kind, i, m), n in twice.items() if n > 1]
    for kind, need in wanted.items():
        bad += [f"{kind} {i}: not linked yet (add it to readings.csv)" for i in need if not first[(kind, i)]]
    return sorted(bad)


def check_picture_places(table, pictures, places, currencies):
    bad = []
    for r in table:
        if pictures.get(r["picture"]) != r["label"]:
            bad.append(f"picture {r['picture']}: is {pictures.get(r['picture'])!r}, not {r['label']!r}")
        if r["to"] not in (currencies if r["relation"] == "shows money" else places):
            bad.append(f"picture {r['picture']}: unknown {r['to']}")
        if r["relation"] not in ("shows", "shows money", "comes from"):
            bad.append(f"picture {r['picture']}: unknown relation {r['relation']!r}")
    return bad


def check_other_names(table, pictures):
    """The words that find a picture called something else. One that is already a picture's name would never be used."""
    names = {n.lower() for r in pictures for n in (r["name"], r["heading"], r["plural"]) if n}
    known = {r["name"] for r in pictures}
    bad = [f"other name {r['word']}: there is no picture {r['picture_ref']!r}" for r in table if r["picture_ref"] not in known]
    bad += [f"other name {r['word']}: is a picture's own name" for r in table if r["word"].lower() in names]
    bad += [f"other name {w}: listed {n} times" for w, n in collections.Counter(r["word"] for r in table).items() if n > 1]
    return bad


def check_picture_refs(table, known):
    """A picture word's picture is a concept the pictures domain names."""
    return [f"picture word {r['id']}: there is no concept {r['picture_ref']!r}" for r in table if r["picture_ref"] not in known]


def check_american_words(table, used):
    """American words that pictures or lists use, each with the British one. One nothing uses would never be shown."""
    bad = [f"american word {r['word']}: no picture or word list uses it" for r in table if r["word"] not in used]
    bad += [f"american word {r['word']}: has no other British word" for r in table if r["british"] in ("", r["word"])]
    bad += [f"american word {w}: listed {n} times" for w, n in collections.Counter(r["word"] for r in table).items() if n > 1]
    return bad


def check_key_concepts(table, links):
    """The things a picture library should cover. An app finds its own by meaning, so each needs one, and no two share it."""
    bad = [f"key concept {w}: listed {n} times" for w, n in collections.Counter(r["word"] for r in table).items() if n > 1]
    bad += [f"key concept {r['word']}: level {r['level']!r} is not 1, 2 or 3" for r in table if r["level"] not in ("1", "2", "3")]
    bad += [f"key concept {r['word']}: has no group" for r in table if not r["group"]]
    main = {x["id"]: x["meaning"] for x in links if x["list"] == "word" and x["use"] == "main"}
    first = {}
    for r in table:
        meaning = main.get(r["word"])
        if not meaning:
            bad.append(f"key concept {r['word']}: has no main meaning in links.csv")
        elif first.setdefault(meaning, r["word"]) != r["word"]:
            bad.append(f"key concept {r['word']}: means the same as {first[meaning]}")
    return bad


def main():
    lists, data = ROOT / "domains" / "learning" / "wordlists", ROOT / "data"
    pictures = rows(ROOT / "domains" / "pictures" / "concepts.csv")
    wanted = {
        "word": sorted({r["word"] for name in ("picture-words", "spelling-words") for r in rows(lists / f"{name}.csv")}),
        # A variant is another picture of the same thing, and map: rows are drawn from data/places.
        "picture": [r["id"] for r in pictures if not r["variant_of"] and not r["name"].startswith("map:")],
    }
    bad = check(rows(data / "meanings" / "meanings.csv"), rows(data / "meanings" / "links.csv"), wanted)
    bad += check_picture_places(rows(data / "meanings" / "picture-places.csv"), {r["id"]: r["heading"] for r in pictures},
                                {p["id"] for p in rows(data / "places" / "places.csv")},
                                {f["code"] for f in rows(data / "places" / "facts.csv") if f["fact"] == "currency"})
    bad += check_other_names(rows(ROOT / "domains" / "pictures" / "wordlists" / "other-names.csv"), pictures)
    words = ROOT / "domains" / "pictures" / "wordlists"
    used = {r["name"] for r in pictures} | {r["word"] for r in rows(words / "key-concepts.csv")}
    used |= {r["word"] for r in rows(lists / "picture-words.csv")}
    ids = collections.Counter(r["id"] for r in rows(lists / "picture-words.csv"))
    bad += [f"picture word id {i}: used {n} times" for i, n in ids.items() if n > 1]
    known = {r[k] for r in pictures for k in ("name", "heading")} | {r["word"] for r in rows(words / "key-concepts.csv")}
    bad += check_picture_refs(rows(lists / "picture-words.csv"), known)
    bad += check_american_words(rows(words / "american-words.csv"), used)
    bad += check_key_concepts(rows(ROOT / "domains" / "pictures" / "wordlists" / "key-concepts.csv"), rows(data / "meanings" / "links.csv"))
    return bad


if __name__ == "__main__":
    problems = main()
    print("\n".join(problems) or "data/meanings: ok")
    sys.exit(1 if problems else 0)
