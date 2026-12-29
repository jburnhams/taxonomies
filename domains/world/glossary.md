# World taxonomy: glossary

**In one line**: one entry per concept needed to describe a game world, from a motorway to a fork in a drawer, with the
word to use, the other words people use for it, a definition, an example and a near miss.

**Status**: 2026-12-29. All 82 entries are `candidate`: 20 are the values of the chosen facet set
([`facets.md`](./facets.md)) and the rest are the words the world is described in. Every name has been read cold by two
model families, and round 1 has tested the facet values; round 2 tests the entries changed since. Field rules: [`design/spec.md` §4](../../design/spec.md#4-glossarymd).

**What is not here**: the everyday kinds of thing a world holds (bakery, lamp post, fork, oak tree). They are concepts in
strata-taxonomy, with their sizes and parts. This glossary has the words that say how such things make up a world. Road
classes are here only where they change who may travel (`motorway`, `slip-road`, `street`).

**Counts** in Warrant are uses / files from [`count.py`](./count.py), first in the public docs and code, then in
learning-research's private town and driving notes. They take every sense of the word.

## Label choices for Jonathan's veto (J8)

Thirteen first-draft names were misread by a reader who saw only the name, and were replaced by names two readers understood
([name test](./rounds/round-1/results.md#name-test)). The IDs in code marks did not change.

| ID | Was | Now |
|---|---|---|
| `land` | land | **world surface** |
| `passage` | passage | **access** |
| `permitted-use` | permitted use | **possible use** |
| `condition` | condition | **state** |
| `any-aspect` | any aspect | **whole record** |
| `world-fact` | world fact | **fact of one world** |
| `play-fact` | play fact | **playthrough fact** |
| `build-rule` | build rule | **modelling rule** |
| `world-instance` | world instance | **individual thing** |
| `crossing` | crossing | **pedestrian crossing** |
| `support` | support | **support link** |
| `attachment` | attachment | **attachment link** |
| `openness` | openness | **degree of opening** |

Choices made while drafting, which the readers understood:

1. **`plot`**, not "lot": the code says lot, which is the American word, and "parcel" is something Post Island posts.
2. **`premises`** for one flat or shop inside a building, since "unit" also means a measure and a wall unit.
3. **`fixture`** for what stays put and **`item`** for what can be carried off, because "furniture" is used for both
   an oven and a chair.
4. **`doorway`**, not "portal": in a game a portal is also a magic door.
5. **`road segment`**, not "edge" or "section": "edge" is also the edge of a table.
6. **`world revision`**, not "release": the field in the API is `world_revision`.
7. **`footpath`** and **`pavement`** in the British sense.
8. **`permitted movement`** for one legal step and **`route`** for a chain of them.
9. **`play state`**, not "game state", which can also mean score and level.

## Level values (`level`)

### sky (`sky`)

- **Definition**: Sky is a space above a world where its sun, moon, clouds and weather are.
- **Scope**: Includes sunlight, rain, wind and a sunset. Excludes the ground the rain falls on (`land`).
- **Aliases**: weather, environment
- **Example**: `TownEnvironment`, the sun's offset, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: A kite or a bird: it is in the sky and is an `item` or a `being`.
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "sky" 4 / 1, notes 13 / 3; "weather" 2 / 2, notes 13 / 7; "sun" 4 / 2, notes 12 / 4
- **History**: 2026-12-29 added after round 2: all three raters said that no level fits a sun, a sunrise or the wind.

### world surface (`land`)

- **Definition**: A world surface is a layer that everything else in a world stands on, water included.
- **Scope**: Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- **Aliases**: land, ground, terrain
- **Example**: grid patches, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A road drawn as a grey patch: the patch is land and the way along it is `network`.
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "ground" 4 / 2, notes 10 / 6; "terrain" 5 / 1, notes 1 / 1; "river" 10 / 5, notes 29 / 9
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "land" after the name test: OpenAI and Claude both took "land" to leave out water ("ground or water" was understood, but a name may not hold an "or"; "landscape" left out water for one reader).

### travel network (`network`)

- **Definition**: A travel network is a set of ways and meeting points that people and vehicles move along.
- **Scope**: Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- **Aliases**: road network, path graph
- **Example**: `TownNetwork`, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: A computer network, which shares only the word.
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "network" 15 / 3, notes 3 / 3; "road" 33 / 4, notes 67 / 13; "footpath" 30 / 2, notes 3 / 3
- **History**: 2026-12-29 added (first draft).

### building (`building`)

- **Definition**: A building is a structure with a roof and walls that people can go into or use from outside.
- **Scope**: As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings, and the business or household in it. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- **Example**: `house_42`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A business such as a bakery, which can move out and leave the building standing (`business`).
- **Kind**: thing
- **Facet**: `level`
- **Matches**: only the word is shared with `taxonomies:building` (making a taxonomy)
- **Status**: candidate
- **Warrant**: "building" 200 / 10, notes 35 / 9; "house" 61 / 6, notes 3 / 3
- **History**: 2026-12-29 added (first draft).

### room (`room`)

- **Definition**: A room is a space inside a building that walls or a change of use set apart.
- **Scope**: Includes a kitchen, a hallway and a stage area. Excludes a storey, which holds rooms, and a cupboard, which people do not go into (`container`).
- **Aliases**: cell space, interior space
- **Example**: kitchen of house_42, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A drawer's inside, which is a `compartment`.
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "room" 122 / 5, notes 11 / 5
- **History**: 2026-12-29 added (first draft).

### fixture (`fixture`)

- **Definition**: A fixture is an object that stays where the world puts it while people use it.
- **Scope**: Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- **Aliases**: furniture, furnishing, prop
- **Example**: `cabinet_4201`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A chair: it looks like furniture but is moved in use, so it is an `item`.
- **Kind**: thing
- **Related**: `street-furniture`
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "furniture" 32 / 5, notes 5 / 2; "fixture" 18 / 1, notes 1 / 1; "prop" 175 / 5, notes 15 / 8
- **History**: 2026-12-29 added (first draft).

### item (`item`)

- **Definition**: An item is an object that can be picked up, carried or driven to another place.
- **Scope**: Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- **Aliases**: loose item, object, prop item
- **Example**: `fork-7841`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A cabinet: a removal van can carry it, but the world treats it as staying put (`fixture`).
- **Kind**: thing
- **Facet**: `level`
- **Matches**: only the word is shared with `learning:item` and `taxonomies:item`
- **Status**: candidate
- **Warrant**: "item" 200 / 8, notes 3 / 2; "object" 6 / 3, notes 7 / 5
- **History**: 2026-12-29 added (first draft).

### being (`being`)

- **Definition**: A being is a person or animal that acts by itself in a world.
- **Scope**: Includes residents, shop customers and ducks. Excludes a statue or a toy bear (`fixture`, `item`).
- **Aliases**: agent, character
- **Example**: None yet: our town data has no people or animals in it yet.
- **Near miss**: A business, which acts through people (`business`).
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "animal" 2 / 1, notes 14 / 2; "character" 9 / 1, notes 2 / 2; "person" 2 / 2, notes 17 / 8
- **History**: 2026-12-29 added (first draft).

### any level (`any-level`)

- **Definition**: Any level is a scope that covers statements true at more than one level.
- **Scope**: Includes coordinate frames, instance IDs and containment as an idea. Excludes a statement that merely mentions two levels: that takes the level of the thing it is about.
- **Aliases**: all levels
- **Example**: `CoordinateFrame`, in strata-python [usd.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/usd.py).
- **Near miss**: A fork in a drawer: two levels are named, and it is about the fork, so `item`.
- **Kind**: thing
- **Facet**: `level`
- **Status**: candidate
- **Warrant**: "frame" 67 / 8, notes 10 / 7; "id" 971 / 10, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

## Aspect values (`aspect`)

### identity (`identity`)

- **Definition**: Identity is an aspect that says what something is and what it is called.
- **Scope**: Includes its concept, its name, its address and the definition of a word. Also a record that first says what a thing is and then its size or place. Excludes its shape (`form`).
- **Aliases**: kind, name, type
- **Example**: 42 Market Row is a townhouse, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A size that is typical of a kind: that is `form`.
- **Kind**: property
- **Facet**: `aspect`
- **Matches**: only the word is shared with `voice:identity`
- **Status**: candidate
- **Warrant**: "concept" 303 / 9, notes 2 / 1; "name" 308 / 9, notes 9 / 5; "kind" 121 / 8, notes 2 / 1
- **History**: 2026-12-29 added (first draft). 2026-12-29 redefined after round 1: what a thing is comes first in a record that says several things.

### form (`form`)

- **Definition**: Form is an aspect that gives something's shape, size, parts, colour or material.
- **Scope**: Includes dimensions, joints, footprints and models. Excludes where it stands (`placement`).
- **Aliases**: shape, geometry, dimensions
- **Example**: The drawer's typical height and mass in physical defaults ([strataville.md](../../design/strataville.md)).
- **Near miss**: A drawer being half open, which is its `condition`.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "size" 251 / 7, notes 11 / 5; "part" 247 / 7, notes 19 / 7; "shape" 87 / 6, notes 12 / 6
- **History**: 2026-12-29 added (first draft).

### placement (`placement`)

- **Definition**: Placement is an aspect that gives where something is relative to something else.
- **Scope**: Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- **Aliases**: position, location, whereabouts
- **Example**: local_pos and parent_instance_id, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A road joining two junctions: that is `passage`.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "placement" 34 / 4, notes 2 / 2; "position" 10 / 4, notes 20 / 6; "inside" 35 / 7, notes 8 / 6
- **History**: 2026-12-29 added (first draft).

### access (`passage`)

- **Definition**: Access is an aspect that says who or what can get through or along, and to where.
- **Scope**: Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- **Aliases**: passage, connectivity, reachability
- **Example**: Exit 4 to Market to High Street ([strataville.md](../../design/strataville.md)).
- **Near miss**: A corridor, which is a `room` that has passage.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "path" 142 / 6, notes 20 / 8; "route" 7 / 2, notes 33 / 8; "movement" 5 / 1, notes 6 / 5
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "passage" after the name test: both readers took "passage" for a corridor.

### possible use (`permitted-use`)

- **Definition**: A possible use is an aspect that says what can be done with something or at it.
- **Scope**: Includes opening, holding, sitting, shopping hours and which game starts there. Excludes travelling through (`passage`).
- **Aliases**: permitted use, affordance, action, use
- **Example**: game_slug on the clock tower, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A door being open now, which is its `condition`.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "affordance" 143 / 4, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "permitted use" after the name test: Claude took "permitted" for what rules allow.

### state (`condition`)

- **Definition**: State is an aspect that says how something is at a moment, among the ways it can be.
- **Scope**: Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- **Aliases**: condition, status
- **Example**: contents_known on cottage_1, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A precondition of an action, a rule about conditions.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "state" 106 / 6, notes 5 / 3; "openness" 20 / 3, notes 0 / 0; "unknown" 23 / 7, notes 1 / 1
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "condition" after the name test: both readers took "condition" for wear and damage.

### whole record (`any-aspect`)

- **Definition**: A whole record is a scope that covers everything said about a thing at once.
- **Scope**: Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- **Aliases**: any aspect, all aspects
- **Example**: `get_district_slice`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A size and a position in one record: the first named decides.
- **Kind**: property
- **Facet**: `aspect`
- **Status**: candidate
- **Warrant**: "slice" 29 / 5, notes 0 / 0; "revision" 46 / 4, notes 1 / 1
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "any aspect" after the name test: neither reader saw that "any aspect" means all of it together.

## Standing values (`standing`)

### typical fact (`typical-fact`)

- **Definition**: A typical fact is a statement that holds for all or most things of a kind.
- **Scope**: Includes what a word means and typical sizes. Kept with concepts in strata-taxonomy. Includes a definition in an outside standard, however technical. Excludes a statement about our own records or software (`build-rule`) and a fact about one named drawer (`world-fact`).
- **Aliases**: default, common knowledge, general fact
- **Example**: A drawer is usually 0.2 m high in physical defaults ([strataville.md](../../design/strataville.md)).
- **Near miss**: A default that one world overrides: the override is a `world-fact`.
- **Kind**: property
- **Facet**: `standing`
- **Status**: candidate
- **Warrant**: "typical" 95 / 4, notes 0 / 0; "default" 120 / 9, notes 2 / 1; "fact" 34 / 4, notes 3 / 2
- **History**: 2026-12-29 added (first draft). 2026-12-29 redefined after round 1: a definition that says how something is recorded or tested is a `build-rule`. Redefined again after round 2: that split one rater from the others, so every outside definition is a typical fact.

### fact of one world (`world-fact`)

- **Definition**: A fact of one world is a statement that holds for one named thing or place in one world as released.
- **Scope**: Includes the size of plot 42 and which drawer holds fork 7841 before play. Kept with the world in strata-taxonomy. Excludes what a player has since moved (`play-fact`).
- **Aliases**: world fact, master fact, instance fact
- **Example**: drawer-4201 holds six forks, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A fact about the real world: worlds are fictional, so it never answers a factual question about our own.
- **Kind**: property
- **Facet**: `standing`
- **Status**: candidate
- **Warrant**: "instance" 186 / 7, notes 0 / 0; "master" 20 / 6, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "world fact" after the name test: Claude took "world fact" for something true everywhere in a world.

### playthrough fact (`play-fact`)

- **Definition**: A playthrough fact is a statement that holds only in one playthrough or save.
- **Scope**: Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- **Aliases**: play fact, runtime fact, save state
- **Example**: The door is locked and the delivery van is waiting ([strataville.md](../../design/strataville.md)).
- **Near miss**: A drawer released as open: it starts so for everyone, so it is a `world-fact`.
- **Kind**: property
- **Related**: `play-state`
- **Facet**: `standing`
- **Status**: candidate
- **Warrant**: "save" 4 / 1, notes 7 / 6; "session" 19 / 1, notes 3 / 2; "state" 106 / 6, notes 5 / 3
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "play fact" after the name test: both readers took "play fact" for a rule of play.

### modelling rule (`build-rule`)

- **Definition**: A modelling rule is a statement that says how a world is described, checked, generated or stored.
- **Scope**: Includes coordinate conventions, record types and their fields, tests run by software and placement algorithms. Excludes what the world then contains (`world-fact`).
- **Aliases**: build rule, tooling, data format
- **Example**: `DeterministicPlacementBackend`, in strata-python [placement.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/placement.py).
- **Near miss**: A building regulation, or a rule of a game.
- **Kind**: property
- **Facet**: `standing`
- **Status**: candidate
- **Warrant**: "placement" 34 / 4, notes 2 / 2; "generator" 35 / 6, notes 11 / 2; "schema" 12 / 5, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "build rule" after the name test: both readers took "build rule" for how a building goes together.

## The world and its records

### game world (`world`)

- **Definition**: A game world is a made-up place that is described in enough detail to be built, visited and asked about.
- **Scope**: Includes Market World and StrataVille. Excludes the real world, and a map drawn only for one level of one game.
- **Aliases**: world
- **Example**: `market-town`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A scene: what is drawn at one moment of a world.
- **Kind**: thing
- **Related**: `world-graph`, `layout`
- **Status**: candidate
- **Warrant**: "world" 232 / 9, notes 12 / 5; "town" 65 / 6, notes 51 / 12
- **History**: 2026-12-29 added (first draft).

### individual thing (`world-instance`)

- **Definition**: An individual thing is a particular thing in a game world, with an identity that lasts when it moves, is renamed or is redrawn.
- **Scope**: Includes fork 7841, a junction and a shop. Excludes the kind it belongs to (a concept) and the model that draws it (an asset).
- **Aliases**: world instance, instance, entity, world entity
- **Example**: `urn:strata:instance:fork-7841`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A USD instance, a repeated copy of a prototype, which need not have an identity of its own.
- **Kind**: thing
- **Related**: `world`
- **Matches**: relatedMatch `pictures:concept` (the kind it is one of)
- **Status**: candidate
- **Warrant**: "instance" 186 / 7, notes 0 / 0; "entity" 4 / 2, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "world instance" after the name test: both readers took "world instance" for a running copy of a whole world.

### world revision (`world-revision`)

- **Definition**: A world revision is a fixed, numbered copy of everything a game world says.
- **Scope**: Games read one revision and never change it. Excludes a player's changes (`play-state`).
- **Aliases**: release, snapshot, master world
- **Example**: world_revision v1, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A new version of one model, an asset revision.
- **Kind**: thing
- **Related**: `play-state`
- **Status**: candidate
- **Warrant**: "revision" 46 / 4, notes 1 / 1; "snapshot" 12 / 2, notes 0 / 0; "master" 20 / 6, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### play state (`play-state`)

- **Definition**: A play state is a record of what has changed from a world revision in one playthrough.
- **Scope**: Includes moved items, opened doors and where vehicles have got to. Excludes the revision it starts from.
- **Aliases**: save, game state, session state
- **Example**: The fork's new container recorded in the save ([strataville.md](../../design/strataville.md)).
- **Near miss**: A learner's progress through levels, which is about the player and not the world.
- **Kind**: thing
- **Related**: `world-revision`
- **Status**: candidate
- **Warrant**: "save" 4 / 1, notes 7 / 6; "session" 19 / 1, notes 3 / 2; "game state" 1 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### world graph (`world-graph`)

- **Definition**: A world graph is a set of individual things and the named links between them.
- **Scope**: Answers questions without anything drawn: what is in the drawer, how to drive to the bakery. Excludes measurements (`layout`).
- **Aliases**: logical layout, logical representation
- **Example**: The world graph of Westhaven ([strataville.md](../../design/strataville.md)).
- **Near miss**: The travel network, which is one part of it (`network`).
- **Kind**: thing
- **Related**: `layout`, `network`
- **Status**: candidate
- **Warrant**: "graph" 14 / 4, notes 3 / 3
- **History**: 2026-12-29 added (first draft). 2026-12-29 kept after the name test: OpenAI read places and routes only; the clearer names tried were clumsy.

### physical layout (`layout`)

- **Definition**: A physical layout is a set of measured positions, sizes and directions for the individual things in a game world.
- **Scope**: Includes plot sizes and where a mug stands on a table. Excludes what joins to what (`world-graph`) and the meshes that draw it.
- **Aliases**: layout, floor plan, town plan
- **Example**: TownDocument positions, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: The layout of a screen (`ux:layout`).
- **Kind**: thing
- **Related**: `world-graph`
- **Matches**: only the word is shared with `ux:layout`
- **Status**: candidate
- **Warrant**: "layout" 7 / 3, notes 7 / 3; "position" 10 / 4, notes 20 / 6
- **History**: 2026-12-29 added (first draft).

### named place (`named-place`)

- **Definition**: A named place is a role that a building, room or patch of land plays when people or games refer to it by name.
- **Scope**: Includes the bakery as a destination and Clock Tower Square. Excludes a position with no name.
- **Aliases**: place, destination
- **Example**: `TownPlace`, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: The premises a business occupies: the name can move with the business.
- **Kind**: role
- **Matches**: only the word is shared with `pictures:place` (a group of pictures)
- **Status**: candidate
- **Warrant**: "place" 69 / 8, notes 40 / 12; "location" 4 / 2, notes 11 / 4
- **History**: 2026-12-29 added (first draft).

### address (`address`)

- **Definition**: An address is a name that says how to find one building or premises along a street.
- **Scope**: Includes 42 Market Row. Excludes an instance ID, which people never read.
- **Aliases**: street address
- **Example**: 42 Market Row, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A web address.
- **Kind**: property
- **Related**: `named-place`
- **Status**: candidate
- **Warrant**: "address" 1 / 1, notes 6 / 4
- **History**: 2026-12-29 added (first draft).

### landmark (`landmark`)

- **Definition**: A landmark is a role that something plays when people find their way by seeing it.
- **Scope**: Includes a clock tower or a red crane. Excludes a building nobody can see from the route.
- **Example**: None yet: the public docs name no landmark; the clock tower in Market Town will be one.
- **Near miss**: A famous building that is out of sight.
- **Kind**: role
- **Related**: `route`
- **Status**: candidate
- **Warrant**: "landmark" 3 / 1, notes 11 / 7
- **History**: 2026-12-29 added (first draft).

## Land

### town (`town`)

- **Definition**: A town is a settlement of streets and buildings that people treat as one place.
- **Scope**: Includes Market Town and StrataVille. Excludes the countryside and roads beyond it, which are still in the `world`.
- **Aliases**: city, village, settlement
- **Example**: Market Town, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A district, one part of a town.
- **Kind**: thing
- **Related**: `district`
- **Status**: candidate
- **Warrant**: "town" 65 / 6, notes 51 / 12; "city" 5 / 2, notes 1 / 1
- **History**: 2026-12-29 added (first draft).

### district (`district`)

- **Definition**: A district is a named part of a town that people see as having its own character.
- **Scope**: Includes Market Square and Riverside Park. Excludes a streaming chunk, a square cut for loading.
- **Aliases**: neighbourhood, quarter
- **Example**: `market_square`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A chunk: it has an edge every 32 m whatever stands there.
- **Kind**: thing
- **Related**: `town`
- **Status**: candidate
- **Warrant**: "district" 41 / 4, notes 12 / 6; "neighbourhood" 2 / 2, notes 3 / 2
- **History**: 2026-12-29 added (first draft).

### plot (`plot`)

- **Definition**: A plot is an area of land that is set aside for one building or use.
- **Scope**: Includes its boundary and what it may be used for. Excludes the building that stands on it.
- **Aliases**: lot, land parcel
- **Example**: `lot_house_42`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A parcel, which here means something posted.
- **Kind**: thing
- **Related**: `footprint`
- **Status**: candidate
- **Warrant**: "plot" 3 / 1, notes 0 / 0; "lot" 76 / 2, notes 2 / 2
- **History**: 2026-12-29 added (first draft).

### ground patch (`ground-patch`)

- **Definition**: A ground patch is an area of land with one kind of surface.
- **Scope**: Includes grass, cobbles and river water. Excludes a plot, which is set by use and not by surface.
- **Aliases**: terrain patch, surface patch
- **Example**: `ground_north`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: The travel network that runs over it.
- **Kind**: thing
- **Related**: `plot`
- **Status**: candidate
- **Warrant**: "patch" 37 / 2, notes 6 / 5; "surface" 37 / 7, notes 10 / 4
- **History**: 2026-12-29 added (first draft).

## Travel network

### network link (`network-link`)

- **Definition**: A network link is a stretch of way that joins two points of a travel network.
- **Scope**: Includes a road segment, a stretch of footpath and a ferry crossing. Excludes a line that crosses another with no join.
- **Aliases**: edge, network edge
- **Example**: `NetworkEdge`, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: A link in a world graph that is not a way to travel, such as ownership.
- **Kind**: thing
- **Related**: `network`
- **Status**: candidate
- **Warrant**: "edge" 58 / 4, notes 8 / 5; "link" 15 / 4, notes 3 / 3
- **History**: 2026-12-29 added (first draft).

### network node (`network-node`)

- **Definition**: A network node is a point of a travel network where links meet or a trip can start or stop.
- **Scope**: Includes junctions, stopping places and the spot outside a door. Excludes a bend in the middle of a link.
- **Aliases**: waypoint, node
- **Example**: `NetworkNode`, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: A node in a scene file, which only groups what is drawn.
- **Kind**: thing
- **Related**: `network`
- **Status**: candidate
- **Warrant**: "node" 131 / 4, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### road (`road`)

- **Definition**: A road is a way made for vehicles that keeps one name or number along its length.
- **Scope**: Includes motorways, streets and service roads. A road is made of segments. Excludes footpaths.
- **Aliases**: highway
- **Example**: High_st in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A road segment, one stretch of it between junctions.
- **Kind**: thing
- **Related**: `road-segment`
- **Status**: candidate
- **Warrant**: "road" 33 / 4, notes 67 / 13
- **History**: 2026-12-29 added (first draft).

### motorway (`motorway`)

- **Definition**: A motorway is a road that only motor vehicles may use, joined and left by slip roads.
- **Scope**: Its two directions are divided, and nobody walks, cycles or stops on it. Excludes a wide town road with crossings.
- **Aliases**: freeway
- **Example**: Exit 4 in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A dual carriageway with side turnings.
- **Kind**: thing
- **Broader**: `road`
- **Related**: `slip-road`
- **Status**: candidate
- **Warrant**: "motorway" 3 / 1, notes 0 / 0; "highway" 0 / 0, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### slip road (`slip-road`)

- **Definition**: A slip road is a road that takes vehicles on or off a motorway in one direction.
- **Scope**: Includes an exit and an entry. Excludes a side street.
- **Aliases**: ramp, motorway link
- **Example**: Ramp in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A loading ramp or a ferry ramp, which is a sloping surface.
- **Kind**: thing
- **Broader**: `road`
- **Related**: `motorway`
- **Status**: candidate
- **Warrant**: "slip road" 0 / 0, notes 0 / 0; "ramp" 4 / 1, notes 4 / 3
- **History**: 2026-12-29 added (first draft).

### street (`street`)

- **Definition**: A street is a road that has buildings along it.
- **Scope**: Includes one closed to vehicles for shopping. Excludes a country road.
- **Aliases**: pedestrian street
- **Example**: High Street in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A footpath between buildings with no road.
- **Kind**: thing
- **Broader**: `road`
- **Related**: `frontage`
- **Status**: candidate
- **Warrant**: "street" 29 / 6, notes 39 / 9
- **History**: 2026-12-29 added (first draft).

### road segment (`road-segment`)

- **Definition**: A road segment is a network link that is one stretch of road between neighbouring junctions.
- **Scope**: A named street keeps its identity while its segments are what routes use. Excludes a whole street.
- **Aliases**: segment, road section
- **Example**: Splitting a long named street at junctions ([strataville.md](../../design/strataville.md)).
- **Near miss**: A lane, a strip along the road and not a stretch of it.
- **Kind**: thing
- **Broader**: `network-link`
- **Related**: `road`
- **Status**: candidate
- **Warrant**: "segment" 8 / 2, notes 0 / 0; "edge" 58 / 4, notes 8 / 5
- **History**: 2026-12-29 added (first draft).

### carriageway (`carriageway`)

- **Definition**: A carriageway is a strip of road that vehicles drive on, made of one or more lanes.
- **Scope**: Excludes pavements and verges.
- **Aliases**: roadway
- **Example**: The correct carriageway for a delivery stop ([strataville.md](../../design/strataville.md)).
- **Near miss**: A lane, one strip of it.
- **Kind**: thing
- **Related**: `lane`
- **Status**: candidate
- **Warrant**: "carriageway" 2 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### lane (`lane`)

- **Definition**: A lane is a strip of carriageway that one line of vehicles follows.
- **Scope**: Includes bus and cycle lanes. Excludes a narrow country road called a lane.
- **Aliases**: traffic lane
- **Example**: Lane marking and permitted movements ([strataville.md](../../design/strataville.md)).
- **Near miss**: A road named Mill Lane.
- **Kind**: thing
- **Related**: `carriageway`
- **Status**: candidate
- **Warrant**: "lane" 4 / 1, notes 4 / 4
- **History**: 2026-12-29 added (first draft).

### junction (`junction`)

- **Definition**: A junction is a network node where ways join, so a traveller can change from one to another.
- **Scope**: Includes a crossroads, a roundabout and a motorway exit. Excludes a bridge passing over a road.
- **Aliases**: intersection, crossroads
- **Example**: Exit_4, market and station ([strataville.md](../../design/strataville.md)).
- **Near miss**: A crossing, where people go over a road and do not join it.
- **Kind**: thing
- **Broader**: `network-node`
- **Status**: candidate
- **Warrant**: "junction" 19 / 3, notes 17 / 7; "intersection" 1 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### stopping place (`stopping-place`)

- **Definition**: A stopping place is a network node where a vehicle may wait, load or let people on and off.
- **Scope**: Includes a lay-by, a loading bay and a bus stop. Excludes a pause in traffic.
- **Aliases**: delivery stop, lay-by, loading bay, stop
- **Example**: A legal delivery stop for the bakery ([strataville.md](../../design/strataville.md)).
- **Near miss**: A stop sign or a stop line.
- **Kind**: thing
- **Broader**: `network-node`
- **Status**: candidate
- **Warrant**: "stop" 5 / 3, notes 52 / 12; "delivery stop" 2 / 1, notes 1 / 1; "loading bay" 1 / 1, notes 4 / 3
- **History**: 2026-12-29 added (first draft).

### footpath (`footpath`)

- **Definition**: A footpath is a way for people on foot with no road beside it.
- **Scope**: Includes a path through a park and steps. Excludes the raised strip beside a road (`pavement`).
- **Aliases**: footway, path
- **Example**: footpath edges, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A pedestrian street, a road closed to vehicles.
- **Kind**: thing
- **Related**: `pavement`
- **Status**: candidate
- **Warrant**: "footpath" 30 / 2, notes 3 / 3; "path" 142 / 6, notes 20 / 8
- **History**: 2026-12-29 added (first draft). 2026-12-29 kept after the name test: Claude also counted a pavement, which has its own entry.

### pavement (`pavement`)

- **Definition**: A pavement is a raised strip beside a road for people on foot.
- **Scope**: The British sense. Excludes the road surface, which Americans call pavement.
- **Aliases**: sidewalk
- **Example**: Pavements generated in a historic centre ([strataville.md](../../design/strataville.md)).
- **Near miss**: A footpath away from any road.
- **Kind**: thing
- **Related**: `footpath`
- **Status**: candidate
- **Warrant**: "pavement" 2 / 2, notes 4 / 4
- **History**: 2026-12-29 added (first draft).

### pedestrian crossing (`crossing`)

- **Definition**: A pedestrian crossing is a marked place where people on foot go over a road.
- **Scope**: Includes a zebra crossing. Excludes a junction and a boat trip over a river.
- **Aliases**: crossing, zebra crossing
- **Example**: crossing nodes, in strata-python [town.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/town.py).
- **Near miss**: A footbridge, which passes over with no meeting.
- **Kind**: thing
- **Related**: `footpath`
- **Status**: candidate
- **Warrant**: "crossing" 7 / 6, notes 15 / 8
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "crossing" after the name test: both readers also counted railways and rivers under "crossing".

### bridge (`bridge`)

- **Definition**: A bridge is a structure that carries a way over water, a road or a drop.
- **Scope**: What it carries has no join with what it passes over. Excludes a crossing at road level.
- **Example**: bridge edge, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A junction: two lines cross on the map in both, and only a junction lets you turn.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: "bridge" 30 / 6, notes 16 / 4
- **History**: 2026-12-29 added (first draft).

### travel mode (`travel-mode`)

- **Definition**: A travel mode is a way of moving that decides which links someone may use.
- **Scope**: Includes walking, driving a van and taking a ferry. Excludes speed.
- **Aliases**: mode of transport
- **Example**: Access [walk, van] in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A vehicle, the thing used.
- **Kind**: property
- **Related**: `permitted-movement`
- **Status**: candidate
- **Warrant**: "travel mode" 1 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### permitted movement (`permitted-movement`)

- **Definition**: A permitted movement is a step from one network link to the next that a traveller may legally make.
- **Scope**: Holds for a direction, a travel mode and sometimes a time. Excludes a step that is legal but blocked by a parked van (`condition`).
- **Aliases**: allowed movement, legal turn
- **Example**: Compatible movements at shared endpoints ([strataville.md](../../design/strataville.md)).
- **Near miss**: An animation of someone moving.
- **Kind**: property
- **Related**: `turn-restriction`, `travel-mode`
- **Status**: candidate
- **Warrant**: "movement" 5 / 1, notes 6 / 5
- **History**: 2026-12-29 added (first draft).

### turn restriction (`turn-restriction`)

- **Definition**: A turn restriction is a rule that bans or requires one sequence of network links at a junction.
- **Scope**: Can span several links and hold only for some modes or times. Excludes a one-way road, a rule about one link.
- **Aliases**: banned turn
- **Example**: The ban on A to B to C ([strataville.md](../../design/strataville.md)).
- **Near miss**: A road closed for the day, a `play-fact`.
- **Kind**: property
- **Related**: `permitted-movement`
- **Status**: candidate
- **Warrant**: "turn restriction" 1 / 1, notes 0 / 0; "restriction" 5 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### route (`route`)

- **Definition**: A route is a sequence of permitted movements that takes a traveller from one place to another.
- **Scope**: Worked out for a travel mode and a time. Excludes a road's number and the path a player has already taken.
- **Aliases**: directions, journey plan
- **Example**: Exit 4 to Station ([strataville.md](../../design/strataville.md)).
- **Near miss**: A trail of where somebody went.
- **Kind**: thing
- **Related**: `permitted-movement`
- **Status**: candidate
- **Warrant**: "route" 7 / 2, notes 33 / 8; "path" 142 / 6, notes 20 / 8
- **History**: 2026-12-29 added (first draft).

## Buildings and rooms

### premises (`premises`)

- **Definition**: Premises is a portion of a building that one household or business has for itself.
- **Scope**: Includes a flat, a shop unit or a whole house. Excludes the household or business (`occupant`).
- **Aliases**: unit, building unit, shop unit, flat
- **Example**: Westhaven Bakery occupies unit 7 ([strataville.md](../../design/strataville.md)).
- **Near miss**: The business in it, which can move.
- **Kind**: thing
- **Related**: `occupant`, `building`
- **Status**: candidate
- **Warrant**: "premises" 4 / 1, notes 0 / 0; "unit" 35 / 7, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### storey (`storey`)

- **Definition**: A storey is a level of a building that holds rooms at about the same height.
- **Scope**: Includes the ground floor and a cellar. Excludes the surface people walk on.
- **Aliases**: floor, floor level
- **Example**: None yet: our floor plans have one storey each.
- **Near miss**: A floor covering such as tiles.
- **Kind**: thing
- **Related**: `room`, `building`
- **Status**: candidate
- **Warrant**: "storey" 0 / 0, notes 0 / 0; "floor" 45 / 6, notes 12 / 3
- **History**: 2026-12-29 added (first draft).

### wall (`wall`)

- **Definition**: A wall is an upright structure that closes off a room or the outside.
- **Scope**: Includes the pieces above and below an opening. Excludes a garden wall, which is a `fixture`.
- **Example**: `WallSpec`, in strata-python [floorplan.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/floorplan.py).
- **Near miss**: A room's boundary with nothing built on it.
- **Kind**: thing
- **Related**: `opening`
- **Status**: candidate
- **Warrant**: "wall" 237 / 6, notes 7 / 4
- **History**: 2026-12-29 added (first draft).

### opening (`opening`)

- **Definition**: An opening is a gap in a wall for a door, a window or an arch.
- **Scope**: Has a size and a place in its wall. Excludes the door that fills it.
- **Aliases**: wall opening
- **Example**: `OpeningSpec`, in strata-python [floorplan.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/floorplan.py).
- **Near miss**: The time a shop opens.
- **Kind**: thing
- **Related**: `wall`
- **Status**: candidate
- **Warrant**: "opening" 81 / 7, notes 14 / 7; "window" 66 / 5, notes 23 / 11; "archway" 6 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### doorway (`doorway`)

- **Definition**: A doorway is an opening that people can walk through.
- **Scope**: Includes one with no door in it. Joins two rooms, or a room and the outside. Excludes a window.
- **Aliases**: portal, archway
- **Example**: `PortalSpec`, in strata-python [floorplan.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/floorplan.py).
- **Near miss**: The door leaf, a `part` that can be shut.
- **Kind**: thing
- **Broader**: `opening`
- **Related**: `entrance`
- **Status**: candidate
- **Warrant**: "portal" 30 / 5, notes 0 / 0; "doorway" 6 / 3, notes 3 / 2; "door" 117 / 7, notes 36 / 13
- **History**: 2026-12-29 added (first draft).

### entrance (`entrance`)

- **Definition**: An entrance is a role that a doorway plays when it leads into a building or premises from outside.
- **Scope**: Includes a front door and a delivery door. Says which street or path it opens onto. Excludes a kitchen door off a hallway.
- **Aliases**: way in, front door
- **Example**: A customer entrance for the bakery ([strataville.md](../../design/strataville.md)).
- **Near miss**: An exit from a motorway.
- **Kind**: role
- **Related**: `doorway`, `network-node`
- **Status**: candidate
- **Warrant**: "entrance" 16 / 2, notes 6 / 3; "door" 117 / 7, notes 36 / 13
- **History**: 2026-12-29 added (first draft).

### frontage (`frontage`)

- **Definition**: A frontage is a side of a building or plot that faces a street.
- **Scope**: Excludes any promise that the door is there: frontage alone does not prove access.
- **Aliases**: street front
- **Example**: Frontage high_st in the Westhaven example ([strataville.md](../../design/strataville.md)).
- **Near miss**: A façade, how that side looks.
- **Kind**: thing
- **Related**: `street`, `entrance`
- **Status**: candidate
- **Warrant**: "frontage" 3 / 1, notes 1 / 1
- **History**: 2026-12-29 added (first draft).

### stairway (`stairway`)

- **Definition**: A stairway is a set of steps that joins two storeys or two levels of land.
- **Scope**: Bars a wheelchair or a van unless there is another way. Excludes a ladder.
- **Aliases**: stairs, flight of steps
- **Example**: None yet: no floor plan of ours has stairs.
- **Near miss**: A stage, or one step.
- **Kind**: thing
- **Related**: `storey`, `travel-mode`
- **Status**: candidate
- **Warrant**: "steps" 15 / 3, notes 11 / 6
- **History**: 2026-12-29 added (first draft).

## Fixtures and items

### street furniture (`street-furniture`)

- **Definition**: Street furniture is a fixture that stands in a public outdoor place.
- **Scope**: Includes lamp posts, benches, postboxes and bollards. Excludes a sofa left outside.
- **Aliases**: city furniture, street prop
- **Example**: `lamp_sq_w`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: Garden furniture.
- **Kind**: thing
- **Broader**: `fixture`
- **Status**: candidate
- **Warrant**: "street furniture" 5 / 3, notes 4 / 1; "prop" 175 / 5, notes 15 / 8
- **History**: 2026-12-29 added (first draft).

### part (`part`)

- **Definition**: A part is a piece of an object that belongs to it wherever the object goes.
- **Scope**: Includes a drawer in a cabinet and a wheel on a van. Excludes what is put inside (`contents`).
- **Aliases**: component
- **Example**: A wheel is a component and a fork is movable contents ([strataville.md](../../design/strataville.md)).
- **Near miss**: A fork in a drawer: take it out and the drawer is still whole.
- **Kind**: thing
- **Related**: `joint`
- **Status**: candidate
- **Warrant**: "part" 247 / 7, notes 19 / 7
- **History**: 2026-12-29 added (first draft).

### joint (`joint`)

- **Definition**: A joint is a join between two parts that lets one slide or turn within limits.
- **Scope**: Includes a drawer slide and a door hinge. Excludes glue or a weld.
- **Aliases**: hinge, slide
- **Example**: `drawer_4201_slide`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A road junction.
- **Kind**: property
- **Related**: `part`, `openness`
- **Status**: candidate
- **Warrant**: "joint" 81 / 7, notes 5 / 3
- **History**: 2026-12-29 added (first draft).

### container (`container`)

- **Definition**: A container is an object that has space inside for other things.
- **Scope**: Includes a cabinet, a van and a box. Excludes a table (`support-surface`) and a room, which people go into.
- **Aliases**: receptacle
- **Example**: `cabinet_4201`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A shipping container, one example of it.
- **Kind**: thing
- **Related**: `compartment`, `contents`
- **Status**: candidate
- **Warrant**: "container" 120 / 5, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### compartment (`compartment`)

- **Definition**: A compartment is a space in a container that holds things apart from the rest.
- **Scope**: Includes a drawer's inside and one shelf space of a cupboard. Excludes a room.
- **Example**: The drawer's containment records ([strataville.md](../../design/strataville.md)).
- **Near miss**: The drawer itself, a `part` that has a compartment.
- **Kind**: thing
- **Related**: `container`, `usable-volume`
- **Status**: candidate
- **Warrant**: "compartment" 0 / 0, notes 0 / 0; "drawer" 69 / 7, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### support surface (`support-surface`)

- **Definition**: A support surface is a flat top that things can stand on.
- **Scope**: Includes a table top, a counter and a shelf. Excludes the ground.
- **Aliases**: tabletop, shelf surface
- **Example**: `counter-bakery-1`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: The inside of a drawer, where things are contained.
- **Kind**: thing
- **Related**: `support`
- **Status**: candidate
- **Warrant**: "surface" 37 / 7, notes 10 / 4; "shelf" 3 / 2, notes 6 / 3; "counter" 12 / 2, notes 10 / 4
- **History**: 2026-12-29 added (first draft).

### contents (`contents`)

- **Definition**: Contents is a role that items play while they are inside a container or room.
- **Scope**: Can be known, known to be empty, or unknown: the three are different answers. Excludes the container's own parts.
- **Example**: `contents_known`, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A table of contents.
- **Kind**: role
- **Related**: `containment`, `container`
- **Status**: candidate
- **Warrant**: "contents" 33 / 4, notes 0 / 0; "container" 120 / 5, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### vehicle (`vehicle`)

- **Definition**: A vehicle is an item that carries people or goods along a travel network.
- **Scope**: Includes a van, a boat and a bicycle. Has parts and can be a container. Excludes a lift.
- **Example**: The delivery van ([strataville.md](../../design/strataville.md)).
- **Near miss**: A travel mode, which is driving and not the van.
- **Kind**: thing
- **Broader**: `item`
- **Related**: `travel-mode`
- **Status**: candidate
- **Warrant**: "vehicle" 1 / 1, notes 16 / 8; "van" 9 / 1, notes 71 / 8
- **History**: 2026-12-29 added (first draft).

## Beings and businesses

### resident (`resident`)

- **Definition**: A resident is a role that a being has when a world gives them a home or a regular place.
- **Scope**: Includes a baker with a shop and a duck on the river. Excludes a crowd member made up for one scene.
- **Aliases**: inhabitant, townsperson
- **Example**: None yet: residents are named only in learning-research's private notes.
- **Near miss**: A player, who visits.
- **Kind**: role
- **Related**: `being`
- **Status**: candidate
- **Warrant**: "resident" 0 / 0, notes 8 / 5; "character" 9 / 1, notes 2 / 2
- **History**: 2026-12-29 added (first draft).

### business (`business`)

- **Definition**: A business is an organisation that sells goods or services from premises.
- **Scope**: Keeps its identity when it moves, is renamed or closes. Excludes the building.
- **Aliases**: shop, company
- **Example**: Westhaven Bakery ([strataville.md](../../design/strataville.md)).
- **Near miss**: A shop as a building.
- **Kind**: thing
- **Related**: `premises`, `occupant`
- **Status**: candidate
- **Warrant**: "business" 7 / 1, notes 2 / 2; "shop" 86 / 5, notes 28 / 10
- **History**: 2026-12-29 added (first draft).

### occupant (`occupant`)

- **Definition**: An occupant is a role that a household or business has while it uses premises.
- **Scope**: Has a start and can have an end. Excludes an owner who does not use them.
- **Aliases**: tenant, occupier
- **Example**: Unit and current occupant ([strataville.md](../../design/strataville.md)).
- **Near miss**: A person who is in the room at the moment.
- **Kind**: role
- **Related**: `premises`
- **Status**: candidate
- **Warrant**: "occupant" 2 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

## Where things are

### containment (`containment`)

- **Definition**: Containment is a link that says one thing is inside another.
- **Scope**: Goes up in steps: fork, drawer, cabinet, kitchen, house. Excludes being on top of something (`support`).
- **Aliases**: inside, contained in
- **Example**: relation inside on fork-7841, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A cabinet and its handle: the handle is a `part` and nothing is inside anything. A drawer has both links: it is a part of its cabinet and is inside it.
- **Kind**: property
- **Related**: `contents`
- **Status**: candidate
- **Warrant**: "containment" 4 / 2, notes 0 / 0; "inside" 35 / 7, notes 8 / 6
- **History**: 2026-12-29 added (first draft).

### support link (`support`)

- **Definition**: A support link is a link that says one thing stands on another.
- **Scope**: Includes a mug on a table and a building on a plot. Excludes being held inside.
- **Aliases**: support, on top of, ontop
- **Example**: relation ontop on mug-7850, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: Customer help.
- **Kind**: property
- **Related**: `support-surface`
- **Status**: candidate
- **Warrant**: "on top" 14 / 4, notes 1 / 1; "ontop" 12 / 2, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "support" after the name test: OpenAI took "support" for a bracket or pillar.

### adjacency (`adjacency`)

- **Definition**: Adjacency is a link that says two places share a boundary.
- **Scope**: Says nothing about getting from one to the other. Excludes two places joined only by a road.
- **Aliases**: next to, neighbouring
- **Example**: room_ids on a portal, in strata-python [floorplan.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/floorplan.py).
- **Near miss**: Two rooms joined by a doorway: that is `passage` as well.
- **Kind**: property
- **Related**: `passage`
- **Status**: candidate
- **Warrant**: "adjacent" 0 / 0, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### attachment link (`attachment`)

- **Definition**: An attachment link is a link that says one object is fixed to another and moves with it.
- **Scope**: Includes a sign on a wall. Excludes a part, which the object is not whole without.
- **Aliases**: attachment, fixed to, mounted on
- **Example**: None yet: nothing in our code is fixed to another object yet.
- **Near miss**: A file sent with a message.
- **Kind**: property
- **Related**: `part`, `anchor`
- **Status**: candidate
- **Warrant**: "anchor" 2 / 2, notes 1 / 1
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "attachment" after the name test: OpenAI took "attachment" for an accessory.

### pose (`pose`)

- **Definition**: A pose is a position and the direction something faces, measured in one coordinate frame.
- **Scope**: Includes a yaw in degrees. Excludes the way a character stands or gestures.
- **Aliases**: transform, position and heading
- **Example**: local_pos and yaw_deg, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A character's stance in an animation.
- **Kind**: property
- **Related**: `coordinate-frame`
- **Status**: candidate
- **Warrant**: "pose" 3 / 3, notes 7 / 3; "position" 10 / 4, notes 20 / 6; "facing" 9 / 1, notes 9 / 7
- **History**: 2026-12-29 added (first draft).

### coordinate frame (`coordinate-frame`)

- **Definition**: A coordinate frame is a choice of origin, axes and unit that positions are measured in.
- **Scope**: Ours is right-handed, Y up, +Z to the front, in metres. A room or drawer has a frame of its own. Excludes a picture frame.
- **Aliases**: frame of reference, coordinate system
- **Example**: `CoordinateFrame`, in strata-python [usd.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/usd.py).
- **Near miss**: A frame of an animation.
- **Kind**: property
- **Related**: `pose`
- **Status**: candidate
- **Warrant**: "frame" 67 / 8, notes 10 / 7; "coordinate" 22 / 7, notes 3 / 2
- **History**: 2026-12-29 added (first draft).

### anchor (`anchor`)

- **Definition**: An anchor is a marked spot on a thing where another thing is meant to join or stand.
- **Scope**: Includes the end of a bridge where a road must meet it. Excludes the thing that joins there.
- **Aliases**: connection point, attachment point
- **Example**: Explicit connection points on fixed areas ([strataville.md](../../design/strataville.md)).
- **Near miss**: A boat's anchor, or a link target in a page.
- **Kind**: thing
- **Related**: `attachment`, `pose`
- **Status**: candidate
- **Warrant**: "anchor" 2 / 2, notes 1 / 1; "connection point" 2 / 1, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 kept after the name test: OpenAI read a reference point for positions, which is close.

### footprint (`footprint`)

- **Definition**: A footprint is an area of ground or floor that something covers.
- **Scope**: Includes the outline of a building or a piano. Excludes the plot around a building.
- **Aliases**: floor area, outline
- **Example**: `RoomSpec`, in strata-python [floorplan.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/floorplan.py).
- **Near miss**: A mark left by a foot.
- **Kind**: property
- **Related**: `plot`, `clearance`
- **Status**: candidate
- **Warrant**: "footprint" 2 / 2, notes 11 / 5
- **History**: 2026-12-29 added (first draft).

### clearance (`clearance`)

- **Definition**: A clearance is a space that must be left empty around something so that it can be used or passed.
- **Scope**: Includes room for a drawer to open and a van to turn. Excludes space that happens to be empty.
- **Aliases**: clear space
- **Example**: `min_clearance_m`, in strata-python [placement.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/placement.py).
- **Near miss**: A clearance sale.
- **Kind**: property
- **Related**: `footprint`
- **Status**: candidate
- **Warrant**: "clearance" 32 / 4, notes 1 / 1
- **History**: 2026-12-29 added (first draft).

### usable volume (`usable-volume`)

- **Definition**: A usable volume is a space inside a container that things can really fill.
- **Scope**: Smaller than the outside size. Excludes how much is in it now.
- **Aliases**: inner size, inside space
- **Example**: `UsableVolume`, in strata-python [placement.py](https://github.com/jburnhams/strata-python/blob/8cda177/src/strata_python/model3d/placement.py).
- **Near miss**: The capacity of a jug in litres.
- **Kind**: property
- **Related**: `compartment`
- **Status**: candidate
- **Warrant**: "usable volume" 32 / 4, notes 0 / 0
- **History**: 2026-12-29 added (first draft).

### degree of opening (`openness`)

- **Definition**: A degree of opening is a measure of how far a joint has moved between shut and fully open.
- **Scope**: From 0 to 1, whatever the joint's length. Excludes the limits in metres or degrees.
- **Aliases**: openness, open amount
- **Example**: default_openness on drawer_4201_slide, in strata-game [world.py](https://github.com/jburnhams/strata-game/blob/facaae0/src/strata_game/world.py).
- **Near miss**: A personality trait.
- **Kind**: property
- **Related**: `joint`
- **Status**: candidate
- **Warrant**: "openness" 20 / 3, notes 0 / 0
- **History**: 2026-12-29 added (first draft). 2026-12-29 renamed from "openness" after the name test: both readers took "openness" for how exposed a place is.
