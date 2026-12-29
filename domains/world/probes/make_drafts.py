#!/usr/bin/env python3
"""Write drafts.csv, the probe drafts for the values round 1 left thin (M9), and check each passage is in its source.

`kind` is target or near (a neighbour of a thin value); level, aspect and standing are the drafter's intended key. The
judges see neither. Usage: python3 make_drafts.py PATH_TO_STRATA_GAME
"""
import csv, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT, GAME = HERE.parents[2], Path(sys.argv[1])
S, P, T = "design/strataville.md", "data/world/physical.csv", "data/world/parts.csv"
W, R = "domains/world/market-world.json", "README.md"
FS, TM, PI, WE = (f"web/src/games/{g}" for g in ("freight-shift/depot.ts", "treasure-maze/rules.ts", "post-island/rules.ts", "world-explorer"))
STATES = {"door": "closed|locked|open|unlocked", "drawer": "closed|locked|open|unlocked", "candle": "lit|unlit", "jar": "closed|empty|full|open", "umbrella": "closed|open", "chair": "broken|whole"}
SAVE = "Moving a fork records its new container and pose in the save."
D = [
 # condition
 ("target", "condition", "The bakery's front door is locked and will stay so until the player finds the key.", S, "The door is locked and the delivery van is waiting.", "building", "condition", "play-fact"),
 ("target", "condition", "A drawer is closed, open, locked or unlocked.", P, STATES["drawer"], "fixture", "condition", "typical-fact"),
 ("target", "condition", "A candle is either lit or unlit.", P, STATES["candle"], "item", "condition", "typical-fact"),
 ("target", "condition", "A jar may be full or empty.", P, STATES["jar"], "item", "condition", "typical-fact"),
 ("target", "condition", "In this save the cutlery drawer at 42 Market Row has been left half open.", S, "Opening a drawer reveals its prepared contents.", "fixture", "condition", "play-fact"),
 ("target", "condition", "The kitchen chair at 42 Market Row got broken on this go.", P, STATES["chair"], "item", "condition", "play-fact"),
 ("target", "condition", "Meadow Cottage's front door starts the game unlocked.", P, STATES["door"], "building", "condition", "world-fact"),
 ("target", "condition", "The sign on the potion shop's door says closed when the town is first loaded.", S, "What changed during play?", "building", "condition", "world-fact"),
 ("near", "condition", "The cutlery drawer slides out by up to 0.35 m.", W, '"upper_limit": 0.35', "fixture", "form", "world-fact"),
 ("near", "condition", "An umbrella folds up along its own length.", P, STATES["umbrella"], "item", "form", "typical-fact"),
 # play-fact
 ("target", "play-fact", "The player has put Stainless Fork #3 on the kitchen table, so it is no longer in the drawer.", S, SAVE, "item", "placement", "play-fact"),
 ("target", "play-fact", "The piano is still on the depot floor and the sofa is already in the van.", FS, "Where each piece waits on the apron", "item", "placement", "play-fact"),
 ("target", "play-fact", "The squirrel has picked up the key, so the gate now lets it through.", TM, "A locked gate on the way and the key that opens it", "being", "placement", "play-fact"),
 ("target", "play-fact", "The robot postie is waiting two squares short of the red door.", PI, "Delivered means stopped on the (last) doormat after the last card.", "being", "placement", "play-fact"),
 ("near", "play-fact", "Stainless Fork #3 is in the drawer at 42 Market Row when the town is loaded for the first time.", W, "Stainless Fork #3", "item", "placement", "world-fact"),
 ("near", "play-fact", "A save records only what a player has changed, never the whole town.", S, "Keep fixed sources, generated layers and deliberate overrides separate.", "any-level", "any-aspect", "build-rule"),
 ("near", "play-fact", "If a later build removes something that a save mentions, the game reports it before loading.", S, "If a later build removes a saved entity, require an explicit migration or flag the unresolved ID before loading that save.", "any-level", "identity", "build-rule"),
 # permitted-use
 ("target", "permitted-use", "You can sit on the benches in the market square.", W, '"bench"', "fixture", "permitted-use", "world-fact"),
 ("target", "permitted-use", "An elephant can be ridden and a cow cannot.", P, "living|rideable", "being", "permitted-use", "typical-fact"),
 ("target", "permitted-use", "Customers order at the display counter in Corner Bakery.", W, "Display Counter", "fixture", "permitted-use", "world-fact"),
 ("target", "permitted-use", "Plays are put on in the auditorium of Market Theatre.", W, "Auditorium & Stage", "room", "permitted-use", "world-fact"),
 ("target", "permitted-use", "A jar can be opened, held and filled.", P, "container|holdable|openable", "item", "permitted-use", "typical-fact"),
 ("near", "permitted-use", "The auditorium of Market Theatre has a stage at one end.", W, "Auditorium & Stage", "room", "form", "world-fact"),
 ("near", "permitted-use", "Behind the display counter is where the baker stands.", W, "Display Counter", "being", "placement", "world-fact"),
 # passage
 ("target", "passage", "From the hallway of Meadow Cottage you can walk into the main room.", W, "portal_wall_partition_partition_door", "room", "passage", "world-fact"),
 ("target", "passage", "A van can drive from exit 4 to the station but cannot come back up the ramp.", S, "It cannot return up the one-way ramp.", "network", "passage", "world-fact"),
 ("target", "passage", "The gate is too narrow for a delivery van and wide enough for a bicycle.", S, "A mesh cannot tell us whether a gate admits delivery vans.", "network", "passage", "world-fact"),
 ("target", "passage", "A mouse can get into the bakery through the gap under the door.", W, "Corner Bakery", "building", "passage", "world-fact"),
 ("near", "passage", "High Street runs between Market and Station.", S, "{id: high_st, from: market, to: station, direction: both}", "network", "placement", "world-fact"),
 ("near", "passage", "The hallway of Meadow Cottage lies along the front of the house.", W, "Hallway", "room", "placement", "world-fact"),
 # any-aspect
 ("target", "any-aspect", "Loading a district brings everything known about its streets, buildings and rooms.", S, "Publish together.", "any-level", "any-aspect", "build-rule"),
 ("target", "any-aspect", "Here is all we have on 43 Market Row: its size, its rooms, its doors and who lives there.", W, "43 Market Row", "building", "any-aspect", "world-fact"),
 ("target", "any-aspect", "Every fact about a building carries the number of the edition it was published in.", S, "Write the resolved graph, routing data, USD layers, reverse index and build manifest as one version.", "building", "any-aspect", "build-rule"),
 ("target", "any-aspect", "A copy of a fork takes over all of the first fork's facts except its ID.", S, "Keep per-copy identities outside shared prototypes.", "item", "any-aspect", "build-rule"),
 ("near", "any-aspect", "Swapping the bakery's sign changes how the shop looks and nothing else about it.", S, "a changed shop sign rebuilds its appearance", "building", "form", "build-rule"),
 ("near", "any-aspect", "Every fork keeps one ID for good, wherever it is put.", S, "Each individually tracked fork gets its own world ID.", "item", "identity", "build-rule"),
]

rows = []
for n, (kind, value, draft, src, passage, *key) in enumerate(D, 1):
    f = (ROOT if src[:4] in ("desi", "data", "doma") else GAME) / src
    texts = [p.read_text(encoding="utf-8") for p in (f.rglob("*.ts*") if f.is_dir() else [f])]
    assert any(passage in t for t in texts), (n, src, passage)
    rows.append([f"p{n:02}", kind, value, draft, src, passage, *key])
with (HERE / "drafts.csv").open("w", newline="", encoding="utf-8") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "kind", "target", "draft", "cites", "source_passage", "level", "aspect", "standing"])
    w.writerows(rows)
print(len(rows), "drafts;", sum(r[1] == "near" for r in rows), "near misses")
