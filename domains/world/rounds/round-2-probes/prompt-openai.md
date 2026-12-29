# Rater prompt: world taxonomy, round 2, second set

You are classifying 23 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the projects they come from.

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

- **level**: what is it about, by size? Values: `building`, `fixture`, `item`, `any-level`, `land`, `network`, `room`, `being`
- **aspect**: what does it say about it? Values: `form`, `condition`, `any-aspect`, `identity`, `placement`, `passage`, `permitted-use`
- **standing**: where does it hold? Values: `build-rule`, `typical-fact`, `play-fact`, `world-fact`

## Definitions of the values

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

### whole record (`any-aspect`)

- **Definition**: A whole record is a scope that covers everything said about a thing at once.
- **Scope**: Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- **Aliases**: any aspect, all aspects
- **Near miss**: A size and a position in one record: the first named decides.

### state (`condition`)

- **Definition**: State is an aspect that says how something is at a moment, among the ways it can be.
- **Scope**: Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- **Aliases**: condition, status
- **Near miss**: A precondition of an action, a rule about conditions.

### building (`building`)

- **Definition**: A building is a structure with a roof and walls that people can go into or use from outside.
- **Scope**: As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- **Near miss**: A business such as a bakery, which can move out and leave the building standing (`business`).

### playthrough fact (`play-fact`)

- **Definition**: A playthrough fact is a statement that holds only in one playthrough or save.
- **Scope**: Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- **Aliases**: play fact, runtime fact, save state
- **Near miss**: A drawer released as open: it starts so for everyone, so it is a `world-fact`.

### travel network (`network`)

- **Definition**: A travel network is a set of ways and meeting points that people and vehicles move along.
- **Scope**: Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- **Aliases**: road network, path graph
- **Near miss**: A computer network, which shares only the word.

### modelling rule (`build-rule`)

- **Definition**: A modelling rule is a statement that says how a world is described, checked, generated or stored.
- **Scope**: Includes coordinate conventions, record types and their fields, tests run by software and placement algorithms. Excludes what the world then contains (`world-fact`).
- **Aliases**: build rule, tooling, data format
- **Near miss**: A building regulation, or a rule of a game.

### access (`passage`)

- **Definition**: Access is an aspect that says who or what can get through or along, and to where.
- **Scope**: Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- **Aliases**: passage, connectivity, reachability
- **Near miss**: A corridor, which is a `room` that has passage.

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

### landscape (`land`)

- **Definition**: Landscape is a surface that everything else in a world stands on, water included.
- **Scope**: Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- **Aliases**: land, ground, terrain
- **Near miss**: A road drawn as a grey patch: the patch is land and the way along it is `network`.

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

### placement (`placement`)

- **Definition**: Placement is an aspect that gives where something is relative to something else.
- **Scope**: Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- **Aliases**: position, location, whereabouts
- **Near miss**: A road joining two junctions: that is `passage`.

### identity (`identity`)

- **Definition**: Identity is an aspect that says what something is and what it is called.
- **Scope**: Includes its concept, its name, its address and the definition of a word. Also a record that first says what a thing is and then its size or place. Excludes its shape (`form`).
- **Aliases**: kind, name, type
- **Near miss**: A size that is typical of a kind: that is `form`.

### item (`item`)

- **Definition**: An item is an object that can be picked up, carried or driven to another place.
- **Scope**: Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- **Aliases**: loose item, object, prop item
- **Near miss**: A cabinet: a removal van can carry it, but the world treats it as staying put (`fixture`).

### fixture (`fixture`)

- **Definition**: A fixture is an object that stays where the world puts it while people use it.
- **Scope**: Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- **Aliases**: furniture, furnishing, prop
- **Near miss**: A chair: it looks like furniture but is moved in use, so it is an `item`.

### typical fact (`typical-fact`)

- **Definition**: A typical fact is a statement that holds for all or most things of a kind.
- **Scope**: Includes what a word means and typical sizes. Kept with concepts in strata-taxonomy. Excludes how a record or a software test works (`build-rule`) and a fact about one named drawer (`world-fact`).
- **Aliases**: default, common knowledge, general fact
- **Near miss**: A default that one world overrides: the override is a `world-fact`.

## Items

```csv
id,item,from
q01,The piano is still on the depot floor and the sofa is already in the van.,web/src/games/freight-shift/depot.ts
q02,Stainless Fork #3 is in the drawer at 42 Market Row when the town is loaded for the first time.,domains/world/market-world.json
q03,Plays are put on in the auditorium of Market Theatre.,domains/world/market-world.json
q04,You can sit on the benches in the market square.,domains/world/market-world.json
q05,"If a later build removes something that a save mentions, the game reports it before loading.",design/strataville.md
q06,"The player has put Stainless Fork #3 on the kitchen table, so it is no longer in the drawer.",design/strataville.md
q07,A jar may be full or empty.,data/world/physical.csv
q08,The cutlery drawer slides out by up to 0.35 m.,domains/world/market-world.json
q09,"Every fork keeps one ID for good, wherever it is put.",design/strataville.md
q10,High Street runs between Market and Station.,design/strataville.md
q11,In this save the cutlery drawer at 42 Market Row has been left half open.,design/strataville.md
q12,The kitchen chair at 42 Market Row got broken on this go.,data/world/physical.csv
q13,From the hallway of Meadow Cottage you can walk into the main room.,domains/world/market-world.json
q14,Swapping the bakery's sign changes how the shop looks and nothing else about it.,design/strataville.md
q15,The gate is too narrow for a delivery van and wide enough for a bicycle.,design/strataville.md
q16,Meadow Cottage's front door starts the game unlocked.,data/world/physical.csv
q17,The robot postie is waiting two squares short of the red door.,web/src/games/post-island/rules.ts
q18,"The squirrel has picked up the key, so the gate now lets it through.",web/src/games/treasure-maze/rules.ts
q19,The auditorium of Market Theatre has a stage at one end.,domains/world/market-world.json
q20,A van can drive from exit 4 to the station but cannot come back up the ramp.,design/strataville.md
q21,Behind the display counter is where the baker stands.,domains/world/market-world.json
q22,The hallway of Meadow Cottage lies along the front of the house.,domains/world/market-world.json
q23,Customers order at the display counter in Corner Bakery.,domains/world/market-world.json
```
