# Learning word lists

**In one line**: product-neutral controlled word lists stored as CSV tables under `domains/learning/wordlists/`, governed by this repo's uniqueness rules and `term-request` dispute process.

**Spelling**: every word is in British English (`colour`, `centre`, `mum`). A word taken or levelled from an American source is matched and stored in its British form; the American spelling is never copied in.

## Why CSV tables instead of `glossary.md`

Following `domains/pictures/concepts.csv`, leaf vocabulary items live in compact CSV tables rather than hundreds of prose entries in `glossary.md`. Only words that need disambiguation, definition or dispute decisions also receive glossary entries. Disputes and requested edits travel through GitHub `term-request` issues and are logged in [`../changelog.md`](../changelog.md).

## Ownership boundary

- **Here (`taxonomies/domains/learning/wordlists/`)**: immutable `id`, preferred `word`, `aliases`, `category`, symmetric `related_confusables`, `differs`, `plural`, `article`, `colour`, `shape`, general UK lexical `ipa` and `syllables`, coarse familiarity `tier`, descriptive `picture_ref` and `status` (`candidate`, `approved`, `deprecated`).
- **In `learning-research`**: curriculum and programme provenance (`L&S` phase, `NC App 1`, `CDI`, `Dolch`, `NHS`), programme-specific GPC segmentations (`segments`, `onset`) and skill links, keyed by canonical word `id`.
- **In `strata-etch` / `domains/pictures/`**: picture SVGs, looks, complex `map:`/`diagram:` specs and hit-regions. Rows here hold a descriptive concept name only, never a raw icon-set ID (`noto:*`, `lucide:*`).
- **In learning apps (for example `flashtap`)**: example sentences, generated voice clips and recorded phonemes.

This folder supersedes the retired `domains/flashtap-words/` domain (PR #199, retired 2026-12-21).

## Meanings

Each word's meaning, the pictures that share it and what it is a kind of are in
[`data/meanings/`](../../../data/meanings/README.md), joined by the word. A word added here needs a row there too, except in `priority-words.csv`, which lists frequency, not meanings.

## `spelling-words.csv`

278 words for reading and spelling practice, grouped by the sound and how it is spelt in that word (alternative spellings, rarer spellings and endings). Seeded 2026-12-22 from example words in the England English Appendix 1 and Letters and Sounds texts.

| Column | Rule |
| --- | --- |
| `id` | Lowercase immutable slug, unique in the file |
| `word` | The word as written (names of days and months keep their capital) |
| `sound` | The phoneme (or ending) being spelt, General UK, between slashes; the unstressed ending of happy and monkey is `/i/`, apart from the `/iː/` of see, and new and tube are `/juː/` |
| `spelling` | The letters that spell it in this word (`a-e` for a split digraph). It is the pattern as curricula teach it, so it may include a letter that keeps its own sound: the `w` in `wor` (word), the `l` in `al` (ball, though not walk or talk) |
| `status` | `candidate`, `approved` or `deprecated`; not yet teacher-reviewed |

Curriculum sources and skill links are in `learning-research` (`curriculum/wordlists/spelling-words-provenance.json`).

## `picture-words.csv`

Seeded 2026-12-20 from `jburnhams/flashtap` branch `claude/word-confusable` (`src/flashtap/packs/words.toml`, 192 words), with `picture_ref` mapped to `domains/pictures/concepts.csv` headings (merged in PR #201) via `src/flashtap/pictures/catalogue.json`.

| Column | Rule |
| --- | --- |
| `id` | Lowercase ASCII hyphenated immutable slug |
| `word` | Preferred label; unique across all `word` and `aliases` values |
| `aliases` | `\|`-separated alternative names; no overlapping aliases across two words |
| `category` | One singular slug (`animal`, `body-part`, `clothing-item`, `everyday-thing`, `food`, `home-item`, `nature-item`, `person`, `place`, `play-item`, `shape`, `vehicle`) |
| `related_confusables` | `\|`-separated sorted symmetric IDs of words a learner could confuse |
| `differs` | Short cue telling confusable pairs apart (required when `related_confusables` is non-empty) |
| `plural`, `article`, `colour`, `shape` | General linguistic or visual attributes (empty when inapplicable) |
| `ipa`, `syllables` | General UK (RP/Southern Standard British) phonemic citation form in `/…/` and integer syllable count (cross-checked with `espeak-ng -v en-gb --ipa`; dictionary corrections applied for `scissors` `/ˈsɪzəz/`, `castle` `/ˈkɑːsəl/`, `basket` `/ˈbɑːskɪt/`, `sloth` `/sləʊθ/`, `sandwich` `/ˈsænwɪtʃ/`, `banana` `/bəˈnɑːnə/`, `handbag` `/ˈhændbæɡ/`, and `/ə/` before syllabic `l`; triphthongs counted as two syllables in `lion`, `flower`, `fire engine` and `orange diamond`; not yet teacher/phonetician-reviewed) |
| `tier` | Coarse general familiarity tier (`0`-`3`; curriculum citations live in `learning-research`) |
| `picture_ref` | Descriptive `domains/pictures/` concept name, from `concepts.csv` or `wordlists/key-concepts.csv` (never `noto:*` or `lucide:*`) |
| `status` | `candidate`, `approved` or `deprecated` (seeded rows start `candidate` until reviewed; deprecate, never delete) |

### `domains/pictures/` reconciliation (192 of 192)

All 192 rows match headings in [`../../pictures/concepts.csv`](../../pictures/concepts.csv). The 17 rows that were absent from Flashtap's original `catalogue.json` were added as concepts `903`-`919` on 2026-12-21 with `subject_group=unsorted` (pending a future facet round covering shapes, symbols, body parts, gestures and people):

- Shapes (`903`-`913`, `flashtap_category=shapes`): `red circle`, `blue circle`, `green circle`, `yellow circle`, `red square`, `blue square`, `green square`, `orange square`, `white square`, `black square`, `orange diamond`
- Other (`914`-`919`): `ten` (`keycap 10`, `symbols`), `tooth` (`tooth`, `body`), `thumb` (`thumbs up`, `gestures`), `mother` (`woman`, `people`), `father` (`man`, `people`), `brother` (`boy`, `people`)

## `priority-words.csv`

Common words in teaching order, most widely met first. The order was worked out in `learning-research` (`design/priority-words.md`) from how many children's texts hold each word; their share figures are not copied here. The age ratings are.

| Column | Rule |
| --- | --- |
| `id`, `word` | As in the other lists; unique |
| `rank` | 1 is the most widely met |
| `aoa_years`, `aoa_source` | Age of acquisition, in years. `rating`: the Kuperman et al. 2012 adult mean; `second rating`: the other rating column in CPB-Lex (Green et al. 2023); `base word`: the lemma's rating; `estimate`: our own linear fit (mean error about a year). The ratings are adults' memories, not tests of children, and the datasets state no separate data licence |
| `lemma` | The base word |
| `ipa`, `sound_count`, `syllables` | From eSpeak NG (British), not checked word by word |
| `correspondences` | Which letters spell which sound (`-` is silent) |
| `phase`, `tricky_parts`, `patterns` | Letters and Sounds phase by which every correspondence is met, what it does not teach, and spelling patterns; our own labelling, not teacher-reviewed |
| `status` | `candidate` until reviewed |
