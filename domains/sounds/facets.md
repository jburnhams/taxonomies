# Sounds taxonomy: facets

**In one line**: one sorting question for every sound action, which broad family of acoustic event it describes (`sound-family`), with seven values.

**In plain words**: a facet is a short sorting question whose answers describe any item in the list. Apps and reviewers use `sound-family` to browse sound actions (animal calls apart from impacts, impacts apart from machinery) and to spot gaps in a game or asset pack.

**Status**: proposed 2026-12-25 (`candidate`; no agreement rounds yet). Primary outside source: Google AudioSet Ontology (`d417d32`).

## Facets

### Sound family (`sound-family`)

- **Question**: Which broad family of acoustic event does this sound action represent?
- **Values**: `vocalisation`, `locomotion`, `impact`, `interaction`, `mechanism`, `music`, `nature`
- **Rule**: Choose by what produces the sound in the scene: a living voice or breath (`vocalisation`), body movement through space (`locomotion`), a collision or sudden burst (`impact`), an intentional interaction or gameplay event (`interaction`), a machine, vehicle or hardware mechanism (`mechanism`), a pitched musical or celebratory cue (`music`), or weather, water, fire or ambient background (`nature`).
- **Source**: Adapted from the top-level branches of Google AudioSet Ontology (`d417d32`) plus gameplay events (`merge`, `pickup`, `drop`, `attack`, `death`) needed by `strata-etch` and `strata-game`.
