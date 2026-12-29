# ASAM, OpenDRIVE

- **Source**: ASAM, *OpenDRIVE*, version 1.8.0.
- **Type**: Standard for road networks in driving simulation
- **Access**: open to read online (licence not checked)
- **URL**: https://publications.pages.asam.net/standards/ASAM_OpenDRIVE/ASAM_OpenDRIVE_Specification/1.8.0/specification/03_terms_and_definitions/03_terms_and_definitions.html
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: section 3, "Terms and definitions" (43 terms). Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

The most exact public account of roads, lanes and junctions for a simulator.

## Notes

- A road follows one reference line; lanes are attached to it, and lane sections split it where their number or use changes.
- A junction holds connecting roads. A direct junction is a motorway entry or exit where no traffic crosses.
- Its lane types include ones nobody drives on, so its lane is wider than ours.
