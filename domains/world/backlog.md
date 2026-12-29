# World taxonomy: backlog

Concepts a drafted term opens and stage 1 does not define (method v1.1 M8).

| Concept | Opened by | Warrant | Stage |
|---|---|---|---|
| traffic signal, sign, priority | `permitted-movement` | OpenDRIVE signal | 2 |
| lane type (bus, cycle, verge) | `lane` | OpenDRIVE lane type | 2 |
| roundabout, interchange | `junction` | OpenDRIVE junction group | 2 |
| railway, station, ferry crossing | `network-link` | `NetworkEdgeKind` rail, water | 2 |
| gradient, elevation | `road-segment` | OpenDRIVE road elevation | 2 |
| lift, ladder | `stairway` | none in our code yet | 3 |
| garden, yard | `plot` | "bandstand hedge garden" in world.py | 3 |
| room template | `room` | world-plan.md, "templates" | 3 |
| household, owner | `occupant` | strataville.md, "Who owns it" | 4 |
| opening hours, timetable | `permitted-use` | strataville.md | 4 |
| event, weather, season | `condition` | town environment | 4 |
| streaming chunk | `district` | `DistrictChunk` | not planned: how a world is loaded |
