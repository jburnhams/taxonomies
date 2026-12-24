# Country data for maps

**In one line**: a small set of place tables lives here, keyed by Wikidata id, built by a script from public datasets
with a short hand-written override file; Etch reads a pinned copy and keeps the drawing (outlines, flags, looks).

**Status**: adopted 2026-12-24 (J41-J43); built in [`data/places/`](../data/places/README.md). Flags are Etch's work
and are not held here.

**In plain words**: an app needs to know that "Holland" means the Netherlands, that Wales is a country inside the United
Kingdom and who borders whom. Experts already publish all of this. No one of them gets all of it right for us, so we
take each thing from the source that does it best and write down only our own choices.

## Not a glossary

A glossary defines words for kinds of thing. France is not a kind, it is one thing. So the places are a **dataset**
(`data/places/`), outside `domains/` and its rounds, raters and name tests. The words for the kinds (country,
territory, continent, capital, flag) are ordinary terms and can get entries later.

## What the sources showed

Checked on 2026-12-24 by downloading and joining them.

| Source | Licence | Take from it | What is wrong with it alone |
|---|---|---|---|
| [Wikidata](../sources/wikidata/) | CC0 (not checked on the site) | the id, capitals, aliases | 258 current ISO codes but 4 name two items (DK, NL, CY, EH); "borders" mixes sea and land |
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
| `names.csv` | a name of a place | `id`, `lang`, `name`, `use` (preferred, official, short, alias, people), `source` |
| `relations.csv` | a link | `from`, `relation`, `to`, `note`, `source` |
| `facts.csv` | a currency or official language | `id`, `fact`, `code`, `name`, `status`, `source` (CLDR) |
| `overrides.csv` | a choice of ours | `table`, `action` (set, add, remove), `id`, `field`, `value`, `note`, `reason` |
| `snapshot/wikidata.json` | what Wikidata answered, dated | capitals, aliases, demonyms, region ids |

- **Id**: the Wikidata id, as J38 reuses outside identifiers. ISO codes are columns, not the key, because some places
  have none and some share one.
- **`type`**: sovereign state, constituent country (England), dependency, disputed, continent, region, city (capitals).
- **`status`**: un member, un observer, partly recognised, none. Apps filter on it instead of keeping their own lists.
- **Relations**: `part of` (note: `school continent` or `un m49`, which differ for Russia), `dependency of`,
  `land border` (worked out from the outlines), `capital` (with its role where there are several). Sea borders are left
  out: Wikidata mixes them in with land ones and states neither which.
- **Names**: the preferred name is the plain British one a child would hear ("Ivory Coast"). Every other spelling is an
  alias that finds it. A preferred name is unique per language among countries and territories; a city or region may
  share one (Luxembourg).
- **Outlines** stay in Etch; `ne_ids` joins them. A model never draws a coast or a border.

## Who does what

1. **Here**: `tools/build_places.py` reads pinned commits of Natural Earth and CLDR, the dated Wikidata snapshot
   (Wikidata has no commits, so `--refresh` takes a new one) and `overrides.csv`, and writes the three tables.
   `tools/check_places.py`, run in CI, fails on a missing or repeated preferred name, a dangling id, a one-way border,
   or a UN member or observer with no outline, continent or capital (UK countries need only an outline).
2. **Etch**: its map build keeps Natural Earth's ids; its hand-written `COUNTRY_ALIASES`, `CITY_NAMES` and `UK_NAMES`
   in `geo.py` are replaced by `names.csv`. It is adding flags itself; to join them to these tables, key them on the
   Wikidata id or ISO code and treat names only as lookups.
3. **strata-taxonomy**: imports the same files later. Nothing here waits for it.

## Choices made

Jonathan agreed all three on 2026-12-24.

| Question | Answer |
|---|---|
| What counts as a country in a quiz? | UN members and the 2 observers; England, Scotland, Wales and Northern Ireland as countries of the UK |
| Whose borders? | Etch's de facto ones, with disputed places marked |
| Which flags to draw against? | True proportions, 4:3 only for tiles (Etch's to apply) |
