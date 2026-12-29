# Rater prompt: world taxonomy, round-2

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the projects they come from.

Each item is one statement, record or question about made-up game worlds and the things in them, from motorways down to the cutlery in a drawer. Columns: `id`, `item`, `from` (the file or standard it comes from, which is part of the item).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says. If it says several things, classify the first one named.
- level: the smallest thing the statement is about. A part takes the level of its whole, and a boundary the level of what it bounds.
- aspect: what you would know after reading it. If it says several things, the first one named. A record that first says what a thing is ("Ada's kitchen is a room 3 by 4 m") is `identity`. A definition of a link or rule takes the aspect that the link or rule records; a definition of a thing is `identity`.
- standing: how far you could go and still find it true: every thing of the kind, one world, one playthrough. What a word means is a typical fact, unless the statement says how a thing is recorded or how software tests it. A statement about records or software is a `build-rule`.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,level,aspect,standing,note
```

## The questions and their values

- **level**: what is it about, by size? Values: `fixture`, `being`, `any-level`, `land`, `room`, `building`, `item`, `network`
- **aspect**: what does it say about it? Values: `identity`, `permitted-use`, `form`, `placement`, `passage`, `condition`, `any-aspect`
- **standing**: where does it hold? Values: `play-fact`, `world-fact`, `typical-fact`, `build-rule`

## Definitions of the values

### playthrough fact (`play-fact`)

- **Definition**: A playthrough fact is a statement that holds only in one playthrough or save.
- **Scope**: Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- **Aliases**: play fact, runtime fact, save state
- **Near miss**: A drawer released as open: it starts so for everyone, so it is a `world-fact`.

### fact of one world (`world-fact`)

- **Definition**: A fact of one world is a statement that holds for one named thing or place in one world as released.
- **Scope**: Includes the size of plot 42 and which drawer holds fork 7841 before play. Kept with the world in strata-taxonomy. Excludes what a player has since moved (`play-fact`).
- **Aliases**: world fact, master fact, instance fact
- **Near miss**: A fact about the real world: worlds are fictional, so it never answers a factual question about our own.

### any level (`any-level`)

- **Definition**: Any level is a scope that covers statements true at more than one level.
- **Scope**: Includes coordinate frames, instance IDs and containment as an idea. Excludes a statement that merely mentions two levels: that takes the level of the thing it is about.
- **Aliases**: all levels
- **Near miss**: A fork in a drawer: two levels are named, and it is about the fork, so `item`.

### state (`condition`)

- **Definition**: State is an aspect that says how something is at a moment, among the ways it can be.
- **Scope**: Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- **Aliases**: condition, status
- **Near miss**: A precondition of an action, a rule about conditions.

### identity (`identity`)

- **Definition**: Identity is an aspect that says what something is and what it is called.
- **Scope**: Includes its concept, its name, its address and the definition of a word. Also a record that first says what a thing is and then its size or place. Excludes its shape (`form`).
- **Aliases**: kind, name, type
- **Near miss**: A size that is typical of a kind: that is `form`.

### building (`building`)

- **Definition**: A building is a structure with a roof and walls that people can go into or use from outside.
- **Scope**: As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- **Near miss**: A business such as a bakery, which can move out and leave the building standing (`business`).

### possible use (`permitted-use`)

- **Definition**: A possible use is an aspect that says what can be done with something or at it.
- **Scope**: Includes opening, holding, sitting, shopping hours and which game starts there. Excludes travelling through (`passage`).
- **Aliases**: permitted use, affordance, action, use
- **Near miss**: A door being open now, which is its `condition`.

### form (`form`)

- **Definition**: Form is an aspect that gives something's shape, size, parts, colour or material.
- **Scope**: Includes dimensions, joints, footprints and models. Excludes where it stands (`placement`).
- **Aliases**: shape, geometry, dimensions
- **Near miss**: A drawer being half open, which is its `condition`.

### access (`passage`)

- **Definition**: Access is an aspect that says who or what can get through or along, and to where.
- **Scope**: Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- **Aliases**: passage, connectivity, reachability
- **Near miss**: A corridor, which is a `room` that has passage.

### modelling rule (`build-rule`)

- **Definition**: A modelling rule is a statement that says how a world is described, checked, generated or stored.
- **Scope**: Includes coordinate conventions, record types and their fields, tests run by software and placement algorithms. Excludes what the world then contains (`world-fact`).
- **Aliases**: build rule, tooling, data format
- **Near miss**: A building regulation, or a rule of a game.

### room (`room`)

- **Definition**: A room is a space inside a building that walls or a change of use set apart.
- **Scope**: Includes a kitchen, a hallway and a stage area. Excludes a storey, which holds rooms, and a cupboard, which people do not go into (`container`).
- **Aliases**: cell space, interior space
- **Near miss**: A drawer's inside, which is a `compartment`.

### fixture (`fixture`)

- **Definition**: A fixture is an object that stays where the world puts it while people use it.
- **Scope**: Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- **Aliases**: furniture, furnishing, prop
- **Near miss**: A chair: it looks like furniture but is moved in use, so it is an `item`.

### landscape (`land`)

- **Definition**: Landscape is a surface that everything else in a world stands on, water included.
- **Scope**: Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- **Aliases**: land, ground, terrain
- **Near miss**: A road drawn as a grey patch: the patch is land and the way along it is `network`.

### placement (`placement`)

- **Definition**: Placement is an aspect that gives where something is relative to something else.
- **Scope**: Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- **Aliases**: position, location, whereabouts
- **Near miss**: A road joining two junctions: that is `passage`.

### whole record (`any-aspect`)

- **Definition**: A whole record is a scope that covers everything said about a thing at once.
- **Scope**: Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- **Aliases**: any aspect, all aspects
- **Near miss**: A size and a position in one record: the first named decides.

### item (`item`)

- **Definition**: An item is an object that can be picked up, carried or driven to another place.
- **Scope**: Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- **Aliases**: loose item, object, prop item
- **Near miss**: A cabinet: a removal van can carry it, but the world treats it as staying put (`fixture`).

### travel network (`network`)

- **Definition**: A travel network is a set of ways and meeting points that people and vehicles move along.
- **Scope**: Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- **Aliases**: road network, path graph
- **Near miss**: A computer network, which shares only the word.

### typical fact (`typical-fact`)

- **Definition**: A typical fact is a statement that holds for all or most things of a kind.
- **Scope**: Includes what a word means and typical sizes. Kept with concepts in strata-taxonomy. Excludes how a record or a software test works (`build-rule`) and a fact about one named drawer (`world-fact`).
- **Aliases**: default, common knowledge, general fact
- **Near miss**: A default that one world overrides: the override is a `world-fact`.

### being (`being`)

- **Definition**: A being is a person or animal that acts by itself in a world.
- **Scope**: Includes residents, shop customers and ducks. Excludes a statue or a toy bear (`fixture`, `item`).
- **Aliases**: agent, character
- **Near miss**: A business, which acts through people (`business`).

## Items

```csv
id,item,from
h01,A typical sun is 1 m across.,data/world/physical.csv
h02,"[WorldAssetHint] Client rendering hints for an Etch AssetRef (fitted scale, yaw, recolour/material, and LOD flag).",strata-game world.py
h03,"Room: a node with a centre, joined by edges to the rooms next to it.",scene-graph
h04,"[ContainerStatusReport] Headless status summary distinguishing unknown, empty, and populated containers.",strata-python model3d/placement.py
h05,Crossing: the part of a footway that takes people over a road.,osm-highway
h06,Painted Cutlery Cabinet has a drawer that slides from 0 to 0.28 m.,market-world.json
h07,[TownLot] Layer 2: buildable or assigned parcel on the town map.,strata-python model3d/town.py
h08,A typical hotel is 20 m high.,data/world/physical.csv
h09,A typical duck has 2 foot (support).,data/world/parts.csv
h10,"Road: the core element of the network, running along one reference line.",opendrive
h11,Land use: an area of the ground given to one purpose.,citygml-3
h12,Open: whether a joint of an object has moved past a threshold from closed.,omnigibson-states
h13,A typical lion is 1.2 m high and can be used as: living.,data/world/physical.csv
h14,"A typical shortcake is 0.15 m long and can be used as: edible, holdable.",data/world/physical.csv
h15,Oak Cutlery Cabinet has a drawer that slides from 0 to 0.35 m.,market-world.json
h16,[NetworkEdge] One navigable or infrastructure edge connecting two NetworkNodes.,strata-python model3d/town.py
h17,[get_building_interior] Return the lazy-loaded interior payload for building_id.,strata-game world.py
h18,[1. Start with meanings] What is true here?: World graph: Westhaven Bakery occupies unit 7.,design/strataville.md
h19,Place: an obstacle-free location in a map that a robot can move between in a straight line.,scene-graph
h20,"[DistrictChunk] One sparse square world chunk indexing the buildings, props, and terrain patches inside it.",strata-python model3d/town.py
h21,Oak Cutlery Cabinet stands in 42 Market Row.,market-world.json
h22,[1. Start with meanings] Where is this one?: Physical layout: Unit 7 faces High Street. Its door is 12 m from the corner.,design/strataville.md
h23,"[1. Start with meanings] What kinds of things can be related, and how?: Domain ontology: A business occupies premises. A door provides access to a space.",design/strataville.md
h24,"A footpath 4 m wide joins n_h42 to n_h43, open both ways.",market-world.json
h25,"Unoccupied space: a volume that does not block space, such as a room or the clear height above a road.",citygml-3
h26,[WorldInteriorPayload] Lazy-loaded building interior slice in building-local RH Y-up metres.,strata-game world.py
h27,"Pedestrian street: a street mainly for people on foot, sometimes open to vehicles for part of the day.",osm-highway
h28,[3. Decide what is fixed before generating anything] Kitchen: Cabinet dimensions and drawer travel: Utensils that fit the drawer,design/strataville.md
h29,portal_wall_partition_partition_door is an interior door you can walk through in Meadow Cottage.,market-world.json
h30,A typical landslide is 3 m high.,data/world/physical.csv
h31,[WorldDistrictSummary] Named neighbourhood grouping sparse town chunks and building IDs.,strata-game world.py
h32,"Road reference line: the horizontal alignment of a road, from which everything else on it is positioned.",opendrive
h33,A typical window is 1.2 m high.,data/world/physical.csv
h34,Track: a road mainly for farm or forestry use.,osm-highway
h35,A typical sunrise over mountains is 3 m high.,data/world/physical.csv
h36,[Reuse the existing tables] Meaning links distinguish the noun shop (oewn-04209460-n) from the verb (oewn-02330964-v). Preserve each mapping's scope and review status. A broader match cannot justify treating two concepts as identical.,design/strataville.md
h37,Potted Cactus #1 (cactus-9001) is on top of shelf-potion-1 in Bramble's Potion Shop.,market-world.json
h38,A typical milky way is 3 m high.,data/world/physical.csv
h39,Foyer is a room 9 by 3.7 m in Market Theatre.,market-world.json
h40,44 East Terrace is a terrace house standing on lot_house_44.,market-world.json
h41,On top: whether one object touches another that lies beneath it.,omnigibson-states
h42,Road elevation: the height profile along the reference line of a road.,opendrive
h43,A typical wind face is 3 m long.,data/world/physical.csv
h44,Hedge Bandstand is a bandstand standing on lot_bandstand.,market-world.json
h45,A patch of water 112 by 4 m covers part of the ground.,market-world.json
h46,"Interface: the surface where two elements, two zones, or an element and a zone meet.",bot
h47,Going into Corner Bakery can start the game cube-cakes.,market-world.json
h48,A typical valley is 3 m high.,data/world/physical.csv
h49,"n_bridge_n is a crossing on the street network at x 0, z 14.8.",market-world.json
h50,A typical room is 2.7 m high.,data/world/physical.csv
```
