#!/usr/bin/env python3
"""Draw the world-taxonomy samples (process step 2, method v1.1 M2).

An item is one thing, link, fact or rule that a description of a game world has to hold, as one sentence. Four pools:
- `data`: Market World as strata-game builds it (`market-world.json`, written by --dump from inside a strata-game
  checkout), each record said as a sentence, one per kind of record and concept so that 31 edges do not outvote a drawer;
- `kind`: typical facts about kinds, from this repo's `data/world/parts.csv` and the rows of `physical.csv` that say what
  the thing can be used for (`immovable`, `container`, `openable`, ...): the rest gives a size to every picture word;
- `design`: bullets, numbered points and table rows of the public design docs and the docstrings of the shared town,
  floor plan and placement modules and of strata-game's `world.py`; sections about building the software (`NOT_WORLD`) are
  left out;
- `standard`: terms of the outside standards, in our words (`standards.csv`).
Each pool is shuffled with a fixed seed and they are dealt in turn, one from each, so every set has the same mix and the
typical sizes do not swamp the rest (M2: every source gives a few before any gives many).
learning-research's StrataVille notes are private: they are counted in the harvest, and none of their text is an item.

Usage: (cd ../strata-game && uv run python ../taxonomies/domains/world/sample.py --dump) > domains/world/market-world.json
       python3 domains/world/sample.py ../strata-game ../strata-python > domains/world/items-all.csv
"""
import ast, csv, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SEED = 20261229
SETS = [("b", 60), ("t", 12), ("r", 50), ("h", 50)]
DOCSTRINGS = ("town", "floorplan", "placement")
NOT_WORLD = re.compile(r"^(Phase|5\. Asset normali|6\. Empirical|2\. Canonical formats|imagineio|nvidia|Decision$|Give each domain)")


def dump():
    from strata_game import world as w
    s = w.build_district_slice().model_dump(mode="json")
    inside = {k: v.model_dump(mode="json") for k, v in w._build_interiors().items()}
    json.dump({"slice": s, "interiors": inside}, sys.stdout, indent=1, sort_keys=True)


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\[[ x]\] ", "", s).replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def cut(s, limit=300):
    s = clean(s)
    return s if len(s) <= limit else s[:limit].rsplit(" ", 1)[0] + " ..."


def word(concept):
    return concept.rsplit(":", 1)[-1].replace("_", " ")


def data():
    d = json.loads((HERE / "market-world.json").read_text(encoding="utf-8"))
    s, t, out = d["slice"], d["slice"]["town"], {}

    def add(key, text):
        out.setdefault(key, (text, "market-world.json"))

    for x in s["districts"]:
        add(("district", x["id"]), f"{x['name']} is a district of {s['name']}: {x['summary']}")
    for p in t["grid"]["patches"]:
        add(("patch", p["surface"]), f"A patch of {p['surface']} {p['width_m']:g} by {p['depth_m']:g} m covers part of the ground.")
    kinds = {n["id"]: n["kind"] for n in t["network"]["nodes"]}
    for n in t["network"]["nodes"]:
        add(("node", n["kind"]), f"{n['id']} is a {n['kind']} on the street network at x {n['x']:g}, z {n['z']:g}.")
    for e in t["network"]["edges"]:
        way = "both ways" if e["bidirectional"] else "one way"
        add(("edge", e["kind"], kinds[e["start"]], kinds[e["end"]]),
            f"A {e['kind']} {e['width_m']:g} m wide joins {e['start']} to {e['end']}, open {way}.")
    for x in t["lots"]:
        add(("lot", x["zone"]), f"{x['id']} is a {x['width_m']:g} by {x['depth_m']:g} m plot zoned {x['zone']}, reached from {x['approach_node_id']}.")
    for b in t["buildings"]:
        add(("building", b["building_type"]), f"{b['label']} is a {word(b['building_type'])} standing on {b['lot_id']}.")
        m = s["buildings_meta"].get(b["id"], {})
        if m.get("game_slug"):
            add(("game", b["id"]), f"Going into {b['label']} can start the game {m['game_slug']}.")
    for p in t["props"]:
        add(("prop", p["prop_type"]), f"A {word(p['prop_type'])} stands at x {p['x']:g}, z {p['z']:g} in the street.")
    for b in d["interiors"].values():
        for r in b["rooms"]:
            add(("room", r["concept_id"]), f"{r['name']} is a room {r['width_m']:g} by {r['depth_m']:g} m in {b['name']}.")
        for o in b["openings"]:
            add(("opening", o.get("kind")), f"A {o.get('kind')} is cut into a wall of {b['name']}.")
        for p in b["portals"]:
            add(("portal", p.get("kind")), f"{p['id']} is an {word(p.get('kind', ''))} you can walk through in {b['name']}.")
        for f in b["furniture"]:
            add(("fixture", f["concept_id"]), f"{f['name']} stands in {b['name']}.")
            if f.get("joint"):
                j = f["joint"]
                add(("joint", b["building_id"]), f"{f['name']} has a drawer that slides from {j['lower_limit']:g} to {j['upper_limit']:g} m.")
        for i in b["items"]:
            where = (i["parent_instance_id"] or b["name"]).rsplit(":", 1)[-1]
            how = {"ontop": "on top of"}.get(i["relation"], i["relation"])
            add(("item", i["concept_id"]), f"{i['name']} ({i['instance_id'].rsplit(':', 1)[-1]}) is {how} {where} in {b['name']}.")
        if not b["contents_known"]:
            add(("unknown", b["building_id"]), f"Nobody has recorded what is inside {b['name']}, which is not the same as it being empty.")
        elif not b["items"]:
            add(("empty", b["building_id"]), f"The drawer in {b['name']} is known to be empty.")
    return list(out.values())


def kind():
    say = {"h": "high", "l": "long", "w": "wide", "d": "across"}
    for r in csv.DictReader(open(ROOT / "data/world/physical.csv", encoding="utf-8")):
        if not r["affordances"]:  # the rest is every picture word with a size: badgers, sneezes, black squares
            continue
        name = " ".join(x for x in (r["concept"], f"({r['variant']})" if r["variant"] else "") if x)
        extra = f" and can be used as: {r['affordances'].replace('|', ', ')}" if r["affordances"] not in ("", "immovable") else ""
        yield f"A typical {name} is {r['size_m']} m {say.get(r['measure'], 'in size')}{extra}.", "data/world/physical.csv"
    for r in csv.DictReader(open(ROOT / "data/world/parts.csv", encoding="utf-8")):
        joint = f", joined by a {r['joint']} joint" if r["joint"] else ""
        yield f"A typical {r['whole']} has {r['count']} {r['part']} ({r['role']}){joint}.", "data/world/parts.csv"


def design(game, python):
    for f, name in ((ROOT / "design/strataville.md", "design/strataville.md"), (game / "docs/world-plan.md", "strata-game docs/world-plan.md")):
        head = fence = ""
        for ln in f.read_text(encoding="utf-8").splitlines():
            if ln.startswith("```"):
                fence = not fence
            if fence:
                continue
            if ln.startswith("#"):
                head = clean(ln.lstrip("# "))
                continue
            if NOT_WORLD.match(head):
                continue
            m = re.match(r"^\s*(?:- |\d+\. )(.*)", ln)
            row = re.match(r"^\| *(?!-|:)(.+) \|$", ln)
            text = m.group(1) if m else ": ".join(c.strip() for c in row.group(1).split(" | ")) if row else ""
            if len(clean(text)) >= 60:
                yield f"[{head}] {cut(text)}", name
    modules = [(python / f"src/strata_python/model3d/{m}.py", f"strata-python model3d/{m}.py") for m in DOCSTRINGS]
    for path, name in [*modules, (game / "src/strata_game/world.py", "strata-game world.py")]:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for n in tree.body:
            if isinstance(n, (ast.ClassDef, ast.FunctionDef)) and not n.name.startswith("_") and (doc := ast.get_docstring(n)):
                yield f"[{n.name}] {cut(doc.split(chr(10) * 2)[0])}", name


def standard():
    for r in csv.DictReader(open(HERE / "standards.csv", encoding="utf-8")):
        yield f"{r['term'].capitalize()}: {r['note']}.", r["source"]


def main(game, python):
    rnd = random.Random(SEED)
    pools = {"data": data(), "kind": list(kind()), "design": list(design(Path(game), Path(python))), "standard": list(standard())}
    for p in pools.values():
        rnd.shuffle(p)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["id", "item", "kind", "from"])
    names, turn, n = list(pools), 0, 0
    sizes = {k: len(v) for k, v in pools.items()}
    for prefix, size in SETS:
        batch = []
        while len(batch) < size:
            k = names[turn % len(names)]
            turn += 1
            if pools[k]:
                batch.append((k, *pools[k].pop()))
        rnd.shuffle(batch)  # so a rater cannot read the pool from the position
        for i, (k, text, frm) in enumerate(batch, 1):
            w.writerow([f"{prefix}{i:02d}", text, k, frm])
            n += 1
    print(f"{n} items drawn from {sizes}", file=sys.stderr)


if __name__ == "__main__":
    dump() if sys.argv[1:] == ["--dump"] else main(*sys.argv[1:3])
