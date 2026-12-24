# Wikidata

- **Source**: *Wikidata*.
- **Type**: Collaborative knowledge graph
- **Access**: open (CC0, not checked on the site)
- **URL**: https://www.wikidata.org/
- **Read**: Read 2026-12-24 in part: single items and queries through the public query service.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md), [`domains/agents/matches.sssom.tsv`](../../domains/agents/matches.sssom.tsv)

## What is distinctive

An identifier for almost everything, with links out to other datasets. Anyone can edit it.

## Notes

- **Test on everyday words** (108 of our picture words whose WordNet meaning had been checked against our own category). Its stored WordNet 3.1 identifiers (`P8814`) led to an item for 96. Of those, 78 reached the right category through "subclass of" (`P279`), 15 more (all animals) only when "parent taxon" (`P171`) was followed too, and 3 did not.
- The three were wrong or odd links: "dolphin" to the fish mahi-mahi, "scooter" to a personal water craft, "police car" to an item about two countries.
- Its parents run wide: a median of 128 ancestors a word, against 12 in WordNet. Milk is a dairy product and a food there, and also a beauty, a complex emotion and an accomplishment. Several upper ontologies are joined at the top.
- So we take its identifiers and not its parents. It files MCP servers under web services, which is wrong for local ones.
- **Country data** (2026-12-24): capitals, English aliases, demonyms and region ids, kept dated in [`data/places/snapshot/`](../../data/places/snapshot/wikidata.json). Used by [`design/places.md`](../../design/places.md).
