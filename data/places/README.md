# Places

Countries, territories, continents, regions and capitals, their names and how they relate. Why and what the columns
mean: [`design/places.md`](../../design/places.md).

```bash
python3 tools/build_places.py            # rebuild from the pinned sources, the snapshot and overrides.csv
python3 tools/build_places.py --refresh  # also take a new Wikidata snapshot
python3 tools/check_places.py
```

Edit [`overrides.csv`](./overrides.csv), never the generated tables.

- `ne` rows map a Natural Earth code (`id`) to the Wikidata id to use.
- `places` rows set column `field` of place `id` to `value`.
- `names` rows: `set preferred` names place `id`; `add` and `remove` take `field` as the use and `value` as the name.
- `facts.csv` is not covered by overrides: it is CLDR's data as it stands.
- `relations` rows: `field` is the relation and `value` the other place's id; `set` with `capital` gives its role.

**Sources**: Natural Earth (public domain), Unicode CLDR (Unicode Licence v3), Wikidata (CC0, not checked on the site).

**`facts.csv`** holds the money (ISO 4217 code) and the official languages of each place that has an ISO code, from CLDR.
Its currencies share at least one with Wikidata's for every UN member. Its languages go by CLDR's `status`; it gives Arabic
in Israel as official, which has been "special status" since 2018, and it has no English name for 19 of the languages.

Pictures and words are linked to these places in [`data/meanings/`](../meanings/README.md).

**Known gaps**: names are English only; places too small for the 1:50m outlines (Gibraltar, French Guiana as its own
place) have no row; capital roles where there are several come from general knowledge and are not checked against a
source.
