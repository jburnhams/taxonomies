#!/usr/bin/env python3
"""Check data/places/ holds together. Exit 1 with a line per problem."""
import collections
import csv
import pathlib
import sys

CITY_LIKE = ("city", "region")  # these may share a name with a country (Luxembourg)


def check(folder):
    def rows(name):
        with open(folder / f"{name}.csv", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    places = {p["id"]: p for p in rows("places")}
    names, relations = rows("names"), rows("relations")
    bad = []
    preferred = collections.Counter((n["id"], n["lang"]) for n in names if n["use"] == "preferred")
    bad += [f"{i}: {preferred[(i, 'en')]} preferred names" for i in places if preferred[(i, "en")] != 1]
    shared = collections.Counter(
        (n["lang"], n["name"].casefold()) for n in names
        if n["use"] == "preferred" and n["id"] in places and places[n["id"]]["type"] not in CITY_LIKE)
    bad += [f"{name!r} is the preferred name of {c} places" for (_, name), c in shared.items() if c > 1]
    bad += [f"name of unknown place {n['id']}" for n in names if n["id"] not in places]
    links = {(r["from"], r["relation"], r["to"]) for r in relations}
    bad += [f"{a} {rel} {b}: unknown place" for a, rel, b in links if a not in places or b not in places]
    bad += [f"{a} borders {b} one way only" for a, rel, b in links if rel == "land border" and (b, rel, a) not in links]
    quiz = [i for i, p in places.items()
            if p["status"] in ("un member", "un observer") or p["type"] == "constituent country"]
    for i in quiz:
        if not places[i]["ne_ids"]:
            bad.append(f"{i}: no outline")
        # England and the rest are part of the UK, which is what places them on a continent.
        if places[i]["type"] != "constituent country":
            if not any(r["from"] == i and r["note"] == "school continent" for r in relations):
                bad.append(f"{i}: no school continent")
            if not any(a == i and rel == "capital" for a, rel, _ in links):
                bad.append(f"{i}: no capital")
    facts = collections.defaultdict(set)
    for f in rows("facts"):
        facts[f["fact"]].add(f["id"])
        if f["id"] not in places:
            bad.append(f"{f['fact']} of unknown place {f['id']}")
    bad += [f"{i}: no {kind}" for kind in ("currency", "language") for i in quiz
            if places[i]["type"] != "constituent country" and i not in facts[kind]]
    return sorted(bad)


if __name__ == "__main__":
    problems = check(pathlib.Path(__file__).resolve().parent.parent / "data" / "places")
    print("\n".join(problems) or "data/places: ok")
    sys.exit(1 if problems else 0)
