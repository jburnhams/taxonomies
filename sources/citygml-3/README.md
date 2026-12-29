# Open Geospatial Consortium, CityGML 3.0

- **Source**: Open Geospatial Consortium, *CityGML 3.0*, conceptual model 20-010 and user guide 20-066.
- **Type**: Standard for 3D city models
- **Access**: open (licence not checked)
- **URL**: https://docs.ogc.org/guides/20-066.html
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: parts of the user guide and of the conceptual model, and a guideline on roads (https://tum-gis.github.io/road2citygml3/guideline/guideline.html); the data dictionary with the formal definitions was not reached. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

Divides everything into space that is filled, space that is free and space that is only grouped.

## Notes

- Buildings are occupied space; rooms and traffic spaces are unoccupied; a building unit is a logical space made of rooms.
- A road divides into sections and intersections, and into traffic space and auxiliary traffic space.
