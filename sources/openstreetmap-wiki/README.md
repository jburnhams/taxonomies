# OpenStreetMap contributors, OpenStreetMap Wiki: Key:highway and Relation:restriction

- **Source**: OpenStreetMap contributors, *OpenStreetMap Wiki*: Key:highway and Relation:restriction, read 2026-12-29.
- **Type**: Tagging guide of a public map
- **Access**: open (licence not checked)
- **URL**: https://wiki.openstreetmap.org/wiki/Key:highway
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: both pages; Key:highway as far as the path values, not the node values. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

Road classes and turn restrictions that real routing software reads.

## Notes

- A turn restriction has a from way, a via node or ways, and a to way. `no_*` bans the movement and `only_*` requires it.
- It can hold for one kind of vehicle, except for others, or at certain times.
