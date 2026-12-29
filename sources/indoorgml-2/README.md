# Open Geospatial Consortium, IndoorGML 2.0

- **Source**: Open Geospatial Consortium, *IndoorGML 2.0*, 22-045r5.
- **Type**: Standard for indoor navigation
- **Access**: open (licence not checked)
- **URL**: https://docs.ogc.org/is/22-045r5/22-045r5.html
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: the terms and the core model. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

Treats the inside of a building as cells and a graph between them.

## Notes

- CellSpace is "the basic unit of indoor space, such as room and corridor".
- An edge is adjacency or connectivity: two rooms can touch with no way through, which is why we keep `adjacency` and `passage` apart.
