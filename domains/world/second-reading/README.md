# World stage 1: second reading of the outside matches

**In one line**: OpenAI and Gemini matched all 81 terms to the 58 standard terms of [`standards.csv`](../standards.csv) without
seeing the first reader's answers. They agree with each other more than with the first reading, and ten matches changed.

- **What they saw**: [`prompt.md`](./prompt.md), our definitions and one line for each outside term. Not the standards themselves.
- **Rule used**: where both second readers give the same relation, it replaces the first. Where they differ, the first stands and
  the row says who differs.
- **Changed**: `motorway`, `slip-road`, `street-furniture` to broader; `junction` (twice), `turn-restriction`, `premises`,
  `adjacency` to narrower; `room` (IndoorGML) and `network` to close. One of the two `junction` rows rests on Gemini alone.
- **Withdrawn**: `item` and `fixture` as kinds of scene-graph object. Neither second reader chose it.
- **Added**: `fixture`, `pavement`, `street`, `road-segment`, `stairway`, `wall`, `carriageway`, `clearance`.
- **Not carried over**, as only one of the two gave them: `land`, `town`, `district`, `opening`, `entrance`, `compartment`,
  `usable-volume`, `openness`, and second choices for terms that already have a match.
- **Limit**: `standards.csv` leaves out four terms the first reader used (OSM sidewalk, CityGML Section, OpenDRIVE bridge,
  IndoorGML Node), so those four matches have had one reader.
