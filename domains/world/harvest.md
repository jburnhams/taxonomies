# World taxonomy: harvest

**In one line**: the words our code and design notes already use for a world, with counts, grouped into synonyms and
words with two meanings (process step 3).

**How counted**: [`count.py`](./count.py), uses / files, whole words with plurals, every sense. *Public* is 10 files (30,812
words) of strata-game, strata-python, strata-taxonomy and this repo; *notes* is 15 files (20,124 words) of
learning-research's town, StrataVille, driving and freight notes. One set is mostly code and the other is prose for
people, so a word strong in both is a safe one.

## Synonym sets

| Idea | Words (public; notes) | Chosen |
|---|---|---|
| one particular thing | instance 186; 0 · entity 4; 0 | `world-instance` |
| land set aside for a building | lot 76; 2 · plot 3; 0 · parcel 3; 9 | `plot` |
| named part of a town | district 41; 12 · neighbourhood 2; 3 · zone 24; 0 | `district` |
| a way between two points | edge 58; 8 · segment 8; 0 · link 15; 3 | `network-link`, `road-segment` |
| where ways meet | junction 19; 17 · intersection 1; 0 · node 131; 0 | `junction`, `network-node` |
| way for people on foot | path 142; 20 (file paths included) · footpath 30; 3 · pavement 2; 4 | `footpath`, `pavement` |
| way off a motorway | ramp 4; 4 · slip road 0; 0 | `slip-road` (N5: the British driver's word) |
| where a vehicle stops | stop 5; 52 · delivery stop 2; 1 · loading bay 1; 4 · lay-by 0; 2 | `stopping-place` |
| gap you walk through | door 117; 36 · portal 30; 0 · doorway 6; 3 · entrance 16; 6 | `doorway`, `entrance` |
| one flat or shop in a building | premises 4; 0 · unit 35; 0 (many senses) | `premises` |
| thing that stays put | prop 175; 15 · furniture 32; 5 · fixture 18; 1 | `fixture`, `street-furniture` |
| thing you can take | item 200; 3 · object 6; 7 · thing 18; 18 | `item` |
| holds other things | container 120; 0 · contents 33; 0 · compartment 0; 0 | `container`, `contents`, `compartment` |
| where it is | placement 34; 2 · position 10; 20 · location 4; 11 · pose 3; 7 | `placement`, `pose` |
| a fixed copy of the world | revision 46; 1 · master 20; 0 · snapshot 12; 0 · release 0; 11 (a verb) | `world-revision` |
| what changed in play | session 19; 3 · save 4; 7 · game state 1; 0 | `play-state` |
| usual for the kind | default 120; 2 · typical 95; 0 | `typical-fact` |
| person or animal | animal 2; 14 · character 9; 2 · resident 0; 8 · person 2; 17 | `being`, `resident` |

## Words with two meanings

1. **door**: a hole in a wall, the leaf that shuts it, and the way in to a building. Split into `doorway`, `part` and `entrance`.
2. **shop**: a building, the premises and the business. Split into `building`, `premises` and `business`.
3. **place**: a named location, a verb, and a group of pictures. `named-place` for the first.
4. **unit**: a measure, a flat and a wall cupboard. Avoided.
5. **item**: also a question (`learning`) and a thing being sorted (`taxonomies`). Kept, and mapped as the word only.
6. **layout**: a town's and a screen's. `layout` here is labelled "physical layout".
7. **frame**: coordinate, animation and picture. `coordinate-frame`.
8. **state**: a door's, a save's and a program's. `condition` and `play-state`.
9. **path**: a file's, a walker's and a planned way. `footpath` and `route`.
10. **level**: a storey, a game level, and here a size. The facet is called level; a floor of a building is a `storey`.

## Outside vocabularies

Read in part on 2026-12-29, through page summaries: BOT, ASAM OpenDRIVE, OGC CityGML and IndoorGML, OpenStreetMap,
3D scene graphs (Hughes et al.) and OmniGibson's object states. From what was read, none covers
our range: OpenDRIVE is roads, BOT is buildings, IndoorGML is indoor movement, the robotics ones are rooms and objects,
and CityGML, the widest, has movable tables and chairs, but we found no drawers or small loose things in the
parts read (its data dictionary was not reached). So joining the levels up is ours to do, and most of the parts
have an outside neighbour: see [`matches.sssom.tsv`](./matches.sssom.tsv). OpenUSD's glossary could not be read far
enough to use ([`to-fetch.md`](../../to-fetch.md)).
