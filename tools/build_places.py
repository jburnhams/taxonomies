#!/usr/bin/env python3
"""Build data/places/ from pinned public sources and our overrides (design/places.md).

    python3 tools/build_places.py             # rebuild the tables (downloads the pinned files into a cache)
    python3 tools/build_places.py --refresh   # also take a new Wikidata snapshot, dated today

Natural Earth and CLDR are pinned by commit. Wikidata has no commits, so what it answered is kept in
data/places/snapshot/wikidata.json and the build reads that. No flags here: strata-etch holds them.
"""
import argparse
import collections
import csv
import datetime
import json
import pathlib
import re
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "places"
SNAPSHOT = OUT / "snapshot" / "wikidata.json"
NE_COMMIT = "ca96624a56bd"
CLDR_COMMIT = "7d2b9cb11cec"
NE = f"https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{NE_COMMIT}/geojson/"
CLDR = f"https://raw.githubusercontent.com/unicode-org/cldr-json/{CLDR_COMMIT}/cldr-json/"
AGENT = {"User-Agent": "build-places/1.0"}
UK = {"England": "England", "Scotland": "Scotland", "Wales": "Wales", "N. Ireland": "Northern Ireland"}
CONTINENTS = {"Africa": "Q15", "Antarctica": "Q51", "Asia": "Q48", "Europe": "Q46",
              "North America": "Q49", "Oceania": "Q55643", "South America": "Q18"}
FIELDS = {
    "places": ["id", "type", "iso2", "iso3", "status", "ne_ids"],
    "names": ["id", "lang", "name", "use", "source"],
    "relations": ["from", "relation", "to", "note", "source"],
    "facts": ["id", "fact", "code", "name", "status", "source"],
}
# CLDR's word for how a language stands in a territory, in plain words. It lists no others.
LANGUAGE_STATUS = {"official": "official", "de_facto_official": "official in practice",
                   "official_regional": "official in part of it"}


def fetch(url, cache):
    path = cache / re.sub(r"\W+", "_", url)
    if not path.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120) as r:
            path.write_bytes(r.read())
    return json.loads(path.read_text(encoding="utf-8"))


def sparql(query):
    url = "https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"query": query, "format": "json"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=180) as r:
        rows = json.load(r)["results"]["bindings"]
    return [{k: v["value"].removeprefix("http://www.wikidata.org/entity/") for k, v in row.items()} for row in rows]


def snapshot(ids, codes):
    """What we ask Wikidata: capitals, English aliases and demonyms of `ids`, and the items for UN M49 region codes."""
    values = " ".join(f"wd:{i}" for i in sorted(ids))
    capitals = sparql(f"""SELECT ?a ?b ?bLabel WHERE {{ VALUES ?a {{ {values} }} ?a p:P36 ?s. ?s ps:P36 ?b; wikibase:rank ?r.
      FILTER(?r != wikibase:DeprecatedRank) FILTER NOT EXISTS {{ ?s pq:P582 ?end }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}""")
    aliases = sparql(f'SELECT ?a ?n WHERE {{ VALUES ?a {{ {values} }} ?a skos:altLabel ?n. FILTER(lang(?n)="en") }}')
    people = sparql(f'SELECT ?a ?n WHERE {{ VALUES ?a {{ {values} }} ?a wdt:P1549 ?n. FILTER(lang(?n)="en") }}')
    m49 = " ".join(f'"{c}"' for c in sorted(codes))
    regions = sparql(f"SELECT ?c ?a WHERE {{ VALUES ?c {{ {m49} }} ?a wdt:P2082 ?c. }}")
    key = lambda r: tuple(sorted(r.items()))
    return {"date": datetime.date.today().isoformat(),
            **{k: sorted(v, key=key) for k, v in
               {"capitals": capitals, "aliases": aliases, "people": people, "regions": regions}.items()}}


def plain(name):
    """CLDR writes menu labels; spell them out."""
    return re.sub(r"\bSt\.? ", "Saint ", name.replace(" & ", " and "))


def fold(name):
    return " ".join(name.casefold().split())


def facts(by_iso, currencies, currency_names, territory_info, language_names):
    """The money and the official languages of each place that has an ISO code, as CLDR records them today."""
    out = []
    for iso2, pid in by_iso.items():
        for row in currencies.get(iso2, []):
            for code, use in row.items():
                if "_to" not in use and use.get("_tender") != "false":
                    out.append({"id": pid, "fact": "currency", "code": code, "name": currency_names[code]["displayName"],
                                "status": "", "source": "cldr"})
        for code, use in territory_info.get(iso2, {}).get("languagePopulation", {}).items():
            if use.get("_officialStatus") in LANGUAGE_STATUS:
                name = language_names.get(code.replace("_", "-")) or language_names.get(code.split("_")[0], "")
                out.append({"id": pid, "fact": "language", "code": code.replace("_", "-"), "name": name,
                            "status": LANGUAGE_STATUS[use["_officialStatus"]], "source": "cldr"})
    return out


def rings(geometry):
    polys = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    return [ring for poly in polys for ring in poly]


def land_borders(shapes):
    """Pairs of ids whose outlines share at least one edge. Natural Earth's neighbours repeat the same points."""
    edges = collections.defaultdict(set)
    for place, geometry in shapes:
        for ring in rings(geometry):
            for a, b in zip(ring, ring[1:]):
                edges[frozenset((tuple(a), tuple(b)))].add(place)
    return {tuple(sorted(p)) for owners in edges.values() if len(owners) == 2 for p in [owners]}


def read_overrides():
    with open(OUT / "overrides.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with open(OUT / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS[name], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def build(cache, refresh):
    countries = fetch(NE + "ne_50m_admin_0_countries.geojson", cache)["features"]
    units = fetch(NE + "ne_50m_admin_0_map_units.geojson", cache)["features"]
    territories = {lang: fetch(f"{CLDR}cldr-localenames-full/main/{lang}/territories.json", cache)
                   ["main"][lang]["localeDisplayNames"]["territories"] for lang in ("en", "en-GB")}
    contains = fetch(CLDR + "cldr-core/supplemental/territoryContainment.json", cache)["supplemental"]["territoryContainment"]
    codes3 = fetch(CLDR + "cldr-core/supplemental/codeMappings.json", cache)["supplemental"]["codeMappings"]
    supplemental = lambda key: fetch(f"{CLDR}cldr-core/supplemental/{key}.json", cache)["supplemental"][key]
    currency_names = fetch(CLDR + "cldr-numbers-full/main/en-GB/currencies.json", cache)["main"]["en-GB"]["numbers"]["currencies"]
    language_names = fetch(CLDR + "cldr-localenames-full/main/en-GB/languages.json", cache)["main"]["en-GB"]["localeDisplayNames"]["languages"]
    overrides = read_overrides()
    ne_id = {o["id"]: o["value"] for o in overrides if o["table"] == "ne"}  # id column: ADM0_A3; value: Wikidata id
    un = set(contains["UN"]["_contains"])

    places, ne_props, shapes = {}, {}, []
    for feature in countries:
        p = feature["properties"]
        pid = ne_id.get(p["ADM0_A3"], p["WIKIDATAID"])
        iso2 = next((c for c in (p["ISO_A2"], p["ISO_A2_EH"]) if re.fullmatch("[A-Z]{2}", c)), "")
        if p["ISO_A2"] == "-99" and p["TYPE"] == "Dependency":
            iso2 = ""  # a dependency filed under its owner's code
        iso3 = codes3.get(iso2, {}).get("_alpha3", "")
        # Natural Earth's "Country" covers Greenland and Hong Kong too, so membership and ownership decide.
        owned = p["ADM0_A3"] != p["SOV_A3"] and p["TYPE"] in ("Country", "Dependency")
        kind = "sovereign state" if iso2 in un else "dependency" if owned or p["TYPE"] == "Dependency" else "disputed"
        places[pid] = {"id": pid, "type": kind, "iso2": iso2, "iso3": iso3,
                       "status": "un member" if iso2 in un else "none", "ne_ids": p["ADM0_A3"]}
        ne_props[pid] = p
        shapes.append((pid, feature["geometry"]))
    nation_shapes = []
    for feature in units:
        p = feature["properties"]
        if p["ADM0_A3"] == "GBR" and p["NAME"] in UK:
            pid = p["WIKIDATAID"]
            places[pid] = {"id": pid, "type": "constituent country", "iso2": "", "iso3": "", "status": "none",
                           "ne_ids": p["SU_A3"]}
            ne_props[pid] = p
            nation_shapes.append((pid, feature["geometry"]))
    by_iso = {p["iso2"]: i for i, p in places.items() if p["iso2"]}
    by_a3 = {ne_props[i]["ADM0_A3"]: i for i, p in places.items() if p["type"] != "constituent country"}
    by_sov = {p["SOV_A3"]: i for i, p in reversed(list(ne_props.items())) if p["ADM0_A3"] == p["SOV_A3"]}
    sov_main = {p["SOV_A3"]: i for i, p in ne_props.items() if p["TYPE"] in ("Country", "Sovereign country")
                and places[i]["iso2"] in un}

    m49 = {c for c, v in contains.items() if re.fullmatch(r"\d{3}", c) and c != "001" and "_grouping" not in v}
    if refresh:
        SNAPSHOT.write_text(json.dumps(snapshot(set(places), m49), indent=0, ensure_ascii=False) + "\n",
                            encoding="utf-8")
    wd = json.loads(SNAPSHOT.read_text(encoding="utf-8"))

    names, seen = [], set()

    def name(pid, value, use, source, lang="en"):
        value = " ".join((value or "").split())
        if value and (pid, lang, fold(value)) not in seen:
            seen.add((pid, lang, fold(value)))
            names.append({"id": pid, "lang": lang, "name": value, "use": use, "source": source})

    preferred = {o["id"]: o["value"] for o in overrides
                 if o["table"] == "names" and o["action"] == "set" and o["field"] == "preferred"}
    region_id = {}
    for row in wd["regions"]:
        region_id.setdefault(row["c"], row["a"])
    for code in sorted(m49):
        if code in region_id:
            pid = region_id[code]
            places.setdefault(pid, {"id": pid, "type": "region", "iso2": "", "iso3": "", "status": "none", "ne_ids": ""})
            name(pid, preferred.get(pid) or plain(territories["en-GB"].get(code, territories["en"][code])),
                 "preferred", "override" if pid in preferred else "cldr")
    for label, pid in CONTINENTS.items():
        # A continent is also a UN M49 region for some codes; the school continent is the one place.
        places[pid] = {"id": pid, "type": "continent", "iso2": "", "iso3": "", "status": "none", "ne_ids": ""}
        names[:] = [n for n in names if n["id"] != pid]
        seen.difference_update({k for k in seen if k[0] == pid})
        name(pid, label, "preferred", "natural-earth")

    for pid, p in ne_props.items():
        iso2 = places[pid]["iso2"]
        cldr = territories["en-GB"].get(iso2) if iso2 else None
        first = preferred.get(pid) or (plain(cldr) if cldr else p["NAME_EN"] or p["NAME"])
        name(pid, first, "preferred", "override" if pid in preferred else "cldr" if cldr else "natural-earth")
        for lang in ("en-GB", "en"):
            for suffix in ("", "-alt-short", "-alt-variant"):
                value = territories[lang].get(iso2 + suffix) if iso2 else None
                if value:
                    name(pid, plain(value), "short" if suffix == "-alt-short" else "alias", "cldr")
                    name(pid, value, "alias", "cldr")
        name(pid, p.get("FORMAL_EN"), "official", "natural-earth")
        for field in ("NAME", "NAME_LONG", "NAME_EN", "NAME_ALT", "NAME_SORT"):
            for value in (p.get(field) or "").split("|"):
                if not value.endswith("."):  # Natural Earth's map abbreviations
                    name(pid, value, "alias", "natural-earth")

    # Capitals are places too, so each has a row and names.
    roles = {(o["id"], o["value"]): o["note"] for o in overrides if o["table"] == "relations" and o["field"] == "capital"
             and o["action"] == "set"}
    relations = []

    def relate(a, relation, b, note, source):
        relations.append({"from": a, "relation": relation, "to": b, "note": note, "source": source})

    for row in {(r["a"], r["b"]): r for r in wd["capitals"]}.values():
        a, b = row["a"], row["b"]
        if a in places:
            if b not in places:
                places[b] = {"id": b, "type": "city", "iso2": "", "iso3": "", "status": "none", "ne_ids": ""}
                name(b, preferred.get(b, row["bLabel"]), "preferred", "override" if b in preferred else "wikidata")
                name(b, row["bLabel"], "alias", "wikidata")
            relate(a, "capital", b, roles.get((a, b), ""), "wikidata")

    # An alias is kept only if it cannot be mistaken for another place's preferred name, and is a word, not a code.
    taken = {fold(n["name"]): n["id"] for n in names if n["use"] == "preferred"}
    for key, use in (("aliases", "alias"), ("people", "people")):
        for row in wd[key]:
            value = row["n"]
            code_like = len(value) < 2 or (len(value) <= 3 and value not in ("UK", "USA", "UAE", "DRC"))
            if row["a"] in places and not code_like and re.search(r"[^\W\d_]", value) and not re.search(r"[\U0001F000-\U0001FAFF]", value):
                if use == "people" or taken.get(fold(value), row["a"]) == row["a"]:
                    if use == "people":
                        names.append({"id": row["a"], "lang": "en", "name": value, "use": use, "source": "wikidata"})
                    else:
                        name(row["a"], value, use, "wikidata")

    for pid, p in ne_props.items():
        kind = places[pid]["type"]
        continent = p["CONTINENT"]
        if continent in CONTINENTS:
            relate(pid, "part of", CONTINENTS[continent], "school continent", "natural-earth")
        if kind == "constituent country":
            relate(pid, "part of", by_a3["GBR"], "", "natural-earth")
        if kind == "dependency":
            owner = sov_main.get(p["SOV_A3"]) or by_sov.get(p["SOV_A3"])
            if owner and owner != pid:
                relate(pid, "dependency of", owner, "", "natural-earth")
    pid_of_region = {c: region_id[c] for c in m49 if c in region_id}
    for code, parent in pid_of_region.items():
        for member in contains[code]["_contains"]:
            child = by_iso.get(member) or pid_of_region.get(member)
            if child and child != parent:
                relate(child, "part of", parent, "un m49", "cldr")
    # The UK's nations are bordered among themselves and by the countries the UK touches.
    abroad = [(i, g) for i, g in shapes if i != by_a3["GBR"]]
    nation_ids = {i for i, _ in nation_shapes}
    with_nations = {p for p in land_borders(abroad + nation_shapes) if nation_ids & set(p)}
    for pairs in (land_borders(shapes), with_nations):
        for a, b in sorted(pairs):
            relate(a, "land border", b, "", "natural-earth")
            relate(b, "land border", a, "", "natural-earth")

    for o in overrides:
        if o["table"] == "places":
            places[o["id"]][o["field"]] = o["value"]
        elif o["table"] == "names" and o["action"] == "add":
            name(o["id"], o["value"], o["field"], "override")
        elif o["table"] == "names" and o["action"] == "remove":
            names[:] = [n for n in names if not (n["id"] == o["id"] and fold(n["name"]) == fold(o["value"]))]
        elif o["table"] == "relations" and o["action"] in ("add", "remove"):
            pairs = [(o["id"], o["value"])] + ([(o["value"], o["id"])] if o["field"] == "land border" else [])
            for a, b in pairs:
                relations[:] = [r for r in relations if (r["from"], r["relation"], r["to"]) != (a, o["field"], b)]
                if o["action"] == "add":
                    relate(a, o["field"], b, o["note"], "override")

    num = lambda i: int(i[1:])
    found = facts(by_iso, supplemental("currencyData")["region"], currency_names, supplemental("territoryInfo"), language_names)
    write("facts", sorted(found, key=lambda r: (num(r["id"]), r["fact"], r["code"])))
    write("places", sorted(places.values(), key=lambda r: num(r["id"])))
    write("names", sorted(names, key=lambda r: (num(r["id"]), r["use"] != "preferred", r["use"], r["name"])))
    write("relations", sorted(relations, key=lambda r: (num(r["from"]), r["relation"], num(r["to"]), r["note"])))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("--refresh", action="store_true")
    args.add_argument("--cache", type=pathlib.Path, default=pathlib.Path.home() / ".cache" / "build-places")
    a = args.parse_args()
    build(a.cache, a.refresh)
