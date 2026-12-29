# W3C Linked Building Data Community Group, Building Topology Ontology (BOT)

- **Source**: W3C Linked Building Data Community Group, *Building Topology Ontology (BOT)*, version 0.3.2.
- **Type**: Ontology of buildings
- **Access**: open (licence not checked)
- **URL**: https://w3id.org/bot
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: the class and property list of version 0.3.2, on a mirror (https://liusemweb.github.io/CEON/ontology/bot/0.3.2/index.html). Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

A very small vocabulary for how a building divides into storeys, spaces and elements.

## Notes

- Classes: Zone (Site, Building, Storey, Space), Element, Interface. Links: adjacentZone, containsZone, hasStorey, hasSpace, containsElement, hasSubElement.
- A Zone may be "a part of the physical world or a virtual world", so a game world is within its scope.
- It has no doors, rooms by use, or loose items: a door is an Element and a room a Space.
