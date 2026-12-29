# Technical University of Munich (TUM GIS), road2citygml3 guideline

- **Source**: TUM GIS, *road2citygml3* guideline, version 1.0, copyright 2022, last updated 2023-05-10. The page names no authors.
- **Type**: Modelling guideline
- **Access**: open (CC BY 4.0)
- **URL**: https://tum-gis.github.io/road2citygml3/guideline/guideline.html
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: the introduction page. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`citygml-3/`](../citygml-3/), as a second account of how it divides roads

## What is distinctive

Shows how one road is drawn in CityGML 3.0 at three grains.

## Notes

- A road splits into sections, which belong to one road, and intersections, which several roads share.
- Traffic space is where traffic moves; auxiliary traffic space is the rest of the road.
- Its three grains are area (full width), way (one per use, such as a carriageway or a pavement) and lane.
