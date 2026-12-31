# Changelog

All notable changes, grouped by day, newest first. See [`CLAUDE.md`](./CLAUDE.md).

## 2026-12-30

**README opens with links a visitor can follow (claude/project-thread-lxcjqj).** Jonathan asked for the public pages to be reshaped; the README is the site's front page, and its first link went to `jburnhams/prompts`, which is private (a 404 for anyone else).

- `README.md`: the agent design link goes to the public `jburnhams/agent-design`, with `prompts` named as the private research repo; "Laid out like `prompts`" says what the layout is instead.

**The chicken is drawn as a chicken (claude/project-thread-se4xss).** Review agents reported it was drawn as a rooster.

- `domains/learning/wordlists/picture-words.csv`: `chicken` has the picture `chicken`, and `rooster` is no longer its alias.

**Priority word list (claude/project-thread-qfdov0).** Jonathan asked for the word list to live in the taxonomy, with words and our own columns only.

- **new** `domains/learning/wordlists/priority-words.csv`: ranked words from `learning-research`, with age ratings (asked for afterwards) and without the datasets' share figures; all `candidate`.
- Correction after review: the American spellings `realized`, `realizing`, `recognize` and `recognized` were dropped or respelled (`realising`), leaving 4,996 words; `base word` ages now match the lemma's.
- `domains/learning/wordlists/README.md`: its columns, and that it needs no meanings rows.

## 2026-12-29

**The term request form offers `sounds` and `world`** (branch `claude/project-thread-nqvozd`): `.github/ISSUE_TEMPLATE/term-request.yml` had no option for either domain, so a request for one could not be filed through the form. `tools/test_tools.py`: a test that the form offers every domain with a glossary.

**World domain stage 1 in use** (branch `claude/project-thread-nqvozd`): round 3 agrees at κ 0.96, 0.93 and 1.00 with nothing unsorted; 82 terms approved, subject to Jonathan's veto. `README.md`: status. Details in `domains/world/changelog.md`.

**World domain: round 2, and a ninth level value, `sky`** (branch `claude/project-thread-nqvozd`): all three raters found statements about the sun and weather that no level fits; round 3 tests the fix. Details in `domains/world/changelog.md`.

**World domain: round 1 passed, thirteen names replaced** (branch `claude/project-thread-nqvozd`): results, name-test scores, the second reading of the outside matches, and prompts for round 2. Details in `domains/world/changelog.md`.

**World domain: facet set A chosen, round 1 prepared** (branch `claude/project-thread-nqvozd`): `domains/world/facets.md`, `domains/world/rounds/round-1/` **new** (items, prompts, name-test key ideas, three raters' answers); `probes/`, `rounds/round-1/relabel/` and `second-reading/` **new**, prompts for the next readers. Review findings fixed; `sources/road2citygml3/` and `sources/openusd-glossary/` **new**; `sources/hughes-2023-spatial-perception/` corrected on what a link means.

**New domain: `world`, the words for describing a game world** (branch `claude/project-thread-nqvozd`). Jonathan asked for consistent terms "all the way from highways to cutlery in a drawer", through the full process, before any world data is built. Process steps 0 to 6 are drafted; no rater round or name test has run. Nothing breaking.

- `domains/world/` **new**: scope, samples (172 items and the script that drew them), harvest with counts, three facet sets with one recommended, 81 candidate terms, outside matches for 34 of them, map, backlog.
- `sources/` **new**: `bot`, `asam-opendrive`, `citygml-3`, `indoorgml-2`, `openstreetmap-wiki`, `hughes-2023-spatial-perception`, `omnigibson-object-states`, each read in part; rows in `sources.md`. `to-fetch.md`: the OpenUSD glossary and CityGML's data dictionary.
- `design/strataville.md`: corrected to Jonathan's decision that a town's data is kept in strata-taxonomy, not in the game's files, and to Y up, which our code uses.
- `README.md`: the domain.

**[Strataville world model](design/strataville.md)** proposes how shared meanings and road connections guide an offline OpenUSD build while preserving hand-authored locations. The Westhaven example covers one-way travel and restrictions across multiple junctions.

**Weekly term intake: nothing open, 27 requested terms approved** (branch `claude/term-intake-2026-12-29`). No open term requests and none waiting in the prompts or ux-research changelogs. Nothing breaking.

- `domains/learning/glossary.md`, `domains/learning/changelog.md`: 24 candidates approved.
- `domains/agents/glossary.md`, `domains/agents/changelog.md`: `effort-level`, `artifact`, `acceptance-policy` approved.
- Not promoted: requested candidates with no name test (voice's five, and agents' `retrieval`, `content-bound-approval`, `model-capability`, `sleep-time-compute`), and those whose test or use falls short of J28.

## 2026-12-28

**Term intake: 20 learning requests** (branch `claude/project-thread-yi72l3`, taxonomies#238 to #257). Jonathan asked for the new issues to be processed. 18 new `candidate` terms and 2 aliases; first `domains/learning/matches.sssom.tsv`. Details in `domains/learning/changelog.md`. Nothing breaking.

**`check_domain.py` checks ID spelling and facet values** (branch `claude/check-domain-ids-facets`), two gaps reviewers had to check by hand. Nothing breaking: every domain passes.

- T3: an ID that is not lower-case words joined by hyphens fails.
- T6: a live entry whose **Facet** names a facet must be in its **Values**, and an **Order** of "largest first" must match the number of entries under each value.

## 2026-12-27 (one more sound action)

**`burp` is a sound action** (branch `claude/project-thread-jrxoyv`), for a sound in strata-game's Potion Shop. Nothing breaking.

- `domains/sounds/wordlists/sound-actions.csv`, `domains/sounds/changelog.md`.

## 2026-12-27 (world-model physical facts and parts)

**Seeded `data/world/` physical facts, materials, colours, sizes, and parts** (branch `feat/seed-world-data`). Nothing breaking.

- **new** `data/world/physical.csv`: 1,392 physical world-fact rows exported by `strata-taxonomy` after importing this checkout, seeding the 23 materials (`category="material"`), canonical colourings, `sizes.txt` (`--create-missing`), and curated basic world facts (`--create-missing`).
- **new** `data/world/parts.csv`: 79 part links (with `joint` values where known).
- Round-trips cleanly (0-byte diff) through a fresh `taxonomy import` and `taxonomy world export`.

## 2026-12-25 (British pronunciations)

**British pronunciations for the terms and names held here** (branch `claude/pronunciations`). Nothing breaking.

- **new** `data/pronunciations/`: `pronunciations.csv` (text, meaning, IPA), `NOTICE.md`, `README.md`. Generated by strata-taxonomy from Britfone and misaki; words neither has are left out.

## 2026-12-25 (49 more picture words)

**49 more picture words from the key concepts** (branch `claude/picture-words-batch2`). Nothing breaking.

- `domains/learning/wordlists/picture-words.csv`: 225 to 274 words, `candidate`, `tier` from the key concept's level. `ipa` British, not teacher-checked. Left out as too generic or near-twins of a listed word: bird, shark, pigeon, bag, hand, mouth, jacket (coat). Squirrel and chipmunk, and trousers and shorts, are marked confusable. Bone stays beside tooth: they look nothing alike. Flashtap draws these from strata-etch.

## 2026-12-25 (33 more picture words)

**33 picture words from the key concepts** (branch `claude/picture-words-batch1`). Jonathan agreed to grow the list with things that already have a picture. Nothing breaking.

- `domains/learning/wordlists/picture-words.csv`: 192 to 225 words, `candidate`. `ipa` from `espeak-ng -v en-gb`, not teacher-checked. Generic words whose kinds are already listed (bird, shark beside fish) are left out.
- They have no sounds or curriculum sources in `learning-research` yet.

## 2026-12-25 (American words)

**American words and their British ones** (branch `claude/american-words`). Jonathan: handle American terms through more metadata, since learners need British English. Nothing breaking.

- **new** `domains/pictures/wordlists/american-words.csv`: 22 American words that pictures or word lists use, each with the British word. The names themselves are unchanged.
- `domains/pictures/scope.md`: says what the list is for.

## 2026-12-25 (do the new entries help, and are the meanings right)

**The new glossary fields did not help readers, and 31 word meanings are corrected** (branch `claude/project-thread-iesqfr`). Jonathan asked
what the master plan still needed and said yes to testing the new entries against the old (J40). Nothing breaking.

- **new** `domains/agents/rounds/old-vs-new/`: 151 cases, six models, 72 runs, with the pass rule written before the first. `results.md` has the outcome and its limits.
- `design/reuse.md`, `design/decisions.md`: the trial is judged; **J45, adopted** ("Stop, and merge both"): Category and Relations are added to no other domain. `design/spec.md` says so.
- **new** `data/meanings/check/`: 710 word and picture choices read again, blind, by an OpenAI and a Gemini model.
- `data/meanings/overrides.csv`: 31 words corrected (sink, board, tug, curl); `links.csv` and `meanings.csv` rebuilt. `README.md`: how often the rows are
  wrong. About 3 in 100 of the 2,413 words not read again may still be. **Corrects** the status, which said only Claude models had read them.
- `domains/agents/changelog.md`, `README.md`.

## 2026-12-24 (more key concepts)

**12 words the key concepts lacked** (branch `claude/project-thread-iesqfr`). A second list made the same evening for the same
request (#225, closed unmerged) had them and ours did not. The list is now 715 words. Nothing breaking.

- `domains/pictures/wordlists/key-concepts.csv`: bag, queen, prince, princess, son, daughter, driver, paint, net, wire, fire engine, police car.
  `stair`, one step, is now `stairs`. Left out: words that share a meaning with one already there (carpet and rug, bicycle and bike) and `bath`, whose main meaning is the washing.
- `data/meanings/readings.csv`: queen, prince and princess, in no word list before, read by one model only, so marked `third reader`.
  `links.csv`, `meanings.csv`: rebuilt.

## 2026-12-24 (key concepts)

**703 things a picture or model library should be able to show** (branch `claude/project-thread-iesqfr`). Jonathan asked for
strata-taxonomy to serve a list of key nouns and concepts that each app reads to check it has them. Nothing breaking.

- **new** `domains/pictures/wordlists/key-concepts.csv`: chosen by Claude from the words common in children's books and
  television, by whether they can be drawn; no person has checked it. Each has a group to filter by and a level, 1 being the most common.
- `tools/check_meanings.py`, `tools/test_meanings.py`: every key concept has a level, a group and a main meaning no other has.
- `domains/pictures/scope.md`: what the list is for. `domains/pictures/changelog.md`.

## 2026-12-24 (when an outside definition is the same)

**J44 adopted: what counts as the same, and how wide is too wide** (branch `claude/project-thread-iesqfr`). Jonathan chose
"Adopt it". Nothing breaking: the 44 agents terms were already settled this way.

- `design/reuse.md` §1: three rules, with examples. `design/decisions.md`: J44 moved to the decided table.
- `domains/agents/second-reading.md`: points at the rules instead of the proposal.

## 2026-12-24 (second reading of the agents terms)

**A second model read the 44 agents terms blind, and the 16 differences are settled** (branch
`claude/project-thread-iesqfr`). Jonathan approved the run. Nothing breaking.

- **new** `domains/agents/second-reading.md`: how far the two readers agreed, and the answer kept for each difference with its reason.
- `domains/agents/matches.sssom.tsv`, `glossary.md`, `changelog.md`: three terms rematched and three categories changed.
- `design/decisions.md`: **J44, proposed**: when an outside definition counts as the same, and how wide is too wide.
- `design/reuse.md`: says the second reading is done.
- Correction: the first pass matched `compaction` to a flag that does not say what a compaction is.
- Not done: the test of old against new entries (J40).

## 2026-12-24 (things the 3D models show)

**The names strata-threedee and strata-etch share** (branch `claude/project-thread-iesqfr`). Jonathan asked to put the word
lists first, so Etch, threedee and Flashtap can switch to them. Nothing breaking.

- `domains/pictures/concepts.csv`: 51 new things (`922`-`972`), from the 112 that threedee's first models show and no picture
  did: bench, table, fridge, bull, windmill and so on. They are things to draw as well as to model.
- **new** `domains/pictures/wordlists/other-names.csv`: 30 words for a picture that is called something else (sledge: `sled`,
  burger: `hamburger`, spanner: `wrench`). `tools/check_meanings.py` checks them, with a test.
- `data/meanings/`: a meaning for each of the 51 (two readers, the same choice on 49), and a new Wikidata snapshot.

## 2026-12-24 (meanings of words, pictures and places)

**Link the word lists, pictures and countries by meaning, and fix the glossary parent warnings** (branch
`claude/project-thread-iesqfr`). Jonathan asked for more of the data to be processed with subagents: fix taxonomy
issues, start linking the word lists (learning-research's included) and country data. Nothing breaking.

- **new** `data/meanings/`: a WordNet meaning for 3,543 words (from both lists here and learning-research's 5,000) and 794
  pictures, chosen by two readers and settled by a third; 420 places; 89 links from pictures to places and money.
- **new** `tools/build_meanings.py`, `tools/check_meanings.py`, `tools/test_meanings.py`; `.github/workflows/checks.yml` runs the last two.
- **new** `data/places/facts.csv`: currencies and official languages from CLDR, built by `tools/build_places.py` and
  checked by `tools/check_places.py`. The other place tables are unchanged by the rebuild.
- `domains/*/glossary.md`: 41 of the 42 T4 parent warnings are settled, with a few wrong or circular definitions fixed on
  the way; each domain's changelog lists them. Left: `agent`, whose wording is Jonathan's (J14).
- `README.md`, `design/reuse.md`, `design/places.md`, `domains/learning/wordlists/README.md`, `data/places/README.md` and two
  source folders point to the new tables.
- Not done: no person or other model family has checked the meanings. `digraph` also covers three-letter spellings in its
  scope, so "trigraph" needs its own entry.

## 2026-12-24 (country data)

**How to structure country data for flags and maps** (branch `claude/project-thread-3cb73d`). Jonathan asked for a way
to hold country data in taxonomies, first for Etch to draw flags and maps against, with relations and alternative names.

- **new** `design/places.md` (and J41-J43 in `design/decisions.md`): adopted the same day ("Agreed to all"). Etch is
  adding flags, so none are held here.
- **new** `data/places/` (tables, overrides, Wikidata snapshot, README), `tools/build_places.py`,
  `tools/check_places.py`, `tools/test_places.py`; `.github/workflows/checks.yml` runs them; `README.md` points to them.
- `sources/wikidata/README.md`: the queries used for places.
- **new** `sources/natural-earth/`, `sources/cldr/`, `sources/country-flags/`, `sources/flag-icons/`,
  `sources/mledoze-countries/`, and a "Country data" section in `sources.md`. No copies stored.
- Not checked: CIA World Factbook, GeoNames, ISO 3166 itself and Wikimedia Commons directly.

## 2026-12-24 (reuse first)

**Look for outside definitions before writing our own, tried on 44 agents terms** (branch `claude/project-thread-iesqfr`).
Jonathan agreed to three decisions: adopt, narrow or invent for every term; categories, typed relations and outside
matches in entries, on the agents kernel first; technical concepts before everyday words. Nothing breaking.

- **new** `design/reuse.md`: the rule, the match table, the categories, the relations and when to stop. `design/spec.md`
  (fields, T4, T5, T13-T15) and `design/decisions.md` (J38-J40) follow it.
- **new** `domains/agents/matches.sssom.tsv`, and `domains/agents/glossary.md`: details in `domains/agents/changelog.md`.
- **new** `tools/links.py`, `tools/check_ontology.py` (HermiT, a standard OWL reasoner), `tools/test_links.py`;
  `tools/check_domain.py` closes two gaps: a happening under a thing passed T5, and a parent named in a definition but
  not recorded passed T4. The second is a warning, and there are 42 across the domains.
- `domains/voice/`: `listening-test` corrected from thing to happening, a contradiction both new checks found.
- **new** 14 source folders and a section in `sources.md`, among them a test of Wikidata against WordNet on 108 of our
  everyday words. No copies stored.
- `.github/workflows/checks.yml`: installs `owlready2` 0.51 and runs the new checks.
- Not done: the second reader, and the test of old against new entries (J40).

## 2026-12-24 (dependency age)

**Third-party releases wait 48 hours before we take them** (branch `claude/project-thread-h713dv`)
Asked: drop the ask-first rule for version updates, and hold third-party releases for 48 hours, enforced in code.

- `.github/dependabot.yml`, `CLAUDE.md`, `site/.npmrc` (**new**): npm `min-release-age`, Dependabot `cooldown` and a new written rule.

## 2026-12-24

**30 more spelling words** (`spelling-words-thin-groups`). Details in `domains/learning/changelog.md`.

## 2026-12-23

**Pictures: a `container` variant facet, so milk is one concept (branch `claude/milk-container`).** Details in `domains/pictures/changelog.md`.

**Pictures: `facets` in `concepts.csv` lists the values wanted for each concept (branch `claude/variant-values`).** Details in `domains/pictures/changelog.md`.

**Pictures: variant facets (branch `claude/picture-variants`).** Two pictures of one thing are one concept, and eight facets such as orientation tell them apart; details in `domains/pictures/changelog.md`. Nothing breaking.

## 2026-12-22

**Word lists are British English** (`claude/project-thread-kqgl36`): Jonathan warned about non-English spellings. `domains/learning/wordlists/README.md` now states the rule.

**Spelling word list (branch `claude/project-thread-kqgl36`).** Jonathan asked for word lists for new Flashtap rounds to live here. Nothing breaking.
- **new** `domains/learning/wordlists/spelling-words.csv`; `domains/learning/wordlists/README.md` and `domains/learning/changelog.md` updated.

## 2026-12-21 (term intake)

**Term intake (branch `claude/intake-2026-12-21`).** Jonathan asked for new issues and candidates. Eight new requests: six agents (#195-#198 from the authoring-pragmatism pass, #203 and #204 from the weekly research pass) and two learning (#207, #208 from the MEP diagram batch). Nothing breaking.
- `domains/agents/`: `artifact`, `artifact-revision`, `artifact-starter`, `acceptance-policy`, `kill-switch`, `effort-level` as candidates.
- `domains/learning/`: `quadrilateral`, `pentagon` as candidates; name test of the eight 2026-12-20 template terms (no relabel).

## 2026-12-21

**Phase 5C: reconciled 17 missing early-learning pictures, registered prefixed maps, and populated UK IPA/syllables (branch `claude/pictures-missing-17-and-maps`).** Nothing breaking.
- `domains/pictures/`: appended rows `903`-`919` (11 coloured shapes, `keycap 10`, `tooth`, `thumbs up`, `woman`, `man`, `boy`, `subject_group=unsorted` per S6) and rows `920`-`921` (`map:uk` with alias `map:uk-countries`, `map:world` with alias `map:world-continents`, `subject_group=place`) to `concepts.csv` (902 -> 921 rows); updated `facets.md`, `scope.md` and `changelog.md`.
- `domains/learning/wordlists/`: populated UK lexical `ipa` and `syllables` for all 192 rows of `picture-words.csv` (cross-checked with `espeak-ng -v en-gb --ipa` and manual RP/SSB citation corrections); updated `README.md` (192/192 heading parity with `domains/pictures/concepts.csv`) and `domains/learning/changelog.md`.

**Retired `domains/flashtap-words/` (branch `claude/retire-flashtap-words`).** Breaking: removed `domains/flashtap-words/` (from PR #199), superseded by `domains/learning/wordlists/picture-words.csv` (from PR #202).
- `domains/flashtap-words/`: removed `scope.md`, `facets.md`, `glossary.md`, `requests.md`, `changelog.md` and `seed.py` (no open `requests.md` rows or `term-request` issues).
- `README.md`: removed the `domains/flashtap-words/` bullet from `## Domains`.
- `domains/learning/wordlists/README.md`, `domains/learning/scope.md`, `domains/learning/changelog.md`: updated wording to describe `domains/flashtap-words/` as retired.

## 2026-12-20

**Learning architecture phase 1: template concepts, product-neutral word lists, and Etch diagram/map terms (branch `claude/learning-architecture-phase1`).** Nothing breaking.
- `domains/learning/`: added 8 `candidate` terms (`item-generator`, `template-revision`, `template-input`, `word-list`, `scaffolding-stage`, `template-role`, `template-overlay`, `parametric-manipulative`), clarified `item-template` scope, added `wordlists/README.md` + `wordlists/picture-words.csv` (192 words, product-neutral word list under learning), updated `scope.md` and `map.md`.
- `domains/pictures/`: documented prefixed `map:`/`diagram:` complex specs in `scope.md`, appended `candidate` terms `picture-spec` and `picture-region` in `glossary.md`, added `learning` `relatedMatch` links in `map.md`.

**New domain `flashtap-words` (branch `claude/flashtap-words`).** Jonathan asked for Flashtap's word list to live here, with disputes going through the term-request process (plan: flashtap `docs/words-taxonomy.md`, PR 221). Words only; pictures get their own repo later; `level` stays in Flashtap for now, `source` is kept.
- `domains/flashtap-words/`: `scope.md`, `facets.md` (one facet, `category`, 10 values), `glossary.md` (192 words seeded by `seed.py` from `packs/words.toml`, all `approved`), `requests.md`, `changelog.md`. Overlapping aliases are a red flag (Jonathan): confusable pairs (boat/ship, rat/mouse) are `Related` both ways with the differentiator in the Scope; real aliases (peanut, chilli, rooster) are `Aliases`.
**Pictures domain stage 2, rounds 1 and 2 (branch `pictures-first-round`).** Sixteen subject groups replace flashtap's five (round 1: eleven, kappa 0.94 with three families; round 2 split two of them at Jonathan's request, kappa 0.90 with two families), `domains/pictures/concepts.csv` holds all 902 concepts with headings, and 24 multi-sense names are recorded; details in `domains/pictures/changelog.md`. `tools/check_round.py` now accepts `Unsorted` as an answer. Nothing breaking: all entries are `candidate`.

**New domain `pictures` for the Etch app (branch `claude/project-thread-88mw7a`).** Jonathan chose to start a pictures domain (strata-etch design Q4), seeded from flashtap's words. Nothing breaking.
- `domains/pictures/` **new**: `scope.md`, `facets.md` (one proposed facet, `subject-group`), `glossary.md` (16 `candidate` terms: the design's five words, the catalogue's five subject groups, six concepts with more than one sense), `requests.md`, `changelog.md`. `tools/check_domain.py` is clean; no rounds have been run.
- `.github/ISSUE_TEMPLATE/term-request.yml`: `pictures` added to the domain options.
- `README.md`: the domain is listed.

## 2026-12-18

**Term intake and Pages update (branch `claude/project-thread-onpy67`).** Jonathan asked for any issues and candidates, and for the Pages site to be updated. One new agents request (#193, from the dreaming pass); no other open issues besides a dependency bump. Nothing breaking.
- `domains/agents/glossary.md`, `requests.md`, `changelog.md`: `sleep-time-compute` candidate.

## 2026-12-16

**Term intake (branch `claude/project-thread-axmqxw`).** Jonathan asked for any more issues. Two new agents requests from strata-models (#189, #190); no other open issues in the project repos besides dependency bumps and existing PRs. Nothing breaking.
- `domains/agents/glossary.md`, `requests.md`, `backlog.md`, `changelog.md`: `model-capability` candidate; role need to backlog.

## 2026-12-14

**Weekly term intake (branch `claude/project-thread-ghgo9x`).** Five new requests answered: learning #172-#174 as candidates, agents #176-#177 as backlog. Nothing breaking.
- `domains/learning/glossary.md`, `requests.md`, `changelog.md`: three new candidates (`onset`, `schwa`, `minimal-pair`), J8 item 14.
- `domains/agents/requests.md`, `backlog.md`, `changelog.md`: two backlog rows for tool use.

## 2026-12-12

Learning, primary maths. No breaking changes.
- Added candidates `digit-sum` and `digit-product` for Year 4 number puzzles.
- Added candidates `prime-number` and `statistical-range` from Year 4 exercises. Their near misses distinguish prime factors and the median.
- Added candidates `debt` and `net-balance` for MEP cash and debt exercises. The amount owed and the signed result have separate definitions.
- `glossary.md` added 97 further candidates for the MEP review. The 73 skill proposals include geometric volume, lateral direction, equal grouping and pair of brackets. Another 24 entries cover lesson headings and reusable exercise families. All await independent review.
- `glossary.md` added candidates `factor`, `multiple`, `fraction`, `negative-number`, `median`, `number-sequence`, `expanded-form` and `ten-frame`. The first five came directly from the MEP exercise review in learning-research.
- `requests.md` recorded candidates for #167, #168 and #170. Reused `line-of-symmetry` for #169. Phonics requests remain open.

## 2026-12-08

**Weekly term intake, fifth batch (branch `claude/term-intake-2026-12-08d`).** Five more learning requests (#161-#165), found by the widened intake although unlabelled. All `candidate`; `loop` over "repetition" (J8 item 11). Nothing breaking.
- `domains/learning/glossary.md`, `requests.md`, `changelog.md`.

**Intake finds requests that skip the form's label and title; ten more learning requests answered (branch `claude/term-intake-2026-12-08c`).** Jonathan asked to update the tool to catch requests like #146-#149, and the new ones (#151-#160, titled "Term request: <word> (learning)" with no label).
- `tools/term.py`: an issue now counts as a request with the `term-request` label, a title `[term] <domain>: <word>`, `Term request: <word> (<domain>)`, `Term request: <domain>: <word>` or `Term request: <word>`, or a body with the form's Domain and Word sections; domain and word are read from any of those titles. Intake prints a note for each request not in the form's shape. Help text updated.
- `tools/test_tools.py`: **new** `IntakeTests` (title forms; a request found by its sections alone; a non-request left out).
- `design/growth.md`: loop step 4 says what counts as a request.
- `domains/learning/glossary.md`, `requests.md`, `changelog.md`: #151-#160 answered, 17 new candidates (bundled words split into one term per concept).

**Weekly term intake, third batch (branch `claude/term-intake-2026-12-08c`).** Jonathan pointed at four more learning requests (#146-#149: rime, pulse, pitch, dynamics). They had no label and no `[term]` title, so intake missed them until both were added. All `candidate`; nothing breaking.
- `domains/learning/glossary.md`, `requests.md`, `changelog.md`: four new candidates, `rhyme`'s scope names `rime`, J8 item 9.

**Weekly term intake, second batch (branch `claude/term-intake-2026-12-08b`).** After #107 merged, learning-research filed 37 more requests (#108-#144), the terms of art its skill graph uses; Jonathan asked for them to be taken on. All answered `candidate`; nothing breaking.
- `domains/learning/glossary.md`: **new** "Subject terms of art" section, 39 candidates (the 37 plus `phonics` and `grapheme-phoneme-correspondence`, already named by approved entries with no entry). `antonym` over "opposite"; J8 items 6-8 for veto.
- `domains/learning/requests.md`, `domains/learning/changelog.md`: outcomes and operations.

**Weekly term intake (branch `claude/term-intake-2026-12-08`).** The scheduled run at 08:43 found nothing open; Jonathan asked to look again after learning-research's graph audit filed #105 and #106 at 13:30. No requests were listed for filing in the newest prompts (2026-12-07) or ux-research (2026-12-03) changelog entries. Nothing newly meets J28 for promotion here; the agents candidates of 2026-12-02 are used in `jburnhams/agent-design`, which this session cannot read.
- `domains/learning/glossary.md`: **new** candidate `skill-graph` (#105). `parameter-dimension` redefined with a rule of thumb for splitting a skill (#106); a narrowing, so **breaking**, for Jonathan's veto.
- `domains/learning/requests.md`, `domains/learning/changelog.md`: outcomes and operations.

## 2026-12-07

**Term intake for agent-design's judge design (branch `claude/project-thread-e0zn1l`).** Jonathan asked to run the taxonomy process on the additions in agent-design #26 (second models that judge) and in particular on completion gate. Three requests were filed (#101-#103) and answered.
- `domains/agents/glossary.md`: `completion-gate` gains the alias "completion check" and a scope sentence (a gate here is a code check, never a wait for a person); non-breaking, label unchanged.
- `domains/agents/backlog.md`: two open verification rows, acceptance criteria (#102) and grader validation (#103).
- `domains/agents/requests.md`, `domains/agents/changelog.md`: outcomes and operations. For Jonathan: agent-design's 2026-10-23 "completion checks" decision row now disagrees with the glossary's prose word; its wording is yours to settle.

## 2026-12-03

**The prompts domain is now `agents` (branch `claude/project-thread-vtwsas`).** Jonathan: "prompts should now be called agents" (J37), after the design (Keel, Forge, Lens) moved from `jburnhams/prompts` to `jburnhams/agent-design`; the domain covers both repos.

- `domains/prompts/` → `domains/agents/` (git move; titles, scope context and the glossary's opening lines updated; term IDs, labels and definitions unchanged). Domain changelog: the rename, marked breaking for clients that read the old path.
- `tools/term.py`: the old name `prompts` still works for `lookup`, `changes` and issue intake, and says the new name; **new** `audit DOMAIN PATH...` lists aliases and deprecated labels used in a repo's prose (code, links, blockquotes skipped), with the heading word to write. Run on agent-design: fixes in its own PR.
- `README.md`, `design/spec.md`, `design/growth.md`, `design/decisions.md` (J37; J36 was taken by M10 on main), the issue form's domain list (adds `visual`, which was missing), `domains/taxonomies/glossary.md` example links, and the scope and map files of `voice`, `visual`, `recommending`, `learning` and `ux` (`prompts:` IDs are now `agents:`). History (old changelog lines, round files, filed requests) keeps the old name.

**Taxonomy process: check a round's report against its evidence (branch `learning-stage3d-evidence-and-process`).** Proposed as M10 (◆ J36, awaiting Jonathan) after reviews of #77, #78, #88 and #89 found reports saying more than their files showed. New: `tools/run_rater.py` (M6 isolation and a run record per rater), `tools/check_round.py` (a round's `round.json` checked for run records, claims against counts, copied wording, scored name tests with a disposition, and revised terms), `tools/test_tools.py`, and a `Checks` workflow that runs the domain checks, the tool tests and every manifest on each pull request. The learning stage 3d round is the first with a manifest, and its name test is corrected from 6/6 to 4/6. See `design/method-v1.1.md` M10 and `domains/learning/changelog.md`.

**Learning stage 3d adopted after round 1 (branch `learning-stage3d-progression-bands`).** Added `progression-band` (cross-subject subdivision inside a `progression-level`) and `pacing-gate` (runtime cross-subject unlock rule), and disambiguated `progression-level` (removed colliding `ability band` alias); passed T9 (**6/6 = 100%** across Gemini & Claude including revised `progression level` per M8) and supplementary 25-item 2-family 5-way disambiguation check in `rounds/stage3d-round-1` via `tools/kappa.py` (**25/25 = 100%, Cohen's κ = 1.00**) -> 173 approved terms total. See `domains/learning/changelog.md`.

## 2026-12-02

**Term intake for agent-design's requests (branch `claude/term-intake-2026-12-02`).** Jonathan pointed at six new `prompts` requests (#81-#86) from agent-design, the new public home of the Keel design. Nothing breaking.
- `domains/prompts/glossary.md`: **new** `candidate` entries `attendance` (#81), `harness-richness` (#82) and `elicitation-responder` (#85, the asker's "responder" an alias); J8 item 11 for veto.
- `domains/prompts/backlog.md`: three open tool-use rows: idempotent tool (#86), task handle (#84), MCP elicitation (#83).
- `domains/prompts/requests.md`, `domains/prompts/changelog.md`: outcomes and operations.

**Learning stage 3b & 3c Codex hardening (branch `learning-stage3bc-codex-hardening`).** Addressed all Codex P2 findings from `#77` and `#78`: expanded Stage 3b to 32 independently shuffled items (`>=5` per value, 3-family Fleiss' κ = 1.00), sharpened `encode-compose` vs `construct-manipulate` symbolic-tile precedence, and expanded Stage 3c to 60 independently shuffled items (5 per value, 3-family Fleiss' κ = 1.00, T9 36/36 = 100%). See `domains/learning/changelog.md`.

**British spelling for the who-is-speaking terms (branch `claude/term-intake-2026-12-01`).** Jonathan asked for British spellings when reviewing the intake PR: `diarization` becomes `diarisation` (label and ID; it was never on `main`). See `domains/voice/changelog.md`.

**Learning stage 3c adopted after round 1 (branch `learning-stage3c-interaction-mechanic`).** Added the 12-value `interaction-mechanic` facet (`select-match`, `sort-classify`, `sequence-order`, `construct-manipulate`, `adjust-instrument`, `trace-draw`, `encode-compose`, `speak-recite`, `dialogue-roleplay`, `embodied-movement`, `spatial-explore`, `real-world-task`); validated across 36 unseen zero-leakage items in `rounds/stage3c-round-1` via `tools/kappa.py` (**36/36 = 100%, Cohen's κ = 1.00** across Claude & Gemini; T9 **24/24 = 100%**) -> 171 approved terms total. See `domains/learning/changelog.md`.

**Learning stage 3b adopted after round 1 (branch `learning-stage3b-exercise-facets`).** Added 3 exercise delivery & interaction facets (`feedback-style`, `social-mode`, `learning-setting`; 14 terms); validated across 30 unseen zero-leakage items in `rounds/stage3b-round-1` via `tools/kappa.py` (**100% unanimous, Fleiss' κ = 1.00** on all 3 facets across Claude, OpenAI `gpt-6.2-sol`, and Gemini; T9 **28/28 = 100%**) -> 159 approved terms total. See `domains/learning/changelog.md`.

**Learning stage 3 adopted after round 1 (branch `learning-stage3-exercises`).** Added the exercise-layer vocabulary (`exercise`, `exercise-variant`, `platform-capability`, `exercise-implementation`) plus two 6-value facets (`pedagogical-purpose` and `scoring-mode`); validated across 30 unseen zero-leakage items in `rounds/stage3-round-1` (5 per value on both facets, scored via `tools/kappa.py`: **100% unanimous, Fleiss' κ = 1.00** on both facets across Claude, OpenAI `gpt-6.2-sol`, and Gemini; T9 **16/16 = 100%**) -> 145 approved terms total. See `domains/learning/changelog.md`.

**Learning stage 2e adopted after round 1 (branch `learning-stage2e-optional-tracks-and-domains`).** Added `optional-track` as a 6th value on `inclusion-role` (revalidated across 30 unseen zero-leakage held-out items in `rounds/stage2e-round-1`, 5 per value per J34/M9: **100% unanimous, Fleiss' κ = 1.00** across Claude, OpenAI `gpt-6.2-sol`, and Gemini) plus 5 broader whole-child learning domain terms (`psed`, `religious-education`, `additional-language`, `drama`, `practical-life`; T9 **6/6 = 100%**) -> 129 approved terms total. See `domains/learning/changelog.md`.

**Learning stage 2d adopted after round 1 (branch `learning-stage2d-foundation-subjects`).** Extended the `subject` facet from 5 to 12 values with England's 7 KS1 foundation subjects (`computing`, `geography`, `history`, `music`, `art`, `design-technology`, `physical-education`); revalidated across 50 unseen held-out items in `rounds/stage2d-round-1` (5 per new value per J34/M9: **100% unanimous, Fleiss' κ = 1.00** across Claude, OpenAI `gpt-6.2-sol`, and Gemini; T9 **7/7 = 100%**) -> 123 approved terms total. See `domains/learning/changelog.md`.

**Learning stage 2c adopted after round 1 (branch `learning-stage2c-independent-curriculum`).** Added `independent-curriculum` as a 5th value on `framework-role` (revalidated across 30 fresh held-out items in `rounds/stage2c-round-1`: 100% unanimous, Fleiss' κ = 1.00 across Claude, OpenAI `gpt-6.2-sol`, and Gemini) plus 4 approved curriculum/literacy terms (`parameter-scope` relabelled to `objective parameter bound`, `everyday-conflict` relabelled to `everyday meaning clash`, `phoneme-manipulation`, `morphology`; T9 5/5 after retests) -> 116 approved terms total. See `domains/learning/changelog.md`.

## 2026-12-01

**Weekly term intake (branch `claude/term-intake-2026-12-01`).** The scheduled Tuesday intake. Five open requests, all `voice`, from voice-research's who-is-speaking pass; no unfiled "Term requests" lists in the newest prompts or ux-research changelog entries. Nothing breaking.
- `domains/voice/glossary.md`: **new** `candidate` entries `diarization` (#58), `speaker-identification` (#59), `enrolment` (#60) and `active-speaker-detection` (#61) in a new who-is-speaking group; `speaker-verifier` clarified (widened, non-breaking) for its use in diarization and identification (#62); J8 item 12 (spellings "diarization", "enrolment") for veto.
- `domains/voice/facets.md`: the pass's two docs on the `area` Unsorted list; no value fits recognising who is speaking, so scope and a value wait for Jonathan and a round.
- `domains/voice/map.md`: links to `visual:recognition`, `visual:embedding`, `visual:identity-record`.
- `domains/voice/requests.md`, `domains/voice/changelog.md`: outcomes and operations.
- Promotion (J28): `speaker-verifier`, `intensity-ladder` (voice) and `content-bound-approval`, `model-prompt`, `retrieval` (prompts) pass T1-T6 and are used in two or more docs; ready for a name test on omarchy, not approved here. `parallel-set` is in one doc under its label.

**Learning stage 2b adopted after rounds 1–2 (branch `curriculum-stage-2b`).** Promoted 4 curriculum & mapping facets (`cognitive-demand`, `alignment`, `applied-theme`, `framework-role`; 22 values) + `sub-skill` and `schooling-year` to `approved` (111 approved terms total; Fleiss' κ 1.00 on `cognitive-demand`/`applied-theme`/`framework-role` in round 1, Fleiss' κ 0.97 on revised `alignment` in round 2, T9 92% / 22 of 24). See `domains/learning/changelog.md`.

**Learning stage 2: add `sub-skill` and `schooling-year` (`candidate`, branch `curriculum-stage-2-subskill`).** Deepens the curriculum hierarchy to support objective cross-country diffing and lesson-level Flashtap gap analysis. See `domains/learning/changelog.md`.

**Learning stage 2 (curriculum) adopted after round 1 (branch `curriculum-stage-2`).** Added 4 curriculum facets (`inclusion-role`, `knowledge-form`, `relation`, `teachability`) and 33 terms (87 approved total), ran 3-family J23 agreement (Fleiss' κ 0.82–1.00, 0 Unsorted) and T9 name test (94%, `curriculum leaf` relabelled to `node note`). See `domains/learning/changelog.md`.

## 2026-11-30

**Recommending stage 1 adopted (branch `claude/project-thread-118554`).** Jonathan chose to adopt; all 61 terms are approved and the scope is in use. See `domains/recommending/changelog.md`.

**Recommending: Codex judges pass 2 and round 4 answers (branch `claude/project-thread-118554`).** The usage limit had cleared; both OpenAI files added. See `domains/recommending/changelog.md`.

**Recommending round 4 scored (branch `claude/project-thread-118554`).** `small-study` is filled; stage 1 meets J23, T9 and M3 and is ready for Jonathan to adopt. See `domains/recommending/changelog.md`.

**Recommending judges pass 2 and round 4 run (branch `claude/project-thread-118554`).** Claude and Gemini only; Codex is at its usage limit until 2026-12-03. Not yet scored. See `domains/recommending/changelog.md`.

**Recommending round 3 scored (branch `claude/project-thread-118554`).** `records` is filled; `small-study` is one short, so four revised probes go to round 4. See `domains/recommending/changelog.md`.

**Recommending probe judges and round 3 run (branch `claude/project-thread-118554`).** Same three raters as round 2 judged the 16 drafts and sorted the 24 probe items; not yet scored. See `domains/recommending/changelog.md`.

**Recommending probe round 3 kit (branch `claude/project-thread-118554`).** Quoted and written probes for `records` and `small-study`. See `domains/recommending/changelog.md`.

**Recommending round 2 scored (branch `claude/project-thread-118554`).** J23 passes again on held-out items, and T9 passes at 89%; three relabels are reverted; `records` and `small-study` still need probes. See `domains/recommending/changelog.md`.

**Recommending round 2 run and scored (branch `claude/project-thread-118554`).** Same three raters as round 1 on the held-out items; J23 passes (Fleiss' κ area 0.89, use 0.76, evidence 0.81); name test run, not scored. See `domains/recommending/changelog.md`.

**Start the `visual` domain (branch `claude/project-thread-8papnr`).** Jonathan asked for a taxonomy for the new
visual-research repo by this repo's process, bearing in mind it will grow from faces to photo restoration, video
generation and more.
- `domains/visual/` **new**: scope, requests, changelog, `sample.py`, items, samples, harvest and facet options
  (steps 0 to 4); details in [its changelog](./domains/visual/changelog.md).
- `README.md`: `visual` added to Domains.
- Then: Jonathan chose facet set A; step 5 test and 53 glossary candidates (steps 5 and 6).

**Label audit: paired name test and renames (branch `claude/project-thread-lu5483`).** Jonathan chose to name-test group A and apply the winners. Three readers (Claude, GPT-6.2-Astra, Gemini 3.8 Flash) guessed each old and new label blind. Five win and are renamed; "envelope" stays, because readers took "context envelope" for the whole context.

- `design/label-audit-name-test/` **new**: the kit (`prompt-old.md`, `prompt-new.md`, `prompt-choice.md`, `README.md` with the rule) and `results.md`.
- `domains/ux/glossary.md`, `facets.md`, `changelog.md`: `mode` → "screen mode", `code` → "source check", `treatment` → "decoration level", `wave` → "tell wave"; old labels as aliases; `Breaking:` line.
- `domains/voice/glossary.md`, `changelog.md`: `preference` → "preference training"; `Breaking:` line.
- `design/label-audit-2026-11-30.md`: status updated.

**Label audit against J35 (branch `claude/project-thread-lu5483`).** Jonathan asked for every taxonomy to be checked for labels that, like "pin", were chosen because docs use them though they are clear only in context. `design/label-audit-2026-11-30.md` **new**: of 452 labels, 9 relabels recommended (prompts `envelope`; ux `mode`, `direction`, `code`; voice `preference`; recommending `values`, `records`, measurement slice, evidence weight), 14 for a second look in the next name tests, the rest kept with reasons. Nothing renamed yet; Jonathan picks. `README.md` links it. Corrected the same day after review: the two recommending relabels back to field terms ("uniform random slice", "confidence weight") had already failed the round-1 name test, so they stay; `values` and `records` passed it and move to the second-look list; ux `treatment` and `wave`, kept on warrant after the ux name test got them wrong, join the recommended relabels (now 6), with a paired name test before any is applied.

**Recommending round 1 results (branch `claude/project-thread-118554`).** J23 passes; the name test is at 75%, so 15 labels are relabelled; the evidence and use rules are fixed. See `domains/recommending/changelog.md`.

**Recommending round 1 scored (branch `claude/project-thread-118554`).** Third rater Gemini 3.8 Flash through strata-models (Antigravity out of quota, Mistral on NIM failed); J23 passes on all three facets. See `domains/recommending/changelog.md`.

**Term intake: three prompts requests answered (branch `claude/project-thread-lu5483`).** Jonathan asked to see the new requests; `term.py intake --write` found three open `term-request` issues from the prompts weekly pass (#49-#51). `content-bound-approval` added as a `candidate` in the control area (Jonathan chose that label over the asker's "pin", now an alias); shadow mode and workflow script answered `backlog`, since their areas have no stage. PR #41 (the voice intake) was already merged.

- `domains/prompts/requests.md`: `issue-49` to `issue-51` logged and answered.
- `domains/prompts/glossary.md`: `content-bound-approval` **new** (candidate); J8 item 10 records Jonathan's label choice.
- `domains/prompts/backlog.md`: two open rows (shadow mode, workflow script).
- `domains/prompts/changelog.md`: the operations.
- `design/spec.md` N2, `design/growth.md` R3, `design/decisions.md` J35 **new**: Jonathan's rule that warrant does not outrank clarity; an ambiguous frequent word loses to a clear established term and becomes an alias. Prompted by the "pin" label.
- `tools/term.py`: `intake` drops a `---` comment footer from an issue field, which had run into the **Asked** field of all three records.

**Recommending: set A chosen, first glossary (branch `claude/project-thread-118554`).** 61 `candidate` entries and first mappings. See `domains/recommending/changelog.md`.

**Learning stage 1 adopted (branch `claude/project-thread-s4pqve`).** Jonathan chose to adopt; 54 terms `approved`, scope `in use`, and learning-research's instructions point at the glossary. See `domains/learning/changelog.md`.

## 2026-11-29

**Learning probe round 4 scored (branch `claude/project-thread-s4pqve`).** All 26 shortlisted written probes land where they were written, so every stage-1 value now has at least five items. Adoption is next. See `domains/learning/changelog.md`.

**Recommending: samples drawn, facet options (branch `claude/project-thread-118554`).** `domains/recommending/sample.py` and `facets.md` **new** (sets A, B, C; A recommended). See `domains/recommending/changelog.md`.

**Start the recommending domain (branch `claude/project-thread-118554`).** Jonathan asked for recommending-research to use this process. `domains/recommending/` **new**: `scope.md` (steps 0-1, three stages, 13 competency questions), `harvest.md` (first pass over the framework document: 10 synonym sets, 11 homonyms), and placeholder `glossary.md`, `requests.md`, `map.md`, `changelog.md`. `README.md` lists the domain. `.github/ISSUE_TEMPLATE/term-request.yml`: `learning` and `recommending` added to the domain list (`learning` was missing).

**Learning round 3 scored, written probe drafts (branch `claude/project-thread-s4pqve`).** The quoted items fill science, oral language and older pupils; 30 written drafts go to three judges for practice, engagement, compliance and adult. See `domains/learning/changelog.md`.

**Learning probe round kit (branch `claude/project-thread-s4pqve`).** 37 quoted items from learning-research's later-key-stage sources, for the seven thin values. See `domains/learning/changelog.md`.

**Learning round 2 scored (branch `claude/project-thread-s4pqve`).** J23 passes on all four facets again, and T9 is at 94%. Seven thin values go to probe items next. See `domains/learning/changelog.md`.

**Learning round 1 scored, round 2 kit (branch `claude/project-thread-s4pqve`).** Round 1 passes J23 on all four facets and T9 at 90%. Five values are relabelled and three T10 terms added. See `domains/learning/changelog.md`.

**Learning round 1 kit (branch `claude/project-thread-s4pqve`).** `domains/learning/rounds/round-1/` **new**: 45 items, three shuffled rater prompts and the 51-label name test; Jonathan confirmed item text may be public, as for voice. See `domains/learning/changelog.md`.

**Term intake: three voice requests answered (branch `claude/project-thread-45zxvv`)**. Jonathan asked to see the new requests; `term.py intake --write` found three open `term-request` issues from the voice-research taxonomy pass, all `new`, all answered `candidate`.

- `domains/voice/requests.md`: `issue-37`, `issue-38`, `issue-39` logged and answered.
- `domains/voice/glossary.md`: **new** entries `speaker-verifier`, `parallel-set`, `intensity-ladder`; `speaker-similarity`, `speaker-encoder` and `reward` point to `speaker-verifier`; status counts.
- `domains/voice/changelog.md`: the operations.

**Learning domain started (branch `claude/project-thread-s4pqve`)**. Jonathan asked for a taxonomy for the new learning-research repo, built by this process.

- `domains/learning/` **new**: `scope.md`, `sample.py`, `items-all.csv`, `samples.md`, `harvest.md`, `facets.md` (set A chosen by Jonathan), `glossary.md` (51 candidates), and skeleton `glossary.md`, `requests.md`, `map.md`, `changelog.md`; details in its changelog.
- `README.md`: the domain listed.

**Voice taxonomy and method: Jonathan's interview answers (branch `claude/project-thread-h8atpn`)**. Jonathan asked to be interviewed on the open questions and answered four cards.

- `domains/voice/glossary.md`: `coaching` merged into `style-instruction`, relabelled "delivery direction" (`coaching` deprecated, kept for lookup); "identification test" renamed "style identification test"; uses updated.
- `domains/voice/facets.md`, `make_stage_prompts.py`: `origin` counts his choices on generated outputs as `real-data`; `gp03` answered.
- `domains/voice/map.md`, `scope.md`: the new label.
- `design/method-v1.1.md`, `design/decisions.md`: M9 now uses three judges, Claude included, and a draft needs two of three; J34 adopted.
- `domains/voice/changelog.md`: the operations, with a Breaking line for the merge.

**Voice taxonomy: `jonathan` covered by probes; M9 asks for more near misses (branch `claude/project-thread-h8atpn`, PR #35)**.

- `domains/voice/stage-2/rounds/round-5/results.md`: **new**.
- `domains/voice/facets.md`: `judge` agreement line names the probe rounds.
- `design/method-v1.1.md`: M9 step 2 asks for half the drafts to be near misses, after only 1 of 5 survived the judges in its first use.
- `domains/voice/changelog.md`: the operation.

**Voice taxonomy: written probe round 4 and a second batch (branch `claude/project-thread-h8atpn`, PR #35)**.

- `domains/voice/stage-2/rounds/round-4/results.md`: **new**.
- `domains/voice/stage-2/probes/drafts-2.csv`, `judge-prompt-3.md`, `domains/voice/stage-2/rounds/round-5/`: **new**.
- `domains/voice/changelog.md`: the operations.

**Voice taxonomy: probe drafts revised after the judges (branch `claude/project-thread-h8atpn`, PR #35)**.

- `domains/voice/stage-2/probes/`: `shortlist.md`, `revised.csv` and `judge-prompt-2.md` (**new**).
- `domains/voice/stage-2/rounds/round-4/`: **new** rater kit on the revised drafts.
- `domains/voice/changelog.md`: the operations.

**Voice taxonomy: results of the quoted probe rounds (branch `claude/project-thread-h8atpn`, PR #35)**.

- `domains/voice/stage-2/rounds/round-3/results.md`, `stage-3/rounds/round-4/results.md`: **new**.
- `domains/voice/facets.md`: `gp03` to `origin`'s Unsorted line.
- `domains/voice/changelog.md`: the operations.

**Voice taxonomy: written probes for `jonathan` (branch `claude/project-thread-h8atpn`, PR #35)**. The quoted probes left `jonathan` at 2 in-area items, so drafts are written and sent to two judges, as M9 says.

- `domains/voice/stage-2/probes/`: **new** drafts, judge prompt and README.
- `domains/voice/changelog.md`: the operation.

**Voice taxonomy: probe items for `mixed-data` (branch `claude/project-thread-h8atpn`, PR #35)**. M9 applied to stage 3's thin value.

- `domains/voice/stage-3/rounds/round-4/`: **new** kit, 9 quoted items.
- `domains/voice/changelog.md`: the operation.

**Method: probe items for thin values (M9, J34) (branch `claude/project-thread-h8atpn`, PR #35)**. Jonathan asked that writing probe items be standard wherever a value is untested, with several LLM judges to refine and shortlist them.

- `design/method-v1.1.md`: **new** M9. Values with fewer than five test items get probes: quoted from outside the population first, then written (a third near misses), scored by two judges from other families without seeing the facets, and rated as an indicative probe round.
- `design/decisions.md`: J34.

**Voice taxonomy: probe items for the evaluation stage (branch `claude/project-thread-h8atpn`, PR #35)**. Jonathan chose to test the `jonathan` judge value with probe items before accepting stage 2.

- `domains/voice/stage-2/rounds/round-3/`: **new** kit, 12 items quoted from the design docs.
- `domains/voice/changelog.md`: the operation.

## 2026-11-28

**Voice taxonomy: stage 3 round 3 passes (branch `claude/project-thread-h8atpn`, PR #35)**. The third round, on 40 fresh items, passes on both facets after the second `origin` revision.

- `domains/voice/stage-3/rounds/round-3/results.md`: **new**.
- `domains/voice/facets.md`, `changelog.md`: agreement lines and the operation.

**Voice taxonomy: round 2 of stages 2 and 3, and a stage-3 round 3 (branch `claude/project-thread-h8atpn`, PR #35)**. Round 2 ran on omarchy. Evaluation passes again; generation's `origin` misses the pair threshold by 0.01 and goes to a third round on fresh items.

- `domains/voice/stage-2/rounds/round-2/results.md`, `stage-3/rounds/round-2/results.md`: **new**.
- `domains/voice/facets.md`, `glossary.md`, `make_stage_prompts.py`: agreement lines; one more `origin` rule (model and architecture papers, captions, rewards).
- `domains/voice/sample_area.py`, `stage-3/items.csv`, `stage-3/samples.md`: a fresh set of 40 by the same seeded draw; earlier sets unchanged.
- `domains/voice/stage-3/rounds/round-3/`: **new** kit.
- `domains/voice/changelog.md`: the operations.

**Voice taxonomy: round 1 of stages 2 and 3, and round-2 kits (branch `claude/project-thread-h8atpn`, PR #35)**. Round 1 ran on omarchy for both stages. Evaluation passes on every facet but has only 24 in-area items, so it needs a second round; generation's `origin` fails and is redefined.

- `domains/voice/stage-2/rounds/round-1/results.md`, `name-test/results.md`, and the same for `stage-3`: **new**. Scores, disagreements and name-test outcomes.
- `domains/voice/facets.md`: agreement lines for `component`, `judge`, `reference`, `method` and `origin`; the `origin` principle and values now judge the method as used for Jonathan, not the paper's test set.
- `domains/voice/glossary.md`: scope of `others-data` and `mixed-data`, and the near miss of `others-data`, take the same edge.
- `domains/voice/make_stage_prompts.py`: the stage-3 `origin` rule, and a stage-2 `reference` rule for items that name no comparison.
- `domains/voice/stage-2/rounds/round-2/`, `stage-3/rounds/round-2/`: **new** kits on the held items (30 and 40).
- `domains/voice/changelog.md`: the operations.

**Voice taxonomy: start stages 2 (evaluation) and 3 (generation) (branch `claude/project-thread-h8atpn`)**. Jonathan asked for both stages to start. Each has samples, a term harvest and facet options with a bare-facet test, ready for his choice of facets.

- `domains/voice/sample_area.py`, `count_area.py`: **new**. Seeded area samples and word counts at voice-research `5af9937`.
- `domains/voice/stage-2/`, `stage-3/`: **new**. `items.csv`, `samples.md` and `harvest.md` for each.
- `domains/voice/facets.md`: stage 2 sets A-C (A: `component`, `judge`, `reference`) and stage 3 sets A-C (A: `method`, `origin`), each with a 12-item bare-facet test.
- `domains/voice/scope.md`, `changelog.md`: stage rows, and competency questions 14-24.
- Jonathan chose set A for both stages. `domains/voice/stage-2/rounds/round-1/`, `stage-3/rounds/round-1/`: **new** round-1 kits, made by `make_stage_prompts.py` (**new**).
- `domains/voice/glossary.md`: 24 `candidate` stage terms (13 evaluation, 11 generation); `llm-judge` scope names audio judges and goes back to `candidate` (M8).

**Voice taxonomy: update for the new research (branch `claude/project-thread-h8atpn`)**. Jonathan pointed to the research pass that added 39 sources to voice-research (PR #4, `5af9937`). The facets still sort every new source, and four new concepts enter as `candidate`.

- `domains/voice/glossary.md`: new `candidate` entries `assisted-message`, `preference-data`, `reward` and `style-instruction`. The near miss of `fine-tuning` points to `preference-data`; `real-data` now reads "produced or sent", so assisted messages are real data, tagged (from review on PR #34).
- `domains/voice/harvest.md`: a new section for the update. It has counts at `d02cddc` and `5af9937`, homonym 8 ("verifier"), the wording check on the new prose, and a facet check of the 39 new sources.
- `domains/voice/map.md`: `style-instruction` relatedMatch `prompts:model-prompt`; assistant memory uses `prompts:memory`.
- `domains/voice/scope.md`, `changelog.md`: the population at `5af9937`, and the new warrant for stage 2.

**Fixed the gaps the first by-hand intake found in the request process (branch `claude/project-thread-xrtek5`)**. After PR #32 merged, Jonathan asked to fix the missing outcome and make any other improvements to the process.

- `design/growth.md`: R1 gains the `backlog` outcome, a PR link in each issue comment, reopening an issue when Jonathan vetoes its change, and a link in the asking domain's `map.md` when one domain asks another. R3: a stage that takes a backlog row adds **Taken** to the request and comments the term on the closed issue. R4: a widening that keeps every earlier case is a non-breaking redefine, and a narrowing is a boundary change; terms no round sorted are checked against their uses in the domain repo. R5: a change to a J8 label choice is named for veto even on a `candidate`. R7: a session answers what it logs in the same PR; `intake` reports drift. The status line records the amendment.
- `tools/term.py`: `intake` now checks every request record against R1's outcomes, flags a missing **Answered**, and flags records whose state disagrees with their issue. `lookup` matches answered requests on their label only (concept-word matches were noise) and shows one sentence of each outcome. `changes` also lists requests whose **Taken** date is in range.
- `domains/prompts/requests.md`, `domains/taxonomies/requests.md`, `domains/ux/requests.md`: the header names `backlog`, the PR link and **Taken**.
- **Correction.** `domains/prompts/changelog.md` and `requests.md` (`issue-20`): the `context-window` split was logged as not breaking, but a split is breaking by R5. It now has its Breaking line: write "prompt" for the text, "context window" for the limit.

**Answered the nine open prompts term requests by hand (branch `claude/project-thread-xrtek5`)**. Jonathan asked for the prompts requests to be processed now rather than at Tuesday's intake. The branch builds on `claude/project-thread-7iimfg` (PR #30), which had logged them, so merging this PR also merges #30. No term request issues were open in `jburnhams/prompts` itself.

- `domains/prompts/glossary.md`: `model-prompt` (labelled "prompt") **new**, split from `context-window`, which keeps the limit (#20); `retrieval` **new** (#21); `handoff` widened to in-run transfers between agents (#29). Both new terms are `candidate`.
- `domains/prompts/requests.md`: outcomes and answer dates for #20, #21 and #23-#29. #23-#28 are `backlog`: the coordination area has no stage yet.
- `domains/prompts/backlog.md`: the #29 row moves to a new "Answered by intake" table.
- `domains/prompts/changelog.md`: the operations.
- `domains/voice/map.md`: the two answers to voice's requests, as links (`model prompt` closeMatch `prompts:model-prompt`, `retrieval` broadMatch `prompts:retrieval`).
- Gap found: growth R1 lists no outcome for a request sent to the backlog under R3; `backlog` is used here and proposed for R1.

**Logged the prompts agent swarms requests and opened coordination backlog rows (branch `claude/project-thread-7iimfg`)**. The prompts deep dive into agent swarms found six concepts the glossary has no word for and one unclear term, and filed them as issues #23-#29. Jonathan asked it to "make use of and update taxonomies".

- `domains/prompts/requests.md`: intake run; nine open requests logged (#20, #21, #23-#29), none answered, for the Tuesday intake.
- `domains/prompts/backlog.md`: eight open rows for the coordination stage (swarm, topology, fan-out, join, board, vote, debate, and agent-to-agent control passing).
- `domains/prompts/changelog.md`: the two operations.

**Voice taxonomy round 2 (branch `claude/project-thread-h8atpn`)**. Jonathan asked for round 2 and for the voice-research docs to be renamed to the glossary words. Round 2 passed J23 on all three facets (Fleiss' κ 0.87, 0.96, 0.89; non-Claude pair 0.91, 0.94, 0.87). The renames are in voice-research PR #3.

- `domains/voice/rounds/round-2/`: **new**. The rater kit on the 40 held items, the three raters' answers, the name test for the four entries changed after round 1, `results.md` and `name-test/results.md`.
- `domains/voice/glossary.md`: `style` approved (59 of 62). `coaching` stays `candidate`: both name-test readers read it as feedback on takes (first scored a pass, corrected after review on PR #31). `whole-voice` and `demonstration` each gain a near miss and stay `candidate`.
- `domains/voice/facets.md`, `scope.md`, `changelog.md`: round-2 agreement figures; Unsorted `h07` and `h13` answered.
- `domains/voice/sample.py`: no sentence break after "e.g.". It had cut item `h36`; the stored draw is unchanged.

## 2026-11-27

**Adopted stage 1 of the voice taxonomy after round 1 (branch `claude/project-thread-h8atpn`)**. Jonathan chose facet set A (`area`, `modality`, `trait`). Three raters were run on omarchy and agreed: Fleiss' κ 0.96, 1.00 and 0.81, and the non-Claude pair 0.97, 1.00 and 0.77. The name test passed with 59 of 62 labels.

- `domains/voice/rounds/round-1/`: the answers, raw replies and name-test guesses from omarchy. `results.md`, `review.md` and `name-test/results.md` are **new**.
- `domains/voice/glossary.md`: 58 entries are `approved`. `demonstration` is relabelled "coaching demo". `coaching`, `style` and `whole-voice` are redefined and stay `candidate`.
- `domains/voice/facets.md`, `scope.md`, `changelog.md`: set A is marked chosen and in use, with agreement figures and the Unsorted item `r20`.

**Started the voice taxonomy for `jburnhams/voice-research` (branch `claude/project-thread-h8atpn`)**. Jonathan asked for a taxonomy for the voice-research repo, aligned with `prompts` where they overlap. It is built in stages, as `prompts` is (method v1.1 M1: 329 items). He chose that item excerpts from the private voice-research repo may be public here.

- `domains/voice/`: **new**. `scope.md`, `sample.py`, `items-all.csv`, `samples.md`, `harvest.md`, `facets.md` (sets A-C, bare test), `glossary.md` (62 `candidate` entries), `map.md` (links to `prompts`), `requests.md`, `changelog.md`, and the round-1 kit in `rounds/round-1/`.
- `.github/ISSUE_TEMPLATE/term-request.yml`: `voice` added to the domain list.
- `README.md`: lists the voice domain.

**Recorded Jonathan's answers to J27-J32 and moved term requests to issues (branch `claude/project-thread-8dnulq`)**. Jonathan answered the six growth decisions on decision cards. For J27 he chose GitHub issues in this repo over the proposed `term-requests.md` file in each domain repo. He took the recommendation on the other five, including the weekly Tuesday intake task.

- `.github/ISSUE_TEMPLATE/term-request.yml`: **new**. The term-request form (domain, ask, word, term, concept, looked at, example, warrant, asked), labelled `term-request`.
- `tools/term.py`: `intake` now reads open `term-request` issues from the public GitHub API instead of domain repos' files, and logs each as `issue-<number>`. `lookup` also lists open issues that match, so an asker adds to an existing issue instead of filing a duplicate.
- `design/growth.md`: now adopted. The request is an issue (new section "The request issue"); R1 adds a comment and close on the issue; R3 sends a staged domain's request to its term backlog (J33, still proposed); R7 names the Tuesday task. Adds a changelog fallback for sessions that cannot file issues.
- `design/decisions.md`: J27-J32 move to the decided table. J33, misplaced in the growth table by the merge of PR #17, goes back to the method v1.1 table.
- `design/spec.md` (§1 file table, G2, G6) and `design/process.md` (steps 11, 12): pointers to `growth.md`.
- `domains/*/requests.md`, `domains/taxonomies/glossary.md` (`request` redefined as an issue), `CLAUDE.md`, `README.md`: describe issues, not files.

**Merged main into `claude/project-thread-oneclm` (PR #17)**, which had the growth proposal from PR #16. Both branches had numbered a new decision J27. Main keeps J27-J32 for the growth flow, and the stage-3 proposal (method v1.1 M8: term backlog, revision pass, retest) is renumbered **J33**.

- `design/decisions.md`: status line covers both sets; the M8 row is now J33, after J32.
- `design/method-v1.1.md`, `domains/prompts/backlog.md`, `domains/prompts/stage-3/revision.md`, `domains/prompts/changelog.md`, `domains/taxonomies/changelog.md`, this file: J27 → J33 where it named M8.

**Adopted stage 3 of the prompts taxonomy, the control area (branch `claude/project-thread-oneclm`, PR #17)**. Jonathan chose facet set A (target, response). With that, every ending condition holds on round 1.

- `domains/prompts/facets.md`, `scope.md`, `stage-3/rounds/round-1/review.md`: stage 3 is `in use`, set A is marked chosen.
- `domains/prompts/glossary.md`: the stage-3 values and terms, and the seven entries the revision pass changed, are `approved`.
- `domains/prompts/changelog.md`: the decide and adopt operations.

**Scored prompts stage-3 round 1 and the name test (branch `claude/project-thread-oneclm`, PR #17)**. Both facets pass J23 (Fleiss 0.83 and 0.80, non-Claude pair 0.75 and 0.70) and both name-test readers passed (94%, 97%), including the seven entries the revision pass changed. Stage 3 waits only on Jonathan's choice of facet set.

- `domains/prompts/stage-3/rounds/round-1/name-test/results.md`, `review.md`: **new**.
- `domains/prompts/glossary.md`: value `grade` relabelled "set a level"; near miss added to `replay`.
- `domains/prompts/facets.md`: agreement lines for `target` and `response`.
- `domains/prompts/changelog.md`: the operations above.

**Ran prompts stage 3 round 1 (control area) and its name test** (kit `9d2b864`, 30 items,
same three raters). On the 24 in-area items: Fleiss' κ target 0.83, response 0.80;
openai-gemini 0.75, 0.70. Both pass.

- `domains/prompts/stage-3/rounds/round-1/answers/`: **new**. Each rater's CSV and raw
  reply with run details. `results.md`: **new**, the three kappa.py runs.
- `domains/prompts/stage-3/rounds/round-1/name-test/guesses-openai.md`, `guesses-gemini.md`: **new**.

**Started stage 3 of the prompts taxonomy, the control area, with a term backlog and a revision pass (branch `claude/project-thread-oneclm`)**. Jonathan said yes to stage 3 and asked that each stage add the new terms a decided concept opens, and clarify or break earlier entries where needed. That became proposal M8, and stage 3 is the first to follow it.

- `design/method-v1.1.md`: new M8 (term backlog, revision pass by G4 operations, retest of changed entries), with Z39.19 §11.3.1 and Denton §2.3 step 7 as warrant.
- `design/decisions.md`: J33 (proposed).
- `domains/taxonomies/glossary.md`, `changelog.md`: `term-backlog` and `revision-pass` as `candidate` terms.
- `domains/prompts/backlog.md`: **new**, 16 rows taken by stage 3 and 8 open.
- `domains/prompts/stage-3/`: **new**. `sample3.py`, `items.csv`, `samples.md` (104 items from 35 files at prompts `e7d4fb2`), `count3.py`, `harvest.md`, `revision.md` (seven earlier entries changed, R1-R7), and the round-1 kit with a name test for 33 labels in `rounds/round-1/`.
- `domains/prompts/facets.md`: proposed stage-3 sets A (`target`, `response`), B and C (adds `enforcement`), and a bare test on ten items.
- `domains/prompts/glossary.md`: 10 value entries and 16 terms for the control area, all `candidate`. `compaction`, `approval`, `permission-mode`, `sandbox` clarified; `steer` split (new `system-reminder`); `handoff` and `precedence` lose the homonym aliases "escalation" and "authority" to new entries. All seven are `candidate` again until the name test. The stage-2 `precedence` alias "authority" clash was found by T2 when `authority` was drafted.
- `domains/prompts/scope.md`: stage 3 row, competency questions 21-27, T9 now covers entries changed by a revision pass.
- `domains/prompts/changelog.md`: the operations above.

**Proposed a way for domain repos to look up, request and change terms (branch `claude/project-thread-8dnulq`)**. Jonathan asked for clients to be able to ask which existing term to use for a concept, or for a new one when none fits, so taxonomies grow, with the weekly prompts research pass as the example client; he added that research will keep opening up new concepts and that existing terms may need clarification or breaking changes. The weekly pass can push only to `jburnhams/prompts`, so requests are written in the domain repo's own tree and collected here.

- `tools/term.py`: **new**. `lookup` (exact label, alias or old label, else closest terms with scope and near miss, plus earlier requests), `changes --since` (domain changelog lines since a date, breaking ones marked, and requests answered), `intake --write` (copies new records from each domain repo's `term-requests.md` into `domains/<name>/requests.md`). Standard library only; runs piped from raw.githubusercontent.com with no checkout. Tested on all three glossaries and on a throwaway prompts request.
- `design/growth.md`: **new**, proposed. The loop, the request record (asks `new`, `clarify`, `change`), rules R1-R7 for an intake (outcomes, aliases first, candidates with the asker's warrant, clarify without moving the edge, breaking operations keep old labels findable and some need a round, versions by changelog date with `Breaking:` lines, when intake runs), and the four lines for a domain repo's `CLAUDE.md`.
- `design/decisions.md`: J27-J32 proposed.
- `domains/prompts/requests.md`, `domains/ux/requests.md`, `domains/taxonomies/requests.md`: **new**, empty request logs.
- `domains/taxonomies/glossary.md`, `changelog.md`: `request` and `breaking-operation` added as `candidate`.
- `CLAUDE.md`, `README.md`: how to ask for a term, and to run intake when working on a domain.
- Not done: a find-a-term box on the explorer site, and GitHub issues as an inbox (both in `growth.md`, "Not in this proposal"). The weekly scheduled task for intake is proposed (J31), not created.

## 2026-11-26

**Adopted stage 2 of the prompts taxonomy, the context area (branch `claude/project-thread-oneclm`, PR #15)**. Jonathan chose facet set A (operation, content, reach). With that, every ending condition holds on round 2.

- `domains/prompts/facets.md`, `scope.md`: stage 2 is `in use`, set A is marked chosen.
- `domains/prompts/glossary.md`: the stage-2 values and terms, and the changed `memory` and `context-file`, are `approved`. `work-note` stays `candidate`.
- `domains/prompts/changelog.md`: the decide and adopt operations.

**Scored the prompts stage-2 name test and reviewed stage 2 (branch `claude/project-thread-oneclm`, PR #15)**. Both fresh readers passed (94% and 97%). All seven competency questions are answered, and the heuristic review found nothing. Stage 2 waits only on Jonathan's choice of facet set.

- `domains/prompts/stage-2/rounds/round-2/name-test/results.md`, `review.md`: **new**.
- `domains/prompts/glossary.md`: `note` relabelled "work note"; a near miss added to `framing`.
- `domains/prompts/changelog.md`: the operations above.

**Ran the prompts stage 2 name test (T9)** with the two non-Claude readers (GPT-6.2-Astra
via `codex exec`, Gemini 4 Carbon High via `agy -p`), same isolation as the rounds.

- `domains/prompts/stage-2/rounds/round-2/name-test/guesses-openai.md`, `guesses-gemini.md`:
  **new**. Each reply verbatim, with run details at the top.

**Prompts stage-2 round 2 passes; context terms drafted; name-test prompt (branch `claude/project-thread-oneclm`, PR #15)**. On the 28 in-area items, Fleiss' κ is operation 0.89, content 1.00 and reach 0.84, and the non-Claude pair scores 0.83, 1.00 and 0.83. Every facet passes. Jonathan's choice of facet set is still open.

- `domains/prompts/facets.md`: round-2 agreement lines and status.
- `domains/prompts/glossary.md`: 16 new context-area `candidate` terms; `memory` and `context-file` changed (see the domain changelog).
- `domains/prompts/stage-2/rounds/round-2/name-test/prompt.md`: **new**.
- `domains/prompts/changelog.md`: the operations above.

**Ran prompts stage 2 round 2 with three raters** (kit `a73ecfd`, 30 items). Every facet
passes on the 28 in-area items: Fleiss' κ operation 0.89, content 1.00, reach 0.84;
openai-gemini 0.83, 1.00, 0.83.

- `domains/prompts/stage-2/rounds/round-2/answers/`: **new**. Each rater's CSV and raw
  reply with run details. `results.md`: **new**, the three kappa.py runs.

**Scored prompts stage-2 round 1 and prepared round 2 (branch `claude/project-thread-oneclm`, PR #15)**. On the 27 in-area items, `operation` and `content` pass both conditions. `reach` passes Fleiss' κ (0.68) but fails the non-Claude pair (0.53), because built-in prompts had no value and raters guessed how widely an unstated store is shared.

- `domains/prompts/facets.md`, `glossary.md`: new `reach` value `built-in-scope`, two rules in the `reach` principle, agreement lines.
- `domains/prompts/stage-2/rounds/round-1/results.md`: fixes table.
- `domains/prompts/stage-2/rounds/round-2/`: **new**. Round-2 kit with items `ch01`-`ch30`.
- `tools/kappa.py`: an empty sample after `--where` is reported instead of raising (Codex review on PR #15).

**Ran prompts stage 2 round 1 (context area) with three raters** (kit `258f560`, 30 items,
same models as stage 1). On the 27 in-area items: Fleiss' κ operation 0.82, content 0.88,
reach 0.68; openai-gemini 0.84, 0.82, 0.53 (reach misses).

- `domains/prompts/stage-2/rounds/round-1/answers/`: **new**. Each rater's CSV and raw
  reply with run details. `results.md`: **new**, the three kappa.py runs.

**Started stage 2 of the prompts taxonomy: the context area (branch `claude/project-thread-oneclm`)**. Jonathan said go on stage 2. I chose the context area over control, because it has the most words in the repo and its own classification to start from (memory levels). This adds the samples, the term harvest, three proposed facet sets for him to choose from, candidate entries for the recommended set, and the round-1 rater kit.

- `domains/prompts/stage-2/`: **new**. `sample2.py`, `samples.md`, `items.csv` (130 items), `harvest.md`, and `rounds/round-1/` (README, items, `make_prompts.py`, three prompts).
- `domains/prompts/facets.md`: "Stage 2" section with sets A-C and the bare-facet test.
- `domains/prompts/glossary.md`: 12 `candidate` entries for set A's values (`supply`, `framing`, `reduction`, `recording`; `instruction-text`, `kept-knowledge`, `run-history`; five `reach` values).
- `domains/prompts/scope.md`: stage table and competency questions 14-20.
- `tools/kappa.py`: `--where col=value` (with `--ref` voters) scores only the items a majority puts in the area. The stage-1 round-3 figures reproduce unchanged.
- `domains/prompts/changelog.md`: the operations above.

**Moved stored source copies to the private `taxonomies-sources` repo (branch `claude/project-thread-plf8yz`)**.
This repo is now public, and the 93 stored files (24 PDFs, saved pages, figures, OCR and
extracted text in 32 source folders) were only allowed here while it was private. Jonathan
asked for them to go into the new private repo `jburnhams/taxonomies-sources`. They are
still in this repo's git history; no history rewrite was done.

- `sources/*/`: every file except `README.md` removed; the same paths now sit at the root
  of `taxonomies-sources` (`<slug>/<file>`).
- **new** `sources/stored-files.txt`: the list of those paths, so tools and the site can
  count stored copies without the private repo.
- `sources/*/README.md`: **Stored here** renamed **Stored**; folders with copies link to
  their folder in `taxonomies-sources`; "stored here" and "Drop a PDF here" now point there.
- `design/spec.md`, `design/process.md`, `design/method-v1.1.md`,
  `domains/prompts/samples.md`: 54 links to stored files now go to
  `https://github.com/jburnhams/taxonomies-sources/blob/main/...`.
- `tools/check_citations.py`: links into `taxonomies-sources` are checked against
  `stored-files.txt`, and against the files on disk when that repo is checked out beside
  this one (or at `$TAXONOMIES_SOURCES`).
- `site/generate.py`, `site/src/pages/docs.tsx`, `site/README.md`: the "Stored copy"
  count reads `stored-files.txt`; the page text says the copies are private.
- `CLAUDE.md`, `README.md`, `sources.md`, `to-fetch.md`: stored copies go in the private
  repo, never here.

**Adopted the taxonomies taxonomy after round 3 (branch `claude/project-thread-yet87g`, PR #12)**.
Round 3 (`check` only, 73 used items, indicative) passed: Fleiss' κ 0.73, non-Claude pair
0.75. Jonathan had chosen to adopt on this retest, so the domain is adopted (process step
10) and linked from this repo's `CLAUDE.md` (step 11).

- `domains/taxonomies/rounds/round-3/`: answers and `results.md` from the run on omarchy;
  this commit adds the reading.
- `domains/taxonomies/glossary.md`: all 57 terms `approved`, with a history line each.
- `domains/taxonomies/scope.md`: status `in use`; the ending conditions' results at adoption.
- `domains/taxonomies/facets.md`, `changelog.md`: agreement and the adopt operation.
- `CLAUDE.md`: new **Vocabulary** rule linking the glossary. `README.md`: domain listed.

**Ran taxonomies round 3 (check only) with three raters** (kit `cac7f1f`, 73 items, same
models). Check passes: Fleiss' κ 0.73, openai-gemini 0.75.

- `domains/taxonomies/rounds/round-3/answers/`: **new**. Each rater's CSV and raw reply.
  `results.md`: **new**, both kappa tables and the disagreement lists.

**Recorded Jonathan's choice of facets for the taxonomies taxonomy (branch `claude/project-thread-yet87g`)**.
He chose set A (`part`, `stage`, `check`), and to adopt `check` if the indicative round 3 reaches κ 0.6.

- `domains/taxonomies/facets.md`, `changelog.md`: the choice recorded.

**Taxonomies T10 and T11 review after rounds 1 and 2 (branch `claude/project-thread-yet87g`, PR #10)**.
Jonathan chose to adopt `check` if round 3 reaches κ 0.6; the review was done meanwhile.
The changelog lines were left out of the review's own commit (`bb6baaf`) and added here.

- `domains/taxonomies/rounds/round-2/review.md`: **new**. All twelve competency questions
  answered; one near-synonym linked; `owner-decision` empty in the round items, kept.
- `domains/taxonomies/glossary.md`: `script` gets Related `mechanical-check`.

**Scored taxonomies round 2 and the name test; redefined `check`'s `script`; built an indicative round 3 (branch `claude/project-thread-yet87g`, PR #10)**.
Round 2 (43 fresh items, ids removed) passed part (Fleiss' κ 0.94) and stage (0.84) but
failed check (0.55; non-Claude pair 0.45): raters split on whether "a program could check
it" means one does. Every fresh item is now used, so check is retested on used items.

- `domains/taxonomies/rounds/round-2/results.md`: the reading, fixes and name-test result added.
- `domains/taxonomies/glossary.md`: `script` and `judgement` redefined; `boundary` relabelled
  "neighbours" (ID kept) after all three fresh readers misread it; label choice 6 added.
- `domains/taxonomies/facets.md`, `scope.md`, `changelog.md`: agreement and status.
- `domains/taxonomies/rounds/round-3/`: **new**. `check` only, 73 used items, recorded as indicative.

**Ran taxonomies round 2 and the name test with three raters** (kit `7004a36`, 43 items,
same models as round 1). Fleiss' κ part 0.94, stage 0.84, check 0.55 (misses);
openai-gemini 0.97, 0.90, 0.45 (check misses). The name test ran in separate fresh sessions.

- `domains/taxonomies/rounds/round-2/answers/`: **new**. Each rater's CSV and raw reply.
  `results.md`: **new**, both kappa tables and the disagreement lists.
- `domains/taxonomies/rounds/round-2/name-test/guesses-{claude,openai,gemini}.md`: **new**.

**Scored taxonomies round 1, fixed `check`, built round 2 and the name test (branch `claude/project-thread-yet87g`, PR #10)**.
The three raters (Claude Opus 5.5, GPT-6.2-Astra, Gemini 4 Carbon High) passed every facet:
Fleiss' κ part 1.00, stage 1.00, check 0.78; non-Claude pair 1.00, 1.00, 0.74. Part and
stage were probably easy because each item gave its own id, and 30 items is below M3's 35,
so round 2 removes the ids and uses 43 items.

- `domains/taxonomies/rounds/round-1/results.md`: the reading and the fixes table added.
- `domains/taxonomies/glossary.md`: `script`, `judgement`, `owner-decision` redefined.
- `domains/taxonomies/facets.md`, `scope.md`: agreement recorded; T8 target now 35 items (J22).
- `domains/taxonomies/sample.py`, `items-all.csv`, `samples.md`: `--top-up` draws 25 new items
  (M1-M7, J20-J26, spec §1's file table, the light version's steps) as set `s`.
- `domains/taxonomies/rounds/round-2/`: **new**. 43 items without their own ids, three
  prompts, the name test prompt (T9), README.
- `domains/taxonomies/changelog.md`: the operations above.

**Ran taxonomies round 1 with three raters** (kit `0db889f`, 30 items; Claude Opus 5.5,
GPT-6.2-Astra, Gemini 4 Carbon High, as in the prompts rounds). Every facet passes:
Fleiss' κ part 1.00, stage 1.00, check 0.78; openai-gemini 1.00, 1.00, 0.74.

- `domains/taxonomies/rounds/round-1/answers/`: **new**. Each rater's CSV and raw reply
  with run details. `results.md`: **new**, both kappa tables and the disagreement lists.

**Put the taxonomies taxonomy through the full process, to the round-1 kit (branch `claude/project-thread-yet87g`, PR #10)**.
Jonathan asked to "put the taxonomies taxonomy through full process". The draft sorted the
method's concepts; the full process needs items to sort, so the items became the method's
own rules, steps, file fields and decisions, and the facets were rebuilt for them. The
facet choice is put to Jonathan; work went ahead on the recommended set.

- `domains/taxonomies/scope.md`: rewritten (process step 1): items, purpose, twelve
  competency questions, ending conditions with three rater families.
- `domains/taxonomies/sample.py`, `items-all.csv`, `samples.md`: **new** (step 2). 106 items
  (48 build, 10 bare-facet test, 30 round 1, 18 held), seed 20261126, each kind spread
  evenly through the sets; steps carry their "Who" from the process's step table.
- `domains/taxonomies/harvest.md`: **new** (step 3). Counts over `design/` and `domains/ux/`,
  six synonym sets, nine homonyms (scope, round, kind, context, test, status, domain,
  review, check).
- `domains/taxonomies/facets.md`: rewritten (steps 4 and 5). Facets `part`, `stage`, `check`
  (set A of three); the draft facet `kind` retired. Bare-facet test on ten items, with five
  rules it produced.
- `domains/taxonomies/glossary.md`: ten new `candidate` values, stage scope notes
  rewritten, the four term kinds moved out of the facets, two more label choices. One
  correction: the alias entry cited N7 where it meant N1.
- `domains/taxonomies/rounds/round-1/`: **new**. 30 items, `make_prompts.py`, three
  shuffled prompts, README with the run and scoring steps. Raters not yet run.

**Added the explorer site, generated from the domain files, and drafted the method's own words as a domain (branch `claude/project-thread-yet87g`)**.
Jonathan asked for a GitHub Pages site with an overview and a way to explore each taxonomy
down to the raw data behind each term, generated from the structured files, built on
strata-react, and starting with "taxonomies itself" as the first taxonomy. No domain held
the method's vocabulary, so one was drafted (proposal, not adopted).

- `site/`: **new**. `generate.py` reads every `domains/*/` (glossary, facets, samples,
  rounds, answer CSVs, changelog) and the docs and sources, recomputes kappa from the
  answers, and writes JSON; a Vite + strata-react app renders overview, domain, facet,
  term, round, item, doc, CSV and source pages. `site/README.md` lists what the generator
  relies on and what is published (no stored source copies). The repo was made public
  the same day, which let Actions and Pages run.
- `.github/workflows/pages.yml`: **new**. Builds on every pull request, deploys on push to
  `main` once Pages is set to GitHub Actions.
- `domains/taxonomies/`: **new**, `draft`. `scope.md`, `facets.md` (`kind`, `stage`),
  `glossary.md` (39 method concepts and 8 facet values, all `candidate`, warrant counted over
  `design/` and `domains/ux/`), `changelog.md`. `check_domain.py`: one T3 flag, "alias" as a
  possible plural, listed as a label choice.
- `README.md`: links the site and its folder.
**Adopted stage 1 of the prompts taxonomy after the name test (branch `claude/project-thread-oneclm`, PR #11)**.
Both fresh readers passed T9 (openai 94%, gemini 93%), so every stage-1 ending condition
holds on round 3. The four missed labels were changed and are `candidate` again.

- `domains/prompts/rounds/round-3/name-test/results.md`: **new**. Scores and the four misses.
- `domains/prompts/glossary.md`: `rule` labelled "fixed logic" and `model` labelled "model
  calling" (old labels kept as aliases); `context-window` redefined as a token limit;
  `steer` gains a near miss; statuses set (50 approved, 4 candidate).
- `domains/prompts/facets.md`, `scope.md`: status `in use`, round-3 agreement figures.
- `domains/prompts/changelog.md`: the operations above.

**Ran the prompts name test (T9)** with the two non-Claude raters (GPT-6.2-Astra via
`codex exec`, Gemini 4 Carbon High via `agy -p`), same isolation as the rounds.

- `domains/prompts/rounds/round-3/name-test/guesses-openai.md`, `guesses-gemini.md`:
  **new**. Each reply verbatim, with CLI, model and run details at the top.

**Prompts round 3 passes; competency and heuristic review; name-test prompt (branch `claude/project-thread-oneclm`, PR #11)**.
Round 3 passed J23 on every facet. The remaining ending conditions are T9 (name test,
waiting on two fresh readers) and adoption.

- `domains/prompts/rounds/round-3/review.md`: **new**. T10 and T11.
- `domains/prompts/rounds/round-3/name-test/prompt.md`: **new**. 54 labels.
- `domains/prompts/changelog.md`: the operations above.

**Ran prompts round 3 with the same three raters** (kit `5d0ad9e`, 60 items). Every facet
passes: Fleiss' κ area 0.80, decider 0.77, moment 0.86; openai-gemini 0.76, 0.76, 0.83.

- `domains/prompts/rounds/round-3/answers/`: **new**. Each rater's CSV and raw reply with
  run details. `results.md`: **new**, both kappa tables and the disagreement lists.

**Recorded J23 (branch `claude/project-thread-oneclm`)**. Jonathan chose the three-rater pass rule: Fleiss' κ ≥ 0.6 per facet and the non-Claude pair κ ≥ 0.6.

- `design/decisions.md`: J23 moved to the decided table.
- `design/method-v1.1.md`: M4 marked adopted; the other six stay proposed.

**Scored prompts round 2, fixed decider again, drew 80 more items for round 3 (branch `claude/project-thread-oneclm`)**.
Round 2 passed Fleiss' κ ≥ 0.6 on every facet (0.87, 0.66, 0.72) but the two non-Claude
raters agreed only 0.54 on decider, so the M4 rule (proposed, J23) fails. The held set
was used up, so `sample.py` drew 80 more from the same seeded order.

- `domains/prompts/glossary.md`: `second-model`, `person`, `rule` redefined.
- `domains/prompts/rounds/round-2/results.md`: the reading and the fixes table added.
- `domains/prompts/samples.md`, `items-all.csv`, `sample.py`: **new** set `g01`-`g80`.
- `domains/prompts/rounds/round-3/`: **new** kit, 60 items.
- `domains/prompts/facets.md`, `changelog.md`: agreement and operations.

**Ran prompts round 2 with the same three raters** (kit `6145895`, 56 items). Fleiss' κ:
area 0.87, decider 0.66, moment 0.72, all passing; openai-gemini: 0.87, 0.54, 0.67, so
decider still misses for the non-Claude pair.

- `domains/prompts/rounds/round-2/answers/`: **new**. Each rater's CSV and raw reply with
  run details. `results.md`: **new**, both kappa tables and the disagreement lists.

**Scored prompts round 1, fixed the decider and moment scope notes, built round 2 (branch `claude/project-thread-oneclm`)**.
The three raters (Claude Opus 5.5, GPT-6.2-Astra via `codex exec`, Gemini 4 Carbon High via
`agy -p`) were run on omarchy. Area and moment passed; decider missed at Fleiss' κ 0.58.

- `domains/prompts/rounds/round-1/results.md`: written by the run; this commit adds the
  reading of the numbers (decider's low kappa with 83% unanimity) and the fixes table.
- `domains/prompts/glossary.md`: `working-model`, `rule`, `second-model`, `setup` redefined.
- `domains/prompts/facets.md`: agreement recorded per facet; status line.
- `domains/prompts/rounds/round-2/`: **new**. 56 items, three prompts, README.
- `domains/prompts/changelog.md`: the operations above.

**Ran prompts round 1 with three raters**. Each rater ran on omarchy from an empty
directory with only its own prompt (kit `e923f21`); decider misses κ 0.6, so its
definitions need fixing before round 2.

- `domains/prompts/rounds/round-1/answers/`: **new**. Round 1 answers from three raters
  (Claude Opus 5.5, GPT-6.2-Astra, Gemini 4 Carbon High), each with its raw reply and run
  details; `results.md`: **new**, the scores. Fleiss' κ: area 0.93, decider 0.58 (misses
  0.6), moment 0.72; openai-gemini: 0.92, 0.57, 0.69.

**Started the prompts taxonomy and proposed method v1.1 for large domains (branch `claude/project-thread-oneclm`)**.
Jonathan asked for a taxonomy for `jburnhams/prompts` ("agents, mcps, llm, harnesses,
evals, everything really"), to refine the process as it goes, and for better raters
(OpenAI, and a stronger Gemini than Flash through `agy`). The repo is about 815,000 words
in 281 files, so the plan changed from one pass to stages: the kernel words and an area
facet first, then one area at a time.

- `design/method-v1.1.md`: **new**. Seven proposed changes (M1-M7): stages inside one
  context, a written population and seeded draw, test samples of at least 5 per value,
  three raters from three families scored with Fleiss' and pairwise kappa, majority
  labels, rules for raters run through agent CLIs, and items as heading plus text. Not
  adopted; `process.md` and `spec.md` are unchanged.
- `design/decisions.md`: J20-J26 for those proposals; J14 ("agent") flagged as needed now.
- `tools/kappa.py`: takes three or more answer files and prints Fleiss' kappa, Cohen's
  kappa per pair, and the majority value or SPLIT for each disagreement. Two files work as
  before (checked on ux round 1: same table). Fleiss checked against the textbook
  14-rater example (0.210).
- `domains/prompts/`: **new**. `scope.md`, `harvest.md`, `samples.md`, `sample.py`,
  `items-all.csv`, `facets.md`, `changelog.md`.
- `domains/prompts/glossary.md`: **new**. Draft `candidate` entries for set A's 18 values,
  written before Jonathan's choice so the kit could be built; the decider value `model`
  became `working-model` so it does not share a label with the area `model`.
  `tools/check_domain.py domains/prompts`: one heuristic flag (`operations`, a mass noun,
  kept).
- `domains/prompts/rounds/round-1/`: **new**. Three-rater kit: `items.csv` (60 items),
  `prompt-{claude,openai,gemini}.md` with values shuffled per rater, `make_prompts.py`,
  and a `README.md` for running all three through their CLIs on omarchy (M6).
- Jonathan decided J14 on 2026-11-26: "agent" is a model configured to act (prompt and tools in a loop); products are harnesses. Moved to the decided table in `design/decisions.md`.
- Jonathan chose facet set A on 2026-11-26; `facets.md`, the domain changelog and the kit README say so.
- `domains/prompts/glossary.md`: 36 kernel terms drafted after J14; area values `model` and `tool` relabelled "model access" and "tool use" (IDs kept) so the plain words are kernel terms. T1-T6 clean apart from one heuristic flag.
- `domains/prompts/samples.md`, `rounds/round-1/`: four round-1 items (`r06`, `r36`, `r48`, `r58`) had been used in the facet comparison or as glossary examples, so they moved to the build sample and four held items (`h01`-`h04`) replaced them; prompts regenerated. Found by the Codex review on PR #9.
- `.gitignore`: **new**, ignores `__pycache__/` (one `.pyc` was committed by mistake and removed).
- Looked for and found: `agent-design/keel/taxonomy.md` in prompts is an existing
  glossary (Keel's own words) and is the seed; *Inside the Scaffold* (stored in
  prompts' `papers/`) has a three-layer taxonomy not yet read in full for this.

**Fixed the duplicate-ID check in `tools/check_domain.py` (branch `claude/project-thread-l3cp9e`)**.
A review on PR #7 found that T1's duplicate-ID flag was lost when the second record replaced
the first, so a glossary with a repeated ID passed. The fix was committed after PR #7 merged.

- `tools/check_domain.py`: the replacing record keeps the duplicate flag; tested by appending
  a second `brief` entry to the ux glossary (now reports `T1 brief: duplicate id`).

**Fixed what round 1 showed and adopted the ux taxonomy (branch `claude/project-thread-l3cp9e`, built on PR #6)**.
Round 1 passed κ ≥ 0.6 on every facet. The six disagreements were fixed in scope notes,
the name test and the remaining checks were run, and the domain was adopted under G1,
with Jonathan able to veto.

- `domains/ux/glossary.md`: nine scope notes widened; "one question" and "one finding"
  renamed to "screen question" and "screen finding" after the name test; two definitions
  reworded for T4; alias "fingerprint" moved; 40 terms `approved`, 13 `candidate`.
- `domains/ux/facets.md`: kappa per facet recorded; `r20` in Unsorted under `aspect`.
- `domains/ux/scope.md`: status `in use`, 2026-11-26.
- `domains/ux/rounds/round-1/results.md`: fixes and the ending-conditions table.
- `domains/ux/rounds/round-1/review.md`: **new**. Competency questions (T10) and the
  Z39.19 review (T11).
- `domains/ux/rounds/round-1/name-test/`: **new**. Prompt, a fresh reader's guesses and
  the results (T9): 41 of 53 right, 4 wrong; WordNet sense counts.
- `domains/ux/changelog.md`: the operations above.
- `tools/check_domain.py`: **new**. Mechanical checks T1-T6 for a domain (J19's
  recommendation, built for this round).

**Scored ux round 1 with Gemini as the second rater (branch `claude/ux-round-1-gemini`)**.
Gemini 3.8 Flash sorted the 30 round-1 items from `prompt-second.md` alone, run through
strata-models on omarchy. Every facet clears κ ≥ 0.6: aspect 0.92, brief_override 0.92,
detection 0.78, mode 1.00, with six disagreements listed for the fix-up.

- `domains/ux/rounds/round-1/answers/gemini.csv`: **new**. Rater B's 30 answers.
- `domains/ux/rounds/round-1/answers/gemini-raw.md`: **new**. Rater B's whole reply.
- `domains/ux/rounds/round-1/results.md`: rater B's run details, the kappa table and
  the disagreement list.

## 2026-11-25

**Started the ux-research domain (branch `claude/project-thread-l3cp9e`)**. Jonathan
asked to start applying the adopted method (v1) to ux-research. Files go in
`domains/ux/` (J2). The thirteen open decisions follow their recommendations
(J3, J4, J9-J19), as `design/decisions.md` says; the facets are proposed and wait for
Jonathan's choice (process step 4).

- `domains/ux/scope.md`: **new**. Purpose, readers, owner, twelve competency questions,
  out of scope, neighbours, ending conditions (T1-T6, T7 with at most 2 unsorted, T8
  κ ≥ 0.6 by two model families, T10, T11).
- `domains/ux/samples.md`: **new**. 53 build items, 10 bare-facet test items, 30 round-1
  test items, 16 held for round 2, from ux-research at `c742019` (five items moved into the build sample after review, because the draft had drawn on them).
- `domains/ux/harvest.md`: **new**. Term counts over the repo's own 28 docs, synonym sets,
  and seven homonyms (surface, layer, mode, signature, finding, role, source).
- `domains/ux/facets.md`: **new, proposal**. Recommended set A (aspect, brief override,
  detection, mode), three other sets, the build-sample classification and the
  bare-facet test with the changes it caused.
- `domains/ux/changelog.md`: **new**.
- Jonathan chose facet set A on 2026-11-25; `facets.md` now says so, and `glossary.md`
  has 12 more candidates for the facet values (53 in all).
- `domains/ux/rounds/round-1/`: **new**. The 30-item agreement-test kit: `items.csv`, two
  prompts (`prompt-claude.md`, `prompt-second.md`, values in different orders) and a
  README on running the second model family, which Jonathan is setting up on omarchy.
- `tools/rater_kit.py`: **new**. Builds the items file and rater prompts from a domain's
  samples, facets and glossary.
- `tools/kappa.py`: **new**. Cohen's kappa per facet between two raters' CSVs, with the list
  of disagreements.
- `domains/ux/glossary.md`: **new**. 41 candidate entries for the general terms and the
  four modes; facet values wait for the facet choice. Seven label choices are listed at
  the top for Jonathan's veto, the main one being that `surface` means the tonal layer
  (as in strata-react's token names) and `screen` the page being built.

**Recorded Jonathan's six "before the first domain" decisions (branch `claude/project-thread-cfqw9w`)**.
Jonathan asked to be interviewed on the open decisions; he answered one card per
decision in the project thread. Three answers differ from the recommendations, so the
spec and process were edited to match.

- `design/decisions.md`: new "Decided 2026-11-25" table replacing "Needed before the
  first domain". J1 adopt as version 1; J2 files live **centrally** in this repo under
  `domains/<name>/` (recommended: in each repo); J5 κ ≥ 0.6; J6 raters are **two model
  families** (recommended: Jonathan plus a model); J7 build 30-60, test 30 fresh; J8
  **agents approve, Jonathan can veto** (recommended: Jonathan approves everything).
- `design/spec.md`: status now version 1; §1 paths moved from `taxonomy/` in each repo to
  `domains/<name>/` here, with the trade-off against Evans's code-base boundary written
  down; T8 rater rule; G1 and G2 rewritten for agent approval with a veto, noting that
  this departs from Z39.19 §11.3.1.1; `scope.md` Owner field.
- `design/process.md`: status; steps 1, 3, 6, 8, 10, 11, 12, the light version and both
  tables updated for J2, J6 and J8. Step 4 (choosing facets) still names Jonathan, since
  J8 asked about names and changes, not structure.

**Wrote the definitive process and spec (branch `claude/project-thread-cfqw9w`, built on PR #2)**.
Jonathan asked for a process and spec for the taxonomies to be built in other repos,
with a citation backing every decision. Every rule and step now cites a stored file in
`sources/` with a page or section; where the best source is not stored, it says so (⚠).
The branch starts from PR #2's branch because the citations point at the files PR #2
stores, so PR #2 should be merged first.

- `design/spec.md`: **new**. File set and field grammar for `taxonomy/` in each domain
  repo (`scope.md`, `facets.md`, `glossary.md`, `map.md`, `changelog.md`, `patterns/`),
  mapped to SKOS and to the Z39.19 term record; structure rules S1-S6, naming N1-N8,
  definitions D1-D5, contexts C1-C3, governance G1-G7, and tests T1-T14 (mechanical,
  judgement, in use).
- `design/process.md`: **new**. Steps 0-12, from deciding to start to maintenance, with a
  light version and a table of what models and people each do.
- `design/decisions.md`: **new**. Nineteen decisions for Jonathan (six needed before the
  first domain), with recommendations. It absorbs the five open questions in
  `design/README.md` and the nine proposals in `design/source-check-2026-11-25.md`.
- `tools/check_citations.py`: **new**. Checks that every rule and step in the spec and
  process cites an existing stored file (or carries ⚠), and that all links resolve.
- `design/README.md`, `design/templates.md`: marked as superseded in detail by the new
  files; kept for the overview and history.
- `README.md`: links the new files.
- `sources/wan-2024-tnt-llm/README.md`: notes on TnT-LLM's agreement results, read for the
  spec.
- **Changes to earlier claims and proposals**:
  - Kappa target lowered from 0.7 to **0.6** (proposed). TnT-LLM's expert annotators
    reached 0.553 and above 0.6 on its two taxonomies (§5.3.2, Table 2).
  - The **depth cap** ("at most three levels") is dropped: it rested on Berlin 1992, which
    is not stored. Noy and McGuinness's sibling and new-level rules (§§4.2, 4.4) replace it.
  - **Confidence levels** (Alexander's asterisks, not stored) are replaced by a status
    (`candidate`, `approved`, `deprecated`) from Z39.19 §11.1.6.
  - TnT-LLM's authors did "a lightweight human calibration" after generation (§5.3); the
    earlier note said only that the loop has no human in it, which stays true.
- Review fixes (PR #3, Codex): G5 kept a deprecated term's labels on its record *and*
  copied them to the replacement, which T2 would reject; now they stay on the deprecated
  record, which gains a **Replaced by** field. The light version used the whole domain to
  build and then had nothing fresh to test on, and its 20-item agreement test clashed
  with T8's 30; it now holds back a third first, and small samples give an indicative
  kappa only.
- Read for the first time: Z39.19 §11 (construction, testing, maintenance, management
  systems, pp. 90-102), which supplies most of the governance and the error checks.
- Not reachable again: Kundisch et al. 2022 (Augsburg resets the connection, Springer
  serves a JS page, EconStor a bot check). Nickerson 2013, Cohen 1960, Berlin 1992 and
  *A Pattern Language* remain unstored, so the points resting on them are marked ⚠.

**Checked the notes and topic docs against the stored sources (branch `claude/project-thread-sn5nqu`, PR #2)**.
Jonathan asked to use the downloaded sources to inform the research. Each of the 32
stored sources' notes was checked against its text (two scans read by eye), its
**Read** line and the `sources.md` Read column updated, and the topic docs corrected or
extended where the text said more or something different. Design changes are written
as proposals, not applied.

- `sources/*/README.md` (32 folders): notes rewritten from the text with page or section
  references; quotes that were from memory are now checked. Corrections to earlier
  claims:
  - Rosch et al. 1976 did **not** test expertise ("the degree of expertise of subjects
    did not vary systematically"). "Experts name at a finer level" was stated as a
    finding; it is a hypothesis in the paper, with one anecdote.
  - Kwasnik's paradigm is strictly two dimensions, not "two or three".
  - Z39.19 allows singular count nouns where a field's usage is singular (§6.5.1.1), so
    there is no real clash with OBO's singular rule.
  - Hofmeister et al.: the figure is 19%, and abbreviations were no better than single
    letters. Lawrie et al. (2007 version) found abbreviations often as good as words and
    easier to remember; the earlier note gave only half of that.
  - TnT-LLM has no human review in its loop; the review step is an LLM prompt.
  - Medin and Ortony: the painted-raccoon example is Keil's, not theirs.
  - Gruber's design criteria (clarity, coherence, etc.) are from his 1995 paper, not 1993.
  - PMEST is in *Colon Classification* (6th ed., rule 05501) and absent from the 1937
    *Prolegomena*; the three planes are in neither stored edition.
  - Feitelson et al.'s 334 vs 234 subjects: both right (all experiments vs main survey).
  - Denton's page shows no licence; "reportedly CC BY 4.0" is unconfirmed.
- New findings worked into the topic docs:
  - `01-structures.md`: Kwasnik's "premature hierarchy" test (a "miscellaneous" box),
    and her warning that facets are hard to add later.
  - `02-how-minds-categorise.md`: the basic-level correction above, and Medin and
    Ortony's "essence placeholder" that defers to experts.
  - `03-naming.md`: Z39.19 abbreviation and plural rules, the Hofmeister and Lawrie
    figures, Meszaros and Doble's guess-the-name test, and Ranganathan's 1937 Canons of
    Terminology (Currency, Reticence, Enumeration, Context).
  - `04-vocabularies-and-ontologies.md`: OntoClean's other two pitfalls (constitution
    and "can be" taken for is-a). Its own worked example treats *Agent* as a role. Also
    the OBO Foundry's orthogonality and term composition, and the fact that
    `exactMatch` is transitive.
  - `05-building-and-testing.md`: what TnT-LLM and Clio actually do, and constant
    comparison from grounded theory.
  - `07-limits-and-politics.md`: Star and Griesemer's definition and four types of
    boundary object, and Hjørland's four approaches.
  - `08-pattern-languages.md`: Meszaros and Doble's mandatory elements and naming
    patterns. Alexander's 1971 rejection of his own method. Gabriel's "The Failure of
    Pattern Languages": Alexander judged the language did not change what got built,
    and turned to the process.
- `design/source-check-2026-11-25.md`: **new**. It lists what this pass confirms in the
  design and nine proposed additions, none adopted. Examples: test the facet list early;
  a Reticence rule for names; abbreviations as aliases; an owner per glossary; define
  "agent" first; prefer `closeMatch`; keep the procedure light. It is linked from
  `design/README.md` and `README.md`.
- `sources/*/`: the IEKO pages' `.md` text was re-extracted, because the first
  extraction ran each table-laid page onto a few lines.
- `sources.md`: the Read column was updated for the 32 checked sources. 28 rows remain
  "not read", all for sources with no stored copy.

**Downloaded copies of the sources (branch `claude/project-thread-sn5nqu`)**.
The coordinator asked for full copies of every source from the first pass, now that the
project has a cloud environment that can reach publisher and preprint hosts; Jonathan had
said storing papers and books is fine as the repo is private. 32 of 65 sources now have a
stored copy, most with extracted text. Only legitimately free copies were taken (open
access, author or repository copies, course reading lists, public-domain and Digital
Library of India scans); Internet Archive loans and anonymous uploads of in-copyright
books were left alone.

- `sources/*/`: 38 files (plus 24 figure images) added across 32 folders (PDFs or saved HTML pages, plus OCR text
  for the Wilkins 1668 and Ranganathan scans). Beside each PDF or page, a `.md` holds its
  extracted text for searching; the original file is the authority. Medin and Ortony 1989
  and Star and Griesemer 1989 are image scans with no text layer, so they have no `.md`.
- `sources/*/README.md`: the **Stored here** and **To fetch** lines of those 32 folders
  now name the files and where each came from. The notes themselves were written before
  the copies were stored and have **not** been re-checked against them yet.
- Corrections: the Lawrie copy is the 2007 journal extension, not the ICPC 2006 paper;
  the Ranganathan copy is the 1937 first edition, not the 1967 third; the Hofmeister
  copy is the SANER 2017 paper (a longer EMSE 2019 version exists); `hjorland-2017-
  classification/`'s URL pointed to the IEKO *knowledge organization* article, and the
  stored copy is the IEKO *classification* article.
- Review fixes (PR #2, Codex): the *Colon Classification* OCR is the 6th edition (1960,
  1969 reprint), not 1933 as the Internet Archive catalogues it; renamed to
  `ranganathan-1960-colon-classification-6th-ed.ocr.txt`. The saved pages for Alexander
  1965, Noy and McGuinness, and IEKO "Classification" now carry their figures in an
  `img/` folder beside them, with references rewritten to point there.
- `sources.md`: new **Stored** column (yes / part / blank).
- `to-fetch.md`: rewritten. 9 items obtained and removed; 24 remain. Free copies found
  for Nickerson et al. 2013 (Augsburg postprint) and Usman et al. 2017 (ScienceDirect)
  but those servers refused this container, so they are listed with links to open in a
  browser.
- Not reachable from this container (site-level bot blocks or resets, not the network
  policy): opus.bibliothek.uni-augsburg.de, link.springer.com PDFs, dl.acm.org and
  cacm.acm.org, sciencedirect.com, aisel.aisnet.org, econstor.eu, philarchive.org,
  ideals.illinois.edu item pages (bitstreams worked), wordnet.princeton.edu,
  researchgate.net, tandfonline.com, web.archive.org. The Rosch 1978 course copy used in
  the first pass now returns 404.

**First pass: literature review and a candidate system (branch `claude/project-thread-jyv2l9`)**.
Jonathan asked for the best research on taxonomy and naming, starting from an ELI5 and
going deep, laid out like `prompts` (sources, then topic docs, then our own design), with
a list of paywalled works to fetch, and a look at Alexander's *A Pattern Language*. The
container's network policy blocked downloads from every publisher and preprint host, so
no raw copies are stored yet; open sources were read through a web reader instead.

- `README.md`, `eli5.md`: **new**. Map of the repo; taxonomy from zero in six levels.
- `01-structures.md` to `08-pattern-languages.md`: **new** topic docs.
- `design/README.md`, `design/templates.md`, `design/first-look.md`: **new**. The candidate
  system (facets, SKOS-style glossary, bounded contexts, tested build method, pattern
  layer), its templates, and observations on the prompts and ux-research repos.
- `sources/` (65 folders), `sources.md`, `to-fetch.md`: **new**.
- Read online: Rosch 1978 (to p.15), Alexander 1965, Kundisch et al. 2022, Feitelson et al.
  2020 and the 2024 replication, Schober et al. 2009, Seppälä et al. 2017, Guarino and
  Welty (OntoClean), Noy and McGuinness, SKOS Reference, Evans's DDD Reference, Denton
  2003, ISKO "Facet analysis" (most in part).
- Not reached: Nickerson et al. 2013 (paywalled; its ending conditions are given from
  prior knowledge and marked), Furnas et al. 1987 full text (only the abstract, which is
  cut before its figure), Kwasnik 1999 (the IDEALS item has no fetchable PDF link),
  Meszaros and Doble (hillside.net refuses automated fetches). Everything else is in
  `to-fetch.md`.
