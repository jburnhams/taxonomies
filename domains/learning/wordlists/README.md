# Learning word lists

**In one line**: product-neutral controlled word lists stored as CSV tables under `domains/learning/wordlists/`, governed by this repo's uniqueness rules and `term-request` dispute process.

## Why CSV tables instead of `glossary.md`

Following `domains/pictures/concepts.csv`, leaf vocabulary items live in compact CSV tables rather than hundreds of prose entries in `glossary.md`. Only words that need disambiguation, definition or dispute decisions also receive glossary entries. Disputes and requested edits travel through GitHub `term-request` issues and are logged in [`../changelog.md`](../changelog.md).

## Ownership boundary

- **Here (`taxonomies/domains/learning/wordlists/`)**: immutable `id`, preferred `word`, `aliases`, `category`, symmetric `related_confusables`, `differs`, `plural`, `article`, `colour`, `shape`, general UK lexical `ipa` and `syllables` (blank until verified), coarse familiarity `tier`, descriptive `picture_ref` and `status` (`candidate`, `approved`, `deprecated`).
- **In `learning-research`**: curriculum and programme provenance (`L&S` phase, `NC App 1`, `CDI`, `Dolch`, `NHS`), programme-specific GPC segmentations (`segments`, `onset`) and skill links, keyed by canonical word `id`.
- **In `strata-etch` / `domains/pictures/`**: picture SVGs, looks, complex `map:`/`diagram:` specs and hit-regions. Rows here hold a descriptive concept name only, never a raw icon-set ID (`noto:*`, `lucide:*`).
- **In learning apps (for example `flashtap`)**: example sentences, generated voice clips and recorded phonemes.

This folder supersedes the unmerged `domains/flashtap-words/` proposal (2026-12-20).

## `picture-words.csv`

Seeded 2026-12-20 from `jburnhams/flashtap` branch `claude/word-confusable` (`src/flashtap/packs/words.toml`, 192 words), with `picture_ref` mapped to `domains/pictures/concepts.csv` headings (branch `origin/pictures-first-round`) via `src/flashtap/pictures/catalogue.json`.

| Column | Rule |
| --- | --- |
| `id` | Lowercase ASCII hyphenated immutable slug |
| `word` | Preferred label; unique across all `word` and `aliases` values |
| `aliases` | `\|`-separated alternative names; no overlapping aliases across two words |
| `category` | One singular slug (`animal`, `body-part`, `clothing-item`, `everyday-thing`, `food`, `home-item`, `nature-item`, `person`, `place`, `play-item`, `shape`, `vehicle`) |
| `related_confusables` | `\|`-separated sorted symmetric IDs of words a learner could confuse |
| `differs` | Short cue telling confusable pairs apart (required when `related_confusables` is non-empty) |
| `plural`, `article`, `colour`, `shape` | General linguistic or visual attributes (empty when inapplicable) |
| `ipa`, `syllables` | General UK pronunciation and syllable count (blank until verified) |
| `tier` | Coarse general familiarity tier (`0`-`3`; curriculum citations live in `learning-research`) |
| `picture_ref` | Descriptive `domains/pictures/` concept name (never `noto:*` or `lucide:*`) |
| `status` | `candidate`, `approved` or `deprecated` (seeded rows start `candidate` until reviewed; deprecate, never delete) |

### Pending `domains/pictures/` concept entries (17 of 192)

175 of 192 rows match existing headings in `origin/pictures-first-round:domains/pictures/concepts.csv`. The 17 rows below were absent from Flashtap's `catalogue.json` (and therefore Etch) at seed time and carry provisional descriptive `picture_ref` values pending addition to `domains/pictures/` and `strata-etch`:

- Shapes (11): `red-circle`, `blue-circle`, `green-circle`, `yellow-circle`, `red-square`, `blue-square`, `green-square`, `orange-square`, `white-square`, `black-square`, `orange-diamond`
- Other (6): `ten` (`keycap 10`), `tooth` (`tooth`), `thumb` (`thumbs up`), `mother` (`woman`), `father` (`man`), `brother` (`boy`)
