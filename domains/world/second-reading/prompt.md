# Second reading: our words for a game world against outside standards

Below are 81 terms of a vocabulary for made-up game worlds, and 58 terms from outside standards, each with what it means. For each of our terms, find the outside terms that match it. Use only the texts below; do not look anything up and do not read any files.

Relations, always read from our term to theirs:

- `exact`: no example fits one definition and not the other.
- `close`: mostly the same things, but you can name an example that fits one and not the other.
- `broad`: theirs is wider: everything ours covers is also theirs, and more.
- `narrow`: theirs is narrower: everything theirs covers is also ours, and we have more.
- `none`: nothing here matches.

A shared word is not a match. A wider term counts only when our definition could be written as theirs plus what differs. Give at most two matches for one term, the best first, on separate rows. A term with no match gets one row with `none` and an empty `theirs`.

Answer as CSV only, in the order of our terms, quoting any field that contains a comma. In `differs`, name the example that fits one and not the other, in a few words.

```
id,relation,theirs,differs
```

## Our terms

- `land` (land): Land is a surface that everything else in a world stands on, water included. Includes ground, rivers, districts and plots. Excludes the roads and paths laid over it (`network`).
- `network` (travel network): A travel network is a set of ways and meeting points that people and vehicles move along. Includes roads, footpaths, junctions, crossings and stopping places. Excludes doorways between two rooms (`building`) and the ground beneath a road (`land`).
- `building` (building): A building is a structure with a roof and walls that people can go into or use from outside. As a level it takes in the building's own fabric: storeys, premises, walls, roof and openings. Excludes the space inside one room (`room`) and a lamp post or bench (`fixture`).
- `room` (room): A room is a space inside a building that walls or a change of use set apart. Includes a kitchen, a hallway and a stage area. Excludes a storey, which holds rooms, and a cupboard, which people do not go into (`container`).
- `fixture` (fixture): A fixture is an object that stays where the world puts it while people use it. Includes a kitchen cabinet, an oven, a shop counter, a lamp post and a bench. Excludes walls and doors (`building`) and anything a player can carry off (`item`).
- `item` (item): An item is an object that can be picked up, carried or driven to another place. Includes a fork, a loaf, a chair and a van. Excludes a drawer, which moves but stays part of its cabinet (`part`).
- `being` (being): A being is a person or animal that acts by itself in a world. Includes residents, shop customers and ducks. Excludes a statue or a toy bear (`fixture`, `item`).
- `any-level` (any level): Any level is a scope that covers statements true at more than one level. Includes coordinate frames, instance IDs and containment as an idea. Excludes a statement that merely mentions two levels: that takes the level of the thing it is about.
- `identity` (identity): Identity is an aspect that says what something is and what it is called. Includes its concept, its name, its address and the definition of a word. Excludes its shape (`form`).
- `form` (form): Form is an aspect that gives something's shape, size, parts, colour or material. Includes dimensions, joints, footprints and models. Excludes where it stands (`placement`).
- `placement` (placement): Placement is an aspect that gives where something is relative to something else. Includes positions, what is inside, on top of or beside what, and which plot a building stands on. Excludes how to travel there (`passage`).
- `passage` (passage): Passage is an aspect that says who or what can get through or along, and to where. Includes which ways join, directions, turn restrictions, doors and reach. Excludes what you do on arrival (`permitted-use`).
- `permitted-use` (permitted use): Permitted use is an aspect that says what can be done with something or at it. Includes opening, holding, sitting, shopping hours and which game starts there. Excludes travelling through (`passage`).
- `condition` (condition): Condition is an aspect that says what state something is in and what may change. Includes open or closed, locked, lit, empty, and whether its contents are known. Excludes the limits it opens between (`form`).
- `any-aspect` (any aspect): Any aspect is a scope that covers statements about the whole of a thing at once. Includes a slice, a release or a rule about every kind of record. Excludes a statement naming one aspect.
- `typical-fact` (typical fact): A typical fact is a statement that holds for all or most things of a kind. Includes definitions and typical sizes. Kept with concepts in strata-taxonomy. Excludes a fact about one named drawer (`world-fact`).
- `world-fact` (world fact): A world fact is a statement that holds for one named thing or place in one world as released. Includes the size of plot 42 and which drawer holds fork 7841 before play. Kept with the world in strata-taxonomy. Excludes what a player has since moved (`play-fact`).
- `play-fact` (play fact): A play fact is a statement that holds only in one playthrough or save. Includes a moved fork, an open door and a waiting van. Kept by strata-game. Excludes the state a thing starts in (`world-fact`).
- `build-rule` (build rule): A build rule is a statement that says how a world is described, checked, generated or stored. Includes coordinate conventions, record types in code and placement algorithms. Excludes what the world then contains (`world-fact`).
- `world` (game world): A game world is a made-up place that is described in enough detail to be built, visited and asked about. Includes Market World and StrataVille. Excludes the real world, and a map drawn only for one level of one game.
- `world-instance` (world instance): A world instance is a particular thing in a game world, with an identity that lasts when it moves, is renamed or is redrawn. Includes fork 7841, a junction and a shop. Excludes the kind it belongs to (a concept) and the model that draws it (an asset).
- `world-revision` (world revision): A world revision is a fixed, numbered copy of everything a game world says. Games read one revision and never change it. Excludes a player's changes (`play-state`).
- `play-state` (play state): A play state is a record of what has changed from a world revision in one playthrough. Includes moved items, opened doors and where vehicles have got to. Excludes the revision it starts from.
- `world-graph` (world graph): A world graph is a set of world instances and the named links between them. Answers questions without anything drawn: what is in the drawer, how to drive to the bakery. Excludes measurements (`layout`).
- `layout` (physical layout): A physical layout is a set of measured positions, sizes and directions for the instances in a game world. Includes lot sizes and where a mug stands on a table. Excludes what joins to what (`world-graph`) and the meshes that draw it.
- `named-place` (named place): A named place is a role that a building, room or patch of land plays when people or games refer to it by name. Includes the bakery as a destination and Clock Tower Square. Excludes a position with no name.
- `address` (address): An address is a name that says how to find one building or premises along a street. Includes 42 Market Row. Excludes an instance ID, which people never read.
- `landmark` (landmark): A landmark is a role that something plays when people find their way by seeing it. Includes a clock tower or a red crane. Excludes a building nobody can see from the route.
- `town` (town): A town is a settlement of streets and buildings that people treat as one place. Includes Market Town and StrataVille. Excludes the countryside and roads beyond it, which are still in the `world`.
- `district` (district): A district is a named part of a town that people see as having its own character. Includes Market Square and Riverside Park. Excludes a streaming chunk, a square cut for loading.
- `plot` (plot): A plot is an area of land that is set aside for one building or use. Includes its boundary and what it may be used for. Excludes the building that stands on it.
- `ground-patch` (ground patch): A ground patch is an area of land with one kind of surface. Includes grass, cobbles and river water. Excludes a plot, which is set by use and not by surface.
- `network-link` (network link): A network link is a stretch of way that joins two points of a travel network. Includes a road segment, a stretch of footpath and a ferry crossing. Excludes a line that crosses another with no join.
- `network-node` (network node): A network node is a point of a travel network where links meet or a trip can start or stop. Includes junctions, stopping places and the spot outside a door. Excludes a bend in the middle of a link.
- `road` (road): A road is a way made for vehicles that keeps one name or number along its length. Includes motorways, streets and service roads. A road is made of segments. Excludes footpaths.
- `motorway` (motorway): A motorway is a road that only motor vehicles may use, joined and left by slip roads. Its two directions are divided, and nobody walks, cycles or stops on it. Excludes a wide town road with crossings.
- `slip-road` (slip road): A slip road is a road that takes vehicles on or off a motorway in one direction. Includes an exit and an entry. Excludes a side street.
- `street` (street): A street is a road that has buildings along it. Includes one closed to vehicles for shopping. Excludes a country road.
- `road-segment` (road segment): A road segment is a network link that is one stretch of road between neighbouring junctions. A named street keeps its identity while its segments are what routes use. Excludes a whole street.
- `carriageway` (carriageway): A carriageway is a strip of road that vehicles drive on, made of one or more lanes. Excludes pavements and verges.
- `lane` (lane): A lane is a strip of carriageway that one line of vehicles follows. Includes bus and cycle lanes. Excludes a narrow country road called a lane.
- `junction` (junction): A junction is a network node where ways join, so a traveller can change from one to another. Includes a crossroads, a roundabout and a motorway exit. Excludes a bridge passing over a road.
- `stopping-place` (stopping place): A stopping place is a network node where a vehicle may wait, load or let people on and off. Includes a lay-by, a loading bay and a bus stop. Excludes a pause in traffic.
- `footpath` (footpath): A footpath is a way for people on foot with no road beside it. Includes a path through a park and steps. Excludes the raised strip beside a road (`pavement`).
- `pavement` (pavement): A pavement is a raised strip beside a road for people on foot. The British sense. Excludes the road surface, which Americans call pavement.
- `crossing` (crossing): A crossing is a marked place where people on foot go over a road. Includes a zebra crossing. Excludes a junction and a boat trip over a river.
- `bridge` (bridge): A bridge is a structure that carries a way over water, a road or a drop. What it carries has no join with what it passes over. Excludes a crossing at road level.
- `travel-mode` (travel mode): A travel mode is a way of moving that decides which links someone may use. Includes walking, driving a van and taking a ferry. Excludes speed.
- `permitted-movement` (permitted movement): A permitted movement is a step from one network link to the next that a traveller may legally make. Holds for a direction, a travel mode and sometimes a time. Excludes a step that is legal but blocked by a parked van (`condition`).
- `turn-restriction` (turn restriction): A turn restriction is a rule that bans or requires one sequence of network links at a junction. Can span several links and hold only for some modes or times. Excludes a one-way road, a rule about one link.
- `route` (route): A route is a sequence of permitted movements that takes a traveller from one place to another. Worked out for a travel mode and a time. Excludes a road's number and the path a player has already taken.
- `premises` (premises): Premises is a portion of a building that one household or business has for itself. Includes a flat, a shop unit or a whole house. Excludes the household or business (`occupant`).
- `storey` (storey): A storey is a level of a building that holds rooms at about the same height. Includes the ground floor and a cellar. Excludes the surface people walk on.
- `wall` (wall): A wall is an upright structure that closes off a room or the outside. Includes the pieces above and below an opening. Excludes a garden wall, which is a `fixture`.
- `opening` (opening): An opening is a gap in a wall for a door, a window or an arch. Has a size and a place in its wall. Excludes the door that fills it.
- `doorway` (doorway): A doorway is an opening that people can walk through. Includes one with no door in it. Joins two rooms, or a room and the outside. Excludes a window.
- `entrance` (entrance): An entrance is a role that a doorway plays when it leads into a building or premises from outside. Includes a front door and a delivery door. Says which street or path it opens onto. Excludes a kitchen door off a hallway.
- `frontage` (frontage): A frontage is a side of a building or plot that faces a street. Excludes any promise that the door is there: frontage alone does not prove access.
- `stairway` (stairway): A stairway is a set of steps that joins two storeys or two levels of land. Bars a wheelchair or a van unless there is another way. Excludes a ladder.
- `street-furniture` (street furniture): Street furniture is a fixture that stands in a public outdoor place. Includes lamp posts, benches, postboxes and bollards. Excludes a sofa left outside.
- `part` (part): A part is a piece of an object that belongs to it wherever the object goes. Includes a drawer in a cabinet and a wheel on a van. Excludes what is put inside (`contents`).
- `joint` (joint): A joint is a join between two parts that lets one slide or turn within limits. Includes a drawer slide and a door hinge. Excludes glue or a weld.
- `container` (container): A container is an object that has space inside for other things. Includes a cabinet, a van and a box. Excludes a table (`support-surface`) and a room, which people go into.
- `compartment` (compartment): A compartment is a space in a container that holds things apart from the rest. Includes a drawer's inside and one shelf space of a cupboard. Excludes a room.
- `support-surface` (support surface): A support surface is a flat top that things can stand on. Includes a table top, a counter and a shelf. Excludes the ground.
- `contents` (contents): Contents is a role that items play while they are inside a container or room. Can be known, known to be empty, or unknown: the three are different answers. Excludes the container's own parts.
- `vehicle` (vehicle): A vehicle is an item that carries people or goods along a travel network. Includes a van, a boat and a bicycle. Has parts and can be a container. Excludes a lift.
- `resident` (resident): A resident is a role that a being has when a world gives them a home or a regular place. Includes a baker with a shop and a duck on the river. Excludes a crowd member made up for one scene.
- `business` (business): A business is an organisation that sells goods or services from premises. Keeps its identity when it moves, is renamed or closes. Excludes the building.
- `occupant` (occupant): An occupant is a role that a household or business has while it uses premises. Has a start and can have an end. Excludes an owner who does not use them.
- `containment` (containment): Containment is a link that says one thing is inside another. Goes up in steps: fork, drawer, cabinet, kitchen, house. Excludes being on top of something (`support`).
- `support` (support): Support is a link that says one thing stands on another. Includes a mug on a table and a building on a plot. Excludes being held inside.
- `adjacency` (adjacency): Adjacency is a link that says two places share a boundary. Says nothing about getting from one to the other. Excludes two places joined only by a road.
- `attachment` (attachment): Attachment is a link that says one object is fixed to another and moves with it. Includes a sign on a wall. Excludes a part, which the object is not whole without.
- `pose` (pose): A pose is a position and the direction something faces, measured in one coordinate frame. Includes a yaw in degrees. Excludes the way a character stands or gestures.
- `coordinate-frame` (coordinate frame): A coordinate frame is a choice of origin, axes and unit that positions are measured in. Ours is right-handed, Y up, +Z to the front, in metres. A room or drawer has a frame of its own. Excludes a picture frame.
- `anchor` (anchor): An anchor is a marked spot on a thing where another thing is meant to join or stand. Includes the end of a bridge where a road must meet it. Excludes the thing that joins there.
- `footprint` (footprint): A footprint is an area of ground or floor that something covers. Includes the outline of a building or a piano. Excludes the plot around a building.
- `clearance` (clearance): A clearance is a space that must be left empty around something so that it can be used or passed. Includes room for a drawer to open and a van to turn. Excludes space that happens to be empty.
- `usable-volume` (usable volume): A usable volume is a space inside a container that things can really fill. Smaller than the outside size. Excludes how much is in it now.
- `openness` (openness): Openness is a measure of how far a joint has moved between shut and fully open. From 0 to 1, whatever the joint's length. Excludes the limits in metres or degrees.

## Outside terms

- `bot:zone`: a part of the physical world or a virtual world that is inherently both located in it and has a 3D extent
- `bot:site`: a zone that contains, or is meant to contain, one or more buildings
- `bot:building`: an independent unit of the built environment with a characteristic spatial structure
- `bot:storey`: a level part of a building that holds horizontally connected spaces
- `bot:space`: a limited three-dimensional extent, bounded actually or theoretically
- `bot:element`: a constituent of a building with a characteristic technical function, form or position
- `bot:interface`: the surface where two elements, two zones, or an element and a zone meet
- `bot:adjacent-zone`: two zones that share part of their boundary
- `bot:contains-zone`: one zone lies wholly inside another
- `opendrive:road`: the core element of the network, running along one reference line
- `opendrive:road-reference-line`: the horizontal alignment of a road, from which everything else on it is positioned
- `opendrive:lane`: a strip of a road, attached to the reference line, that serves one function such as driving or biking
- `opendrive:lane-section`: a stretch of road over which the number and function of lanes stay the same
- `opendrive:junction`: the place where three or more roads meet and traffic can change from one to another
- `opendrive:connecting-road`: a road inside a junction that links an incoming road to an outgoing one
- `opendrive:direct-junction`: a motorway entry or exit where lanes split or merge and no traffic crosses
- `opendrive:road-elevation`: the height profile along the reference line of a road
- `opendrive:signal`: a traffic sign, traffic light or road marking that controls traffic
- `opendrive:road-marking`: paint on the road, such as a lane line, a parking box or a stop line
- `opendrive:junction-group`: several junctions that routing treats as one, such as a roundabout or an interchange
- `opendrive:static-road-network`: the connected roads and fixed objects that do not change during a simulation run
- `osm-restriction:turn-restriction`: a from way, a via and a to way that vehicles may not, or may only, follow in that order
- `osm-restriction:conditional-restriction`: a banned turn that holds only at certain times of day
- `osm-restriction:except`: a list of vehicle types a turn restriction does not apply to
- `citygml-3:occupied-space`: a volume that blocks space, such as a building, a bridge or a tree
- `citygml-3:unoccupied-space`: a volume that does not block space, such as a room or the clear height above a road
- `citygml-3:logical-space`: a space grouped by theme and not by physical bounds, such as a flat made of its rooms
- `citygml-3:building-unit`: the rooms of one flat or one shop inside a larger building
- `citygml-3:city-furniture`: a fixed object in public space, such as a lamp post or a bench
- `citygml-3:traffic-space`: the part of a road that vehicles or people move through
- `citygml-3:auxiliary-traffic-space`: the part of a road that is not for moving along, such as a verge or a kerb
- `citygml-3:road-intersection`: a stretch of traffic space that several roads share
- `citygml-3:land-use`: an area of the ground given to one purpose
- `indoorgml-2:cell-space`: the basic unit of indoor space, such as a room or a corridor
- `indoorgml-2:cell-boundary`: the surface or line that bounds a cell of indoor space
- `indoorgml-2:transfer-space`: a space that gives passage between other spaces, such as a doorway
- `indoorgml-2:edge`: an adjacency or connectivity relationship between two nodes
- `indoorgml-2:navigable-space`: an indoor space that people can move through
- `scene-graph:place`: an obstacle-free location in a map that a robot can move between in a straight line
- `scene-graph:room`: a node with a centre, joined by edges to the rooms next to it
- `scene-graph:object`: a thing with a class, a centre and a bounding box, linked to the room it is in
- `scene-graph:agent`: something that moves through the scene, kept as a trail of poses over time
- `omnigibson-states:inside`: whether one object is within another, tested by rays along the axes
- `omnigibson-states:on-top`: whether one object touches another that lies beneath it
- `omnigibson-states:open`: whether a joint of an object has moved past a threshold from closed
- `omnigibson-states:attached-to`: a rigid or flexible join from a child object to its one parent
- `omnigibson-states:next-to`: whether two objects are close together at about the same height
- `osm-highway:motorway`: a restricted-access major road with its two directions divided
- `osm-highway:motorway-link`: a slip road that leads to or from a motorway
- `osm-highway:residential-road`: a road that gives access to housing and does not link settlements
- `osm-highway:service-road`: an access road inside an estate, a car park or an alley
- `osm-highway:pedestrian-street`: a street mainly for people on foot, sometimes open to vehicles for part of the day
- `osm-highway:footway`: a path mainly or only for people on foot
- `osm-highway:steps`: a flight of stairs on a footway
- `osm-highway:corridor`: a hallway inside a building
- `osm-highway:crossing`: the part of a footway that takes people over a road
- `osm-highway:traffic-island`: a safe place to stand between two halves of a crossing
- `osm-highway:track`: a road mainly for farm or forestry use
