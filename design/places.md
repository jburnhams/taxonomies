# Country data for flags and maps

**In one line**: keep one small set of place tables here, keyed by Wikidata id, built by a script from public datasets
with a short hand-written override file; Etch reads a pinned copy and keeps the drawing (outlines, flag files, looks).

**Status**: proposal, 2026-12-24. Nothing is built. Jonathan decides (J-numbers when adopted).

**In plain words**: an app needs to know that "Holland" means the Netherlands, that Wales is a country inside the United
Kingdom, what each flag looks like and who borders whom. Experts already publish all of this. No one of them gets all of
it right for us, so we take each thing from the source that does it best and write down only our own choices.

## Not a glossary

A glossary defines words for kinds of thing. France is not a kind, it is one thing. So the places are a **dataset**
(`data/places/`), outside `domains/` and its rounds, raters and name tests. The words for the kinds (country,
territory, continent, capital, flag) are ordinary terms and can get entries later.

## What the sources showed

Checked on 2026-12-24 by downloading and joining them.

| Source | Licence | Take from it | What is wrong with it alone |
|---|---|---|---|
| [Wikidata](../sources/wikidata/) | CC0 | the id, capitals, flag-of links, aliases | 258 current ISO codes but 4 name two items (DK, NL, CY, EH); "borders" mixes sea and land |
| [Natural Earth](../sources/natural-earth/) | public domain | outlines, ISO codes, a Wikidata id on each shape, names in other languages | 3 of 242 shapes have no ISO code and 3 share `AU`; last commit 2022-06-02 |
| [CLDR](../sources/cldr/) 49 | Unicode | British and other names, short and variant names, UN M49 regions | labels written for menus ("Congo - Kinshasa", "Myanmar (Burma)", "St. Lucia") |
| [country-flags](../sources/country-flags/) | public domain (its claim) | flags at their true proportions | 255 flags; last commit 2026-03-10 |
| [flag-icons](../sources/flag-icons/) | MIT | flags all 4:3, for rows of same-sized tiles | proportions are not the real ones |
| [mledoze/countries](../sources/mledoze-countries/) | ODbL | nothing: used only to compare | share-alike terms |

- **All 533 flag files pass `strata_python.svg.guard` and render with resvg**, so Etch can serve them as they are.
- **The 194 places mledoze marks as UN members (the 193 members, plus the Vatican, which it wrongly marks as one) all have an outline at 1:50m
  and a flag.**
- **Natural Earth's Wikidata id differs from the ISO-code lookup for 4 shapes** (Saint Helena, Palestine and two
  Australian territories), so the join needs a few hand rows.
- **Land borders**: Wikidata and mledoze agree exactly for 116 of those 194 and differ for 78, largely because Wikidata
  counts sea borders.
- **7 places have more than one capital** in Wikidata (South Africa, Bolivia, Sri Lanka, among them).

## The shape

| File | One row is | Columns |
|---|---|---|
| `places.csv` | a place | `id` (Wikidata), `type`, `iso2`, `iso3`, `status`, `ne_ids` |
| `names.csv` | a name of a place | `id`, `lang`, `name`, `use` (preferred, official, short, alias, former, adjective, people), `source` |
| `relations.csv` | a link | `from`, `relation`, `to`, `note`, `source` |
| `flags.csv` | a flag | `id`, `set`, `file`, `aspect`, `source`, `commit` |
| `overrides.csv` | a choice of ours | `id`, `field`, `value`, `reason` |

- **Id**: the Wikidata id, as J38 reuses outside identifiers. ISO codes are columns, not the key, because some places
  have none and some share one. A former name is a name; a former country is its own place.
- **`type`**: sovereign state, constituent country (England), dependency, disputed, continent, region. Seas and cities
  join the same table when a map or question needs them.
- **`status`**: UN member, UN observer, partly recognised, none. Apps filter on it instead of keeping their own lists.
- **Relations**: `part of` (with the scheme in `note`: UN M49 or school continent, which differ for Russia),
  `dependency of`, `land border`, `sea border`, `capital` (with its role in `note`). Land borders are worked out from
  the outlines, then checked against Wikidata.
- **Names**: the preferred name is the plain British one a child would hear ("Ivory Coast", not "Côte d'Ivoire" or a
  menu label). Every other spelling is an alias that finds it.
- **Outlines** stay in Etch, as now; `ne_ids` joins them. **Flag files** stay with Etch too: this repo records which
  file at which commit. A model never draws either, which is already Etch's rule for coasts.

## Who does what

1. **Here**: `tools/build_places.py` reads pinned commits of the sources plus `overrides.csv` and writes the four
   tables; a check fails on a duplicate preferred name, a dangling id, a one-way border or a UN member with no flag.
2. **Etch**: its map build keeps Natural Earth's `WIKIDATAID`; its hand-written `COUNTRY_ALIASES`, `CITY_NAMES` and
   `UK_NAMES` in `geo.py` are replaced by `names.csv`; flags are served as `flag:<preferred name>`.
3. **strata-taxonomy**: imports the same files later. Nothing here waits for it.

## Choices to confirm

| Question | Proposed | Why |
|---|---|---|
| What counts as a country in a quiz? | UN members and the 2 observers; England, Scotland, Wales and Northern Ireland as countries of the UK | the usual school list; everything else stays findable |
| Whose borders? | keep Etch's de facto ones and mark disputed places | what it draws today; Natural Earth also carries other viewpoints (`FCLASS_GB` and others) |
| Which flags to draw against? | true proportions; 4:3 only for tiles | a child should learn the real shape |
