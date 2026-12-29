# Nathan Hughes et al., "Foundations of Spatial Perception for Robotics: Hierarchical Representations and Real-time Systems"

- **Source**: Nathan Hughes et al., "Foundations of Spatial Perception for Robotics: Hierarchical Representations and Real-time Systems", arXiv 2305.07154.
- **Type**: Preprint
- **Access**: open
- **URL**: https://arxiv.org/abs/2305.07154
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: the account of the layers, in sections II-D and III. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

A robot's map as layers: surfaces, objects and agents, places, rooms, buildings.

## Notes

- What a link means depends on its layer. Between places it says one can be reached in a straight line from the other; between rooms, that they are adjacent; between objects, that they are near.
- Between layers, a room is linked to the places in it and a building to its rooms, but an object only to its nearest place (section III-B).
- The five layers run in the same order as our levels from building down, and stop at the building.
- The author list was not checked beyond the first name.
