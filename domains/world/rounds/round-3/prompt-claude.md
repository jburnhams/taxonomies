# Rater prompt: world taxonomy, round-3

You are classifying 64 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the projects they come from.

Each item is one statement, record or question about made-up game worlds and the things in them, from motorways down to the cutlery in a drawer. Columns: `id`, `item`, `from` (the file or standard it comes from, which is part of the item).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says. If it says several things, classify the first one named.
- level: the smallest thing the statement is about. A part takes the level of its whole, and a boundary the level of what it bounds. A business or household takes the level of its premises, `building`.
- aspect: what you would know after reading it. If it says several things, the first one named. A record that first says what a thing is ("Ada's kitchen is a room 3 by 4 m") is `identity`. A definition of a link or rule takes the aspect that the link or rule records; a definition of a thing is `identity`.
- standing: how far you could go and still find it true: every thing of the kind, one world, one playthrough. A definition in an outside standard is a typical fact, however technical. A statement about our own records, files or software is a `build-rule`.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,level,aspect,standing,note
```

## The questions and their values

- **level**: what is it about, by size? Values: `sky`, `fixture`, `any-level`, `item`, `room`, `network`, `building`, `land`, `being`
- **aspect**: what does it say about it? Values: `permitted-use`, `condition`, `identity`, `any-aspect`, `passage`, `placement`, `form`
- **standing**: where does it hold? Values: `world-fact`, `typical-fact`, `build-rule`, `play-fact`

## Definitions of the values

### placement (`placement`)

- **Definition**: Placement is an aspect that gives where something is relative to something else.
- **Scope**: Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- **Aliases**: position, location, whereabouts
- **Near miss**: A road joining two junctions: that is `passage`.

### world surface (`land`)

- **Definition**: A world surface is a layer that everything else in a world stands on, water included.
- **Scope**: Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- **Aliases**: land, ground, terrain
- **Near miss**: A road drawn as a grey patch: the patch is land and the way along it is `network`.

### access (`passage`)

- **Definition**: Access is an aspect that says who or what can get through or along, and to where.
- **Scope**: Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- **Aliases**: passage, connectivity, reachability
- **Near miss**: A corridor, which is a `room` that has passage.

### travel network (`network`)

- **Definition**: A travel network is a set of ways and meeting points that people and vehicles move along.
- **Scope**: Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- **Aliases**: road network, path graph
- **Near miss**: A computer network, which shares only the word.

### identity (`identity`)

- **Definition**: Identity is an aspect that says what something is and what it is called.
- **Scope**: Includes its concept, its name, its address and the definition of a word. Also a record that first says what a thing is and then its size or place. Excludes its shape (`form`).
- **Aliases**: kind, name, type
- **Near miss**: A size that is typical of a kind: that is `form`.

### typical fact (`typical-fact`)

- **Definition**: A typical fact is a statement that holds for all or most things of a kind.
- **Scope**: Includes what a word means and typical sizes. Kept with concepts in strata-taxonomy. Includes a definition in an outside standard, however technical. Excludes a statement about our own records or software (`build-rule`) and a fact about one named drawer (`world-fact`).
- **Aliases**: default, common knowledge, general fact
- **Near miss**: A default that one world overrides: the override is a `world-fact`.

### whole record (`any-aspect`)

- **Definition**: A whole record is a scope that covers everything said about a thing at once.
- **Scope**: Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- **Aliases**: any aspect, all aspects
- **Near miss**: A size and a position in one record: the first named decides.

### building (`building`)

- **Definition**: A building is a structure with a roof and walls that people can go into or use from outside.
- **Scope**: As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings, and the business or household in it. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- **Near miss**: A business such as a bakery, which can move out and leave the building standing (`business`).

### item (`item`)

- **Definition**: An item is an object that can be picked up, carried or driven to another place.
- **Scope**: Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- **Aliases**: loose item, object, prop item
- **Near miss**: A cabinet: a removal van can carry it, but the world treats it as staying put (`fixture`).

### being (`being`)

- **Definition**: A being is a person or animal that acts by itself in a world.
- **Scope**: Includes residents, shop customers and ducks. Excludes a statue or a toy bear (`fixture`, `item`).
- **Aliases**: agent, character
- **Near miss**: A business, which acts through people (`business`).

### room (`room`)

- **Definition**: A room is a space inside a building that walls or a change of use set apart.
- **Scope**: Includes a kitchen, a hallway and a stage area. Excludes a storey, which holds rooms, and a cupboard, which people do not go into (`container`).
- **Aliases**: cell space, interior space
- **Near miss**: A drawer's inside, which is a `compartment`.

### playthrough fact (`play-fact`)

- **Definition**: A playthrough fact is a statement that holds only in one playthrough or save.
- **Scope**: Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- **Aliases**: play fact, runtime fact, save state
- **Near miss**: A drawer released as open: it starts so for everyone, so it is a `world-fact`.

### fixture (`fixture`)

- **Definition**: A fixture is an object that stays where the world puts it while people use it.
- **Scope**: Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- **Aliases**: furniture, furnishing, prop
- **Near miss**: A chair: it looks like furniture but is moved in use, so it is an `item`.

### state (`condition`)

- **Definition**: State is an aspect that says how something is at a moment, among the ways it can be.
- **Scope**: Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- **Aliases**: condition, status
- **Near miss**: A precondition of an action, a rule about conditions.

### modelling rule (`build-rule`)

- **Definition**: A modelling rule is a statement that says how a world is described, checked, generated or stored.
- **Scope**: Includes coordinate conventions, record types and their fields, tests run by software and placement algorithms. Excludes what the world then contains (`world-fact`).
- **Aliases**: build rule, tooling, data format
- **Near miss**: A building regulation, or a rule of a game.

### possible use (`permitted-use`)

- **Definition**: A possible use is an aspect that says what can be done with something or at it.
- **Scope**: Includes opening, holding, sitting, shopping hours and which game starts there. Excludes travelling through (`passage`).
- **Aliases**: permitted use, affordance, action, use
- **Near miss**: A door being open now, which is its `condition`.

### any level (`any-level`)

- **Definition**: Any level is a scope that covers statements true at more than one level.
- **Scope**: Includes coordinate frames, instance IDs and containment as an idea. Excludes a statement that merely mentions two levels: that takes the level of the thing it is about.
- **Aliases**: all levels
- **Near miss**: A fork in a drawer: two levels are named, and it is about the fork, so `item`.

### form (`form`)

- **Definition**: Form is an aspect that gives something's shape, size, parts, colour or material.
- **Scope**: Includes dimensions, joints, footprints and models. Excludes where it stands (`placement`).
- **Aliases**: shape, geometry, dimensions
- **Near miss**: A drawer being half open, which is its `condition`.

### sky (`sky`)

- **Definition**: Sky is a space above a world where its sun, moon, clouds and weather are.
- **Scope**: Includes sunlight, rain, wind and a sunset. Excludes the ground the rain falls on (`land`).
- **Aliases**: weather, environment
- **Near miss**: A kite or a bird: it is in the sky and is an `item` or a `being`.

### fact of one world (`world-fact`)

- **Definition**: A fact of one world is a statement that holds for one named thing or place in one world as released.
- **Scope**: Includes the size of plot 42 and which drawer holds fork 7841 before play. Kept with the world in strata-taxonomy. Excludes what a player has since moved (`play-fact`).
- **Aliases**: world fact, master fact, instance fact
- **Near miss**: A fact about the real world: worlds are fictional, so it never answers a factual question about our own.

## Items

```csv
id,item,from
v01,Puppet Stage stands in Market Theatre.,market-world.json
v02,Traffic space: the part of a road that vehicles or people move through.,citygml-3
v03,Main Room is a room 6.8 by 3 m in Meadow Cottage.,market-world.json
v04,Potion Bottle #1 (potion-9001) is on top of shelf-potion-1 in Bramble's Potion Shop.,market-world.json
v05,Corridor: a hallway inside a building.,osm-highway
v06,A typical waning crescent moon is 1 m across.,data/world/physical.csv
v07,Going into Freight Depot can start the game freight-shift.,market-world.json
v08,A typical elephant has 2 ear (sense).,data/world/parts.csv
v09,"[BuildingState] Lightweight semantic state for a building, queryable without loading 3D geometry.",strata-python model3d/placement.py
v10,"A footpath 4 m wide joins n_sq_south to n_sq_center, open both ways.",market-world.json
v11,[ContainerState] One articulated drawer or surface container inside a building snapshot.,strata-python model3d/placement.py
v12,A typical rain cloud is 3 m long.,data/world/physical.csv
v13,"A typical top hat is 0.18 m high and can be used as: holdable, wearable.",data/world/physical.csv
v14,Kitchen Table stands in 42 Market Row.,market-world.json
v15,Going into Post Office can start the game post-island.,market-world.json
v16,[WorldBuildingMeta] Market World metadata paired with each TownDocument PlacedBuilding.,strata-game world.py
v17,"Agent: something that moves through the scene, kept as a trail of poses over time.",scene-graph
v18,"A typical umbrella is 0.9 m long and can be used as: holdable, openable, tool.",data/world/physical.csv
v19,[TerrainPatch] Rectangular terrain surface patch on layer 0.,strata-python model3d/town.py
v20,A typical sun behind large cloud is 3 m long.,data/world/physical.csv
v21,[WorldDistrictSlice] Read-only district slice of the immutable master world.,strata-game world.py
v22,"A hedgerow stands at x -16.5, z 31 in the street.",market-world.json
v23,"A typical cat is 0.35 m high and can be used as: holdable, living.",data/world/physical.csv
v24,[TownDocument] Complete serializable 6-layer town description shared by strata-etch and strata-game.,strata-python model3d/town.py
v25,A typical corridor is 2.7 m high.,data/world/physical.csv
v26,"[3. Coordinate frames (three frames, one transform layer)] ignifx / Babylon Lite / Havok runtime: left-handed, Y-up, +Z forward (ADR-0011; Babylon Lite places scale(-1, 1, 1) on __root__).",strata-game docs/world-plan.md
v27,"Nobody has recorded what is inside Meadow Cottage, which is not the same as it being empty.",market-world.json
v28,A typical bedroom is 2.7 m high.,data/world/physical.csv
v29,[RoomSpec] One interior room footprint in building-local coordinates.,strata-python model3d/floorplan.py
v30,[1. Start with meanings] What changed during play?: Saved state: The door is locked and the delivery van is waiting.,design/strataville.md
v31,A typical ewe has 4 leg (support).,data/world/parts.csv
v32,Connecting road: a road inside a junction that links an incoming road to an outgoing one.,opendrive
v33,"Riverside Park is a district of Market Town: Across the stone bridge: bandstand hedge garden, cottage, and boathouse.",market-world.json
v34,A typical owl is 0.45 m high and can be used as: living.,data/world/physical.csv
v35,Traffic island: a safe place to stand between two halves of a crossing.,osm-highway
v36,A typical cliff is 3 m high.,data/world/physical.csv
v37,A typical soil is 0.6 m long.,data/world/physical.csv
v38,43 Market Row is a house standing on lot_house_43.,market-world.json
v39,"n_sq_south is a junction on the street network at x 0, z 6.5.",market-world.json
v40,"A bridge 4.6 m wide joins n_bridge_n to n_bridge_s, open both ways.",market-world.json
v41,Contains zone: one zone lies wholly inside another.,bot
v42,"[TownNetwork] Layer 1: graph of footpaths, roads, railway tracks, rivers, and bridges.",strata-python model3d/town.py
v43,Shop Floor is a room 7.4 by 6 m in Bramble's Potion Shop.,market-world.json
v44,Freight Depot is a station standing on lot_freight_depot.,market-world.json
v45,"A typical bucket is 0.3 m high and can be used as: container, holdable.",data/world/physical.csv
v46,A typical cloud with lightning and rain is 3 m long.,data/world/physical.csv
v47,Market Theatre is a theatre standing on lot_theatre.,market-world.json
v48,"A postbox stands at x 10.8, z -8.2 in the street.",market-world.json
v49,A typical desert island is 3 m high.,data/world/physical.csv
v50,Hallway is a room 6.8 by 3 m in Meadow Cottage.,market-world.json
v51,A typical pirate has 2 eye (sense).,data/world/parts.csv
v52,A patch of plaza 24 by 13 m covers part of the ground.,market-world.json
v53,"A typical bicycle is 1.05 m high and can be used as: rideable, rollable.",data/world/physical.csv
v54,A typical sunrise is 3 m high.,data/world/physical.csv
v55,A typical queen has 2 hand (limb).,data/world/parts.csv
v56,"[3. Coordinate frames (three frames, one transform layer)] Strata canonical & OpenUSD default / glTF 2.0: right-handed, Y-up, +Z front, metres (kilogramsPerUnit = 1).",strata-game docs/world-plan.md
v57,The drawer in 43 Market Row is known to be empty.,market-world.json
v58,"A fountain stands at x 0, z 2 in the street.",market-world.json
v59,[4. Link the layout to OpenUSD at every scale] Lane marking: Lane and permitted movements: Can a van turn here?,design/strataville.md
v60,"[TownEnvironment] Layer 5: default look, framing camera, sun arc offset, and river flow direction.",strata-python model3d/town.py
v61,"[5. Build offline and save changes separately] Publish together. Write the resolved graph, routing data, USD layers, reverse index and build manifest as one version. Check that every link resolves before replacing the previous build.",design/strataville.md
v62,Stainless Fork #1 (fork-7841) is inside drawer-4201 in 42 Market Row.,market-world.json
v63,[PlacementResult] Result emitted by any PlacementBackend.,strata-python model3d/placement.py
v64,"[6. First proof in Westhaven] Test the ramp with USD unloaded, then ban the van turn at Market: Before the ban a van can travel from exit 4 to Station but cannot return to exit 4. After the ban the outbound trip also fails.",design/strataville.md
```
