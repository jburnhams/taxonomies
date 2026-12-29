# Rater prompt: world taxonomy, round-1

You are classifying 50 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the projects they come from.

Each item is one statement, record or question about made-up game worlds and the things in them, from motorways down to the cutlery in a drawer. Columns: `id`, `item`, `from` (the file or standard it comes from, which is part of the item).

For every item, answer all three questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says. If it says several things, classify the first one named.
- level: the smallest thing the statement is about. A part takes the level of its whole, and a boundary the level of what it bounds.
- aspect: what you would know after reading it. If it says several things, the first one named. A definition of a link or rule takes the aspect that the link or rule records; a definition of a thing is `identity`.
- standing: how far you could go and still find it true: every thing of the kind, one world, one playthrough. A statement about our records or software is a build rule.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,level,aspect,standing,note
```

## The questions and their values

- **level**: what is it about, by size? Values: `network`, `being`, `item`, `land`, `any-level`, `building`, `fixture`, `room`
- **aspect**: what does it say about it? Values: `condition`, `identity`, `any-aspect`, `passage`, `placement`, `form`, `permitted-use`
- **standing**: where does it hold? Values: `build-rule`, `typical-fact`, `world-fact`, `play-fact`

## Definitions of the values

### build rule (`build-rule`)

- **Definition**: A build rule is a statement that says how a world is described, checked, generated or stored.
- **Scope**: Includes coordinate conventions, record types in code and placement algorithms. Excludes what the world then contains (`world-fact`).
- **Aliases**: tooling, data format
- **Near miss**: A building regulation, or a rule of a game.

### any level (`any-level`)

- **Definition**: Any level is a scope that covers statements true at more than one level.
- **Scope**: Includes coordinate frames, instance IDs and containment as an idea. Excludes a statement that merely mentions two levels: that takes the level of the thing it is about.
- **Aliases**: all levels
- **Near miss**: A fork in a drawer: two levels are named, and it is about the fork, so `item`.

### travel network (`network`)

- **Definition**: A travel network is a set of ways and meeting points that people and vehicles move along.
- **Scope**: Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- **Aliases**: road network, path graph
- **Near miss**: A computer network, which shares only the word.

### being (`being`)

- **Definition**: A being is a person or animal that acts by itself in a world.
- **Scope**: Includes residents, shop customers and ducks. Excludes a statue or a toy bear (`fixture`, `item`).
- **Aliases**: agent, character
- **Near miss**: A business, which acts through people (`business`).

### world fact (`world-fact`)

- **Definition**: A world fact is a statement that holds for one named thing or place in one world as released.
- **Scope**: Includes the size of plot 42 and which drawer holds fork 7841 before play. Kept with the world in strata-taxonomy. Excludes what a player has since moved (`play-fact`).
- **Aliases**: master fact, instance fact
- **Near miss**: A fact about the real world: worlds are fictional, so a world fact never answers a factual question about our own.

### identity (`identity`)

- **Definition**: Identity is an aspect that says what something is and what it is called.
- **Scope**: Includes its concept, its name, its address and the definition of a word. Excludes its shape (`form`).
- **Aliases**: kind, name, type
- **Near miss**: A size that is typical of a kind: that is `form`.

### form (`form`)

- **Definition**: Form is an aspect that gives something's shape, size, parts, colour or material.
- **Scope**: Includes dimensions, joints, footprints and models. Excludes where it stands (`placement`).
- **Aliases**: shape, geometry, dimensions
- **Near miss**: A drawer being half open, which is its `condition`.

### any aspect (`any-aspect`)

- **Definition**: Any aspect is a scope that covers statements about the whole of a thing at once.
- **Scope**: Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- **Aliases**: all aspects
- **Near miss**: A size and a position in one record: the first named decides.

### passage (`passage`)

- **Definition**: Passage is an aspect that says who or what can get through or along, and to where.
- **Scope**: Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- **Aliases**: access, connectivity, reachability
- **Near miss**: A corridor, which is a `room` that has passage.

### permitted use (`permitted-use`)

- **Definition**: Permitted use is an aspect that says what can be done with something or at it.
- **Scope**: Includes opening, holding, sitting, shopping hours and which game starts there. Excludes travelling through (`passage`).
- **Aliases**: affordance, action, use
- **Near miss**: A door being open now, which is its `condition`.

### land (`land`)

- **Definition**: Land is a surface that everything else in a world stands on, water included.
- **Scope**: Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- **Aliases**: ground, terrain
- **Near miss**: A road drawn as a grey patch: the patch is land and the way along it is `network`.

### typical fact (`typical-fact`)

- **Definition**: A typical fact is a statement that holds for all or most things of a kind.
- **Scope**: Includes definitions and typical sizes. Kept with concepts in strata-taxonomy. Excludes a fact about one named drawer (`world-fact`).
- **Aliases**: default, common knowledge, general fact
- **Near miss**: A default that one world overrides: the override is a `world-fact`.

### play fact (`play-fact`)

- **Definition**: A play fact is a statement that holds only in one playthrough or save.
- **Scope**: Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- **Aliases**: runtime fact, save state
- **Near miss**: A drawer released as open: it starts so for everyone, so it is a `world-fact`.

### placement (`placement`)

- **Definition**: Placement is an aspect that gives where something is relative to something else.
- **Scope**: Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- **Aliases**: position, location, whereabouts
- **Near miss**: A road joining two junctions: that is `passage`.

### room (`room`)

- **Definition**: A room is a space inside a building that walls or a change of use set apart.
- **Scope**: Includes a kitchen, a hallway and a stage area. Excludes a storey, which holds rooms, and a cupboard, which people do not go into (`container`).
- **Aliases**: cell space, interior space
- **Near miss**: A drawer's inside, which is a `compartment`.

### item (`item`)

- **Definition**: An item is an object that can be picked up, carried or driven to another place.
- **Scope**: Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- **Aliases**: loose item, object, prop item
- **Near miss**: A cabinet: a removal van can carry it, but the world treats it as staying put (`fixture`).

### building (`building`)

- **Definition**: A building is a structure with a roof and walls that people can go into or use from outside.
- **Scope**: As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- **Near miss**: A business such as a bakery, which can move out and leave the building standing (`business`).

### fixture (`fixture`)

- **Definition**: A fixture is an object that stays where the world puts it while people use it.
- **Scope**: Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- **Aliases**: furniture, furnishing, prop
- **Near miss**: A chair: it looks like furniture but is moved in use, so it is an `item`.

### condition (`condition`)

- **Definition**: Condition is an aspect that says what state something is in and what may change.
- **Scope**: Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- **Aliases**: state, status
- **Near miss**: A precondition of an action, a rule about conditions.

## Items

```csv
id,item,from
r01,A typical water wave is 3 m high.,data/world/physical.csv
r02,Spellbook #1 (book-9001) is on top of shelf-potion-1 in Bramble's Potion Shop.,market-world.json
r03,[CoordinateFrame] Explicit coordinate convention carried by every world slice and payload.,strata-game world.py
r04,Road intersection: a stretch of traffic space that several roads share.,citygml-3
r05,"[6. First proof in Westhaven] Take the fork, save and reload the district: The fork exists once, in its new location, with the same meaning and identity.",design/strataville.md
r06,Meadow Cottage is a cottage standing on lot_cottage_1.,market-world.json
r07,A typical factory is 20 m high.,data/world/physical.csv
r08,Brick Oven stands in Corner Bakery.,market-world.json
r09,A typical sun behind rain cloud is 3 m long.,data/world/physical.csv
r10,A typical king has 2 foot (support).,data/world/parts.csv
r11,Prop Crate (prop-theatre-box-1) is on top of stage-theatre-1 in Market Theatre.,market-world.json
r12,Junction: the place where three or more roads meet and traffic can change from one to another.,opendrive
r13,Motorway: a restricted-access major road with its two directions divided.,osm-highway
r14,A typical cyclone is 3 m long.,data/world/physical.csv
r15,[4. Link the layout to OpenUSD at every scale] Fork: Individual item and shared meaning: Who owns it and where is it now?,design/strataville.md
r16,"Inside: whether one object is within another, tested by rays along the axes.",omnigibson-states
r17,A typical rainbow is 3 m long.,data/world/physical.csv
r18,Going into Market Theatre can start the game silly-theatre.,market-world.json
r19,"Lane: a strip of a road, attached to the reference line, that serves one function such as driving or biking.",opendrive
r20,"A typical desk is 0.75 m high and can be used as: immovable, support_surface.",data/world/physical.csv
r21,"Object: a thing with a class, a centre and a bounding box, linked to the room it is in.",scene-graph
r22,[SceneSynthesizerAdapter] Replaceable adapter wrapping optional scene_synthesizer (or an injected callable in tests).,strata-python model3d/placement.py
r23,Town Library is a library standing on lot_library.,market-world.json
r24,Attached to: a rigid or flexible join from a child object to its one parent.,omnigibson-states
r25,A typical mount fuji is 3 m high.,data/world/physical.csv
r26,Bramble's Potion Shop is a potion shop standing on lot_potion_shop.,market-world.json
r27,"[1. Ownership] What is inside?: Persistent master instance IDs and containment (or unknown): Tray geometry, packing and contact surfaces: Ephemeral moves during a game/run",strata-game docs/world-plan.md
r28,A typical town is 10 m high.,data/world/physical.csv
r29,Bakery Floor is a room 7.2 by 6.8 m in Corner Bakery.,market-world.json
r30,portal_wall_south_front_door is an exterior door you can walk through in Corner Bakery.,market-world.json
r31,"n_clock is a door on the street network at x 0, z 1.2.",market-world.json
r32,"Turn restriction: a from way, a via and a to way that vehicles may not, or may only, follow in that order.",osm-restriction
r33,Storey: a level part of a building that holds horizontally connected spaces.,bot
r34,Corner Bakery is a bakery standing on lot_bakery.,market-world.json
r35,[1. Start with meanings] What is typical?: Reusable defaults: A drawer is usually openable.,design/strataville.md
r36,"lot_boathouse is a 6.2 by 6.6 m plot zoned park, reached from n_boathouse.",market-world.json
r37,"[5. Build offline and save changes separately] Validate the graph. Check endpoints, movements and required destinations. Distinguish an intentional one-way route from an inaccessible shop.",design/strataville.md
r38,[BddlReport] Result of evaluating grounded BDDL goal predicates against a WorldStateSnapshot.,strata-python model3d/placement.py
r39,[WorldFurniture] Interior furniture item or articulated container in building-local coordinates.,strata-game world.py
r40,A typical queen has 2 foot (support).,data/world/parts.csv
r41,"Cell space: the basic unit of indoor space, such as a room or a corridor.",indoorgml-2
r42,"[1. Start with meanings] Which sense of the word?: Shared vocabulary: “Shop” as a place, distinct from the verb",design/strataville.md
r43,Navigable space: an indoor space that people can move through.,indoorgml-2
r44,"[5. Build offline and save changes separately] Resolve meanings. Pin the vocabulary snapshot, mappings, rules, assets and world seed. Flag ambiguous types and missing references.",design/strataville.md
r45,"A typical desk has 1 drawer (storage), joined by a slide joint.",data/world/parts.csv
r46,Cell boundary: the surface or line that bounds a cell of indoor space.,indoorgml-2
r47,A typical rabbit has 1 head (body).,data/world/parts.csv
r48,[Reuse the existing tables] Parts describes four spinning wheels for a typical automobile. A wheel is a component. A fork in a drawer is movable contents. Taking out the fork changes containment without changing the drawer's design.,design/strataville.md
r49,A patch of cobble 22 by 13 m covers part of the ground.,market-world.json
r50,A typical robot has 2 hand (limb).,data/world/parts.csv
```
