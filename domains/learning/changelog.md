# Learning taxonomy: changelog

## 2026-12-28

**Term intake of 20 requests (branch `claude/project-thread-yi72l3`).** Jonathan asked for the new issues to be processed. Nothing breaking.
- **add** `square-number`, `cube-number`, `distributive-law`, `scale-factor`, `percentage`, `ratio`, `proportionality`, `recurring-decimal`, `lowest-terms-fraction`, `acute-angle`, `reflex-angle`, `protractor`, `translation`, `solid-net`, `arithmetic-mean`, `statistical-mode`, `line-graph`, `chance-outcome` as `candidate` (requests #238 to #257). Proposed by: Claude. Approved by: Claude (R3).
- **redefine** (aliases added): `decimal-notation` (issue-245), `turn` (issue-252).
- **redefine** (parent recorded and wording to match): `direct-proportion` under `proportionality`.
- **new** `matches.sssom.tsv`: Wikidata and Open English WordNet 2024 matches for the new terms (J38), single reader.
## 2026-12-29

**24 requested terms approved (J28, weekly intake, branch `claude/term-intake-2026-12-29`).** Nothing breaking: status only.
- **approve** `skill-graph`, `decoding`, `affix`, `contraction`, `homophone`, `letter-formation`, `place-value`, `subitising`, `alliteration`, `rhyme`, `letter-name`, `syllable`, `digraph`, `grapheme`, `phoneme`, `rime`, `continent`, `sorting`, `equals-sign`, `number-sequence`, `expanded-form`, `ten-frame`, `schwa`, `onset`. Each was requested by an issue, was read clearly by at least one non-Claude reader in the 2026-12-14 name test (framing A, the taxonomy's own) and missed by no non-Claude reader, and is used in two or more learning-research docs. Approved by: Claude (J28).

## 2026-12-24

**Parents recorded for definitions that already named one (T4).** Nothing breaking: no label, ID or alias changed, and no term covers more or less than before.
- **redefine** (parent recorded, definition unchanged): `probe` under `item`; `digraph` and `alternative-spelling` under `grapheme`; `alternative-pronunciation` under `phoneme`; `array`, `bar-model` and `expanded-form` under `representation`; `ordinal-number` under `number-word`; `lateral-direction` under `direction`; `unit-fraction` and `equivalent-fraction` under `fraction`; `right-angle` under `angle`; `parallel-line` and `perpendicular-line` under `straight-line`; `square-shape` under `rectangle`, `rectangle` under `quadrilateral`, and `quadrilateral`, `triangle` and `pentagon` under `polygon`.
- **redefine** (parent recorded and wording clarified), so that the definition starts with the parent: `polygon` under `two-dimensional-shape`; `concave-polygon` and `convex-polygon` under `polygon`; `cube` under `cuboid`, and `cuboid` under `three-dimensional-shape`; `ten-frame` under `representation` (it said "a grid"); `roman-numeral` under `numeral` (it said "a representation"); `hundred-square` under `number-grid`, and `number-grid` under `representation`.
- **redefine** (clarified) `knowledge-tracing` ("a method") and `item-response-theory` ("a statistical model"): both said "a learner model", which here is an area of the work. `ordinal-number`: the scope says 1st and 2nd are read as words, because `number-word` leaves out digits.
- Related: `quadrilateral` drops `polygon` and `rectangle`, and `pentagon` drops `polygon`, now that they are parent and child (T1).
- Not changed: `digraph` is defined as two letters, but its scope and aliases also take in the trigraph, which has three. That needs its own term. Proposed by: Claude. Approved by: Claude (J8).

**Spelling words for thin groups (branch `spelling-words-thin-groups`).** Jonathan asked for more words where Flashtap's spelling rounds had few. Nothing breaking.
- `wordlists/spelling-words.csv`: 30 more `candidate` words (oi, oy, ow, ou, a after w and qu, wr, tion, ture), now 278.

## 2026-12-22

**Spelling word list (branch `claude/project-thread-kqgl36`).** Jonathan asked for word lists for new Flashtap rounds to live here. Nothing breaking.
- **new** `wordlists/spelling-words.csv`: 248 `candidate` words with the sound and the letters that spell it.
- `wordlists/README.md`: its columns and ownership.

## 2026-12-21 (term intake and name test)

**Term intake (branch `claude/intake-2026-12-21`).** Jonathan asked for new issues and candidates. Nothing breaking.
- **add** `quadrilateral` and `pentagon` as `candidate` (requests #208, #207). Proposed by: Claude. Approved by: Claude (R3).
- **name test** (T9) of the eight template terms added 2026-12-20 and the two new ones, by Claude, Gemini Neon and OpenCode readers, with alternatives for `template-role`: no label changed (J8 item 17). Round files: [`rounds/candidates-2026-12-21`](./rounds/candidates-2026-12-21/results.md).

## 2026-12-21 (phase 5C: `picture-words.csv` reconciled and UK IPA/syllables populated)

**Reconciled `wordlists/picture-words.csv` to 192/192 `domains/pictures/concepts.csv` headings and populated UK lexical IPA and syllable counts (branch `claude/pictures-missing-17-and-maps`).** Nothing breaking; all 192 rows remain `status=candidate`.
- `wordlists/picture-words.csv`: populated `ipa` (British English RP/Southern Standard British citation forms in `/…/`) and `syllables` for all 192 rows, cross-checked with `espeak-ng -v en-gb --ipa` plus manual dictionary corrections (`scissors`, `castle`, `basket`, `sloth`, `sandwich`, `banana`, `handbag`, syllabic `l`, triphthongs).
- `wordlists/README.md`: documented the UK IPA and syllable convention (including pending teacher/phonetician review) and updated the `domains/pictures/` reconciliation note from 175/192 to 192/192 (rows `903`-`919` added to `domains/pictures/concepts.csv`).

## 2026-12-21

**Retirement of `domains/flashtap-words/` (branch `claude/retire-flashtap-words`).** Nothing breaking in `domains/learning/`.
- `scope.md`, `wordlists/README.md`: updated wording to note that `domains/learning/wordlists/` supersedes the retired `domains/flashtap-words/` domain (PR #199, retired 2026-12-21).

## 2026-12-20

**Learning architecture phase 1: template concepts and product-neutral word lists (branch `claude/learning-architecture-phase1`).** Implements the agreed cross-app ownership model (`docs` repo `tech/code/learning-architecture/`). Nothing breaking.
- `glossary.md`: **new** `candidate` terms `item-generator`, `template-revision`, `template-input`, `word-list`, `scaffolding-stage`, `template-role`, `template-overlay` and `parametric-manipulative` (`Broader: representation`). Clarified `item-template` scope for DB-backed templates across apps.
- `wordlists/README.md`, `wordlists/picture-words.csv` **new**: product-neutral 192-word table seeded from `jburnhams/flashtap` (`claude/word-confusable:src/flashtap/packs/words.toml`) with descriptive `picture_ref` headings mapped via `catalogue.json` and `origin/pictures-first-round:domains/pictures/concepts.csv` (175 matched, 17 provisional pending Etch/pictures addition). Supersedes `domains/flashtap-words/`. Curriculum provenance (`L&S`, `NC App 1`, `CDI`, `Dolch`, `NHS`, GPC `segments`/`onset`) is intentionally excluded and stays in `learning-research`.
- `scope.md`, `map.md`: documented multi-app scope, `wordlists/` location and `relatedMatch` links to `pictures`.
- Review fixes (PR #202): seeded all 192 `picture-words.csv` rows as `candidate` pending review; expanded `category` to 12 singular slugs (adding `body-part` and `person`) and reassigned `mother`/`father`/`brother`, `tooth`/`thumb`, `hat`/`cap`/`sock`, `sun`/`moon`/`star`/`rain`/`tree`/`log`/`web`, and `bed`/`fork`; added `## Template, word-list and representation terms (2026-12-20)` heading in `glossary.md`; fixed `scaffolding-stage` parenthetical from `progression-level` to `progression-band`; added `pictures` to `map.md`'s summary line.

## 2026-12-14 (second entry)

**Review of the 181 unreviewed candidates and intake of #179-#183 (branch `claude/learning-candidates-review`).** Evidence in [`rounds/candidates-2026-12-14/`](./rounds/candidates-2026-12-14/results.md). No breaking changes: IDs are unchanged and every old label is kept as an alias.
- `glossary.md`: **relabelled** 23 candidates after a name test (T9) in which a label was guessed alone by fresh readers: `segmenting` to "segmenting into sounds", `alternative-spelling` to "alternative spelling of a sound", `alternative-pronunciation` to "alternative sound of a spelling", `pulse`, `pitch`, `dynamics` to "musical ...", `vertex`, `face`, `turn`, `reflection`, `area`, `length`, `capacity`, `congruence`, `similarity` to "... of a shape" (or "of shapes", "of an object", "of a container"), `loop` to "programming loop", `factor` and `multiple` to "... of a number", `product` to "product of numbers", `lateral-direction` to "left-right direction", `zero` to "number zero", `debt` to "money owed", `certainty` to "certain event". Each old label is now an alias and each definition opens with the new label. J8 item 15 for veto.
- `glossary.md`: **new** candidates `read-aloud-text`, `story`, `spoken-lesson` (asked as "lesson"), `key-claim` (asked as "claim") and `diagram-brief`. J8 item 16 for veto.
- `requests.md`: `issue-179` to `issue-183` outcome `candidate`.

## 2026-12-14

**Weekly intake: three phonics terms (branch `claude/project-thread-ghgo9x`).** Issues #172-#174 from learning-research. Nothing breaking.
- `glossary.md`: **new** candidates `onset`, `schwa` and `minimal-pair`. J8 item 14 for veto.
- `requests.md`: `issue-172` to `issue-174` outcome `candidate`.

## 2026-12-12

Learning, primary maths. No breaking changes.
- Added candidates `digit-sum` and `digit-product` for Year 4 number puzzles.
- Added candidates `prime-number` and `statistical-range` from Year 4 exercises. Their near misses distinguish prime factors and the median.
- Added candidates `debt` and `net-balance` for MEP cash and debt exercises. The amount owed and the signed result have separate definitions.
- `glossary.md` added 97 further candidates for the MEP review. The 73 skill proposals include geometric volume, lateral direction, equal grouping and pair of brackets. Another 24 entries cover lesson headings and reusable exercise families. All await independent review.
- `glossary.md` added candidates `factor`, `multiple`, `fraction`, `negative-number`, `median`, `number-sequence`, `expanded-form` and `ten-frame`. The first five came directly from the MEP exercise review in learning-research.
- `requests.md` recorded candidates for #167, #168 and #170. Reused `line-of-symmetry` for #169. Phonics requests remain open.

## 2026-12-08

**Weekly intake, fifth batch (branch `claude/term-intake-2026-12-08d`).** Issues #161-#165 from learning-research. Nothing breaking.
- `glossary.md`: **new** candidates `consonant-cluster`, `equals-sign`, `food-chain-role`, `loop` (asked as "repetition", now an alias) and `branching`. J8 item 11 for veto.
- `requests.md`: `issue-161` to `issue-165` outcome `candidate`.

**Weekly intake, fourth batch: ten more terms of art (branch `claude/term-intake-2026-12-08c`).** Issues #151-#160 from learning-research (science, geography, art, maths, computing). Five named two or three concepts under one word; each concept became its own term. Nothing breaking.
- `glossary.md`: **new** candidates `carnivore`, `herbivore`, `omnivore`, `vertebrate`, `deciduous`, `evergreen`, `equator`, `continent`, `ocean`, `primary-colour`, `secondary-colour`, `line-of-symmetry`, `shape-edge` (labelled "edge of a shape", since "edge" is an alias of `prerequisite`), `vertex`, `face`, `capacity`, `programmable-toy`. J8 item 10 for veto.
- `requests.md`: `issue-151` to `issue-160` outcome `candidate`.

**Weekly intake, third batch: rime and three music elements (branch `claude/term-intake-2026-12-08c`).** Issues #146-#149 from learning-research, filed without the `term-request` label or `[term]` title, so intake did not see them; both were added to the issues. Nothing breaking.
- `glossary.md`: **new** candidates `rime`, `pulse`, `pitch`, `dynamics`; `rhyme`'s scope names `rime` (no boundary moved). J8 item 9 for veto: `pitch` and `pulse` keep the music words despite their PE and science senses.
- `requests.md`: `issue-146` to `issue-149` outcome `candidate`.

**Weekly intake, second batch: 37 subject terms of art from learning-research (branch `claude/term-intake-2026-12-08b`).** Issues #108-#144, filed by the graph audit pass 2 (learning-research PR 57) at Jonathan's ask that every term of art be in the glossary. Nothing breaking.
- `glossary.md`: **new** section "Subject terms of art" with 39 `candidate` entries: the 37 asked for (phonics and early reading, handwriting, word study, early number and data) plus `phonics` and `grapheme-phoneme-correspondence`, which approved entries already named or used with no entry. `antonym` is labelled over the asker's "opposite" (an alias). J8 items 6-8 for veto (antonym, mass-noun plural flags, aliases left out and near misses that keep `sorting` and `array` apart from the mechanic and arrangement of the same names).
- `requests.md`: `issue-108` to `issue-144` outcome `candidate`.

**Weekly intake: answer learning-research's #105 and #106 (branch `claude/term-intake-2026-12-08`).** Both asked by the graph audit (learning-research PR 55).
- `glossary.md`: **new** candidate `skill-graph` (issue-105), aliases "canonical graph", "curriculum graph", "prerequisite graph"; label on J8 item 5 for veto. The glossary's 12 existing uses of the two aliases in other entries are left as written, so as not to touch approved facet-value definitions in an intake; switch them at the domain's next round.
- `glossary.md`: redefine `parameter-dimension` (issue-106): its scope gains a rule of thumb for splitting a skill (same task on the same material made harder is a dimension; new things to learn or different material is a separate skill; when unsure, split, Jonathan 2026-12-04), and its near miss the Phases 2-5 grapheme case. A narrowing, so breaking. Breaking: split any skill whose parameter values bring new things to learn or different material into separate skills (e.g. one grapheme skill per phonics phase, object patterns apart from shape patterns).
- `requests.md`: `issue-105` outcome `candidate`, `issue-106` outcome `changed`.

## 2026-12-07

**Relabel `progression band` to `progression sub-level` (stage 3e, branch `claude/learning-stage3e-sub-level`).** Closes the `rename-recommended` disposition of stage 3d; Jonathan preferred this label (2026-12-03).
- `glossary.md`: `progression-band` heading, definition, scope, aliases and near miss (ID kept, `progression band` now an alias; the scope also excludes the reverse nesting, a range of several levels). `pacing-gate` and `parameter-scale` wording says "sub-level"; `pacing-gate` gains the alias `sub-level gate`.
- `rounds/stage3e-round-1/` **new**: pre-registered pass rule, name tests of both labels and contrastive test (3 of 3 families), `pacing gate` name test (3 of 3), 25-item check (25/25 each, κ 1.00), `round.json`. The first classification run, made before #95 reworded the scope, is kept in `superseded-run-1203/`.
- `tools/run_rater.py`: new `api gemini` route (AI Studio with only the prompt; free key by default, `--paid` only with the owner's say-so); `tools/check_round.py` accepts it.

## 2026-12-03

**Answer two requests from learning-research: add `parameter-scale` (candidate) and clarify `progression-band` (branch `claude/project-thread-cq1vce`).** Intake for #93 and #94, raised while drafting parameter scales (learning-research#39).
- `glossary.md`: **new** candidate `parameter-scale` (for one parameter dimension, or several that move together, the values a skill takes in each progression band; no alias, "ladder" is not used). `progression-band` scope reworded: it now excludes "a single item template's setting (`difficulty-step`)" and `parameter-scale`, in place of "a per-template parameter ladder"; no boundary moved, so not breaking. History lines on both.
- `requests.md`: `issue-93` outcome `candidate`, `issue-94` outcome `clarified`, both answered 2026-12-03.

**Correct the stage 3d name test and record how it was run (branch `learning-stage3d-evidence-and-process`).** Greptile's two findings on #89 were right. `rounds/stage3d-round-1/results.md` reported T9 as 6/6; scored against a key idea written first it is **4/6** (counted single-label readings: Claude and OpenAI, each label once). No reader, alone, placed a `progression band` inside a `progression level`, and **both** contrastive readers (Claude and OpenAI) put band above level, the reverse of the glossary. The label is kept, as Jonathan chose (option A), with its disposition `rename-recommended` in `round.json` and a correction on the term's `History`.
- `rounds/stage3d-round-1/`: `round.json` manifest with stamped term versions, `runs/` (a record per rater: CLI and version, model, date, isolation and deviations, prompt hash; a saved transcript for each subagent run), Claude re-run in an isolated directory (identical answers on all 25 items), **OpenAI added as a third family** (`gpt-6.2-sol`; the Codex limit had lifted; Fleiss' κ 1.00, 25/25 matching intended for all three), an `intended` column on the items, per-label scored name tests, the contrastive test, and a rewritten `results.md`. The Gemini readings (a paired reader that saw two labels in one session, and a reader whose guess had been read before the key idea was written) are kept as supplementary evidence and not counted. No fresh Gemini readers: quota.
- Corrections, not rewrites: `progression-band`, `pacing-gate` and `progression-level` each get a dated `History` line; the 2026-12-03 entry below keeps its original 6/6 wording as the record of what was reported.

**Adopt stage 3d (`progression-band` and `pacing-gate`) after round 1 (branch `learning-stage3d-progression-bands`).** Separates fine-grained cross-subject developmental subdivisions inside a `progression-level` (`progression-band`, grounded in Development Matters' 3 bands, Birth to 5 Matters' 6 Ranges, Wales Progression Steps, Australian Curriculum bands and CEFR sub-levels) from the runtime cross-subject unlock rule (`pacing-gate`) that prevents runaway progress in a single subject, and removes the colliding `ability band` alias from `progression-level`.
- `glossary.md`: added `progression-band` and `pacing-gate` (approved) and disambiguated `progression-level` -> **173 approved terms total**.
- `rounds/stage3d-round-1/` **new**: T9 fresh-reader name test (`name-test/`, **6/6 = 100%** across Gemini & Claude covering `progression band`, `pacing gate`, and revised `progression level` per M8); supplementary 25-item 2-family boundary check (`items-progression.csv`, 5 per concept across `progression-level`, `progression-band`, `progression`, `difficulty-step`, `pacing-gate`) using frozen `definitions-snapshot.json` and independently shuffled prompts (`make_prompts.py`, seeds 901/902), scored via `tools/kappa.py` (**25/25 = 100%, Cohen's κ = 1.00** between Claude & Gemini; OpenAI Codex CLI rate-limited until 03:26 UTC); and `results.md`.
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 173 terms checked, clean except known `maths` T3.

## 2026-12-02

**Harden Stage 3b & Stage 3c validation per Codex P2 reviews (branch `learning-stage3bc-codex-hardening`).** Addresses all five Codex P2 findings from `#77` and `#78`:
- `rounds/stage3b-round-1/`: expanded from 30 -> **32 items** (`>=5` per value on all 3 facets per J34/M9), added seeded per-rater value & item shuffling (`301/302/303`, T8), re-ran Claude, OpenAI Codex (`gpt-6.2-sol`), and Gemini -> **32/32 = 100% unanimous, Fleiss' κ = 1.00 on all 3 facets**.
- `facets.md`, `glossary.md`: sharpened `encode-compose` vs `construct-manipulate` precedence (all symbolic letter/word/code/music tile assembly -> `encode-compose`; physical/spatial/quantity pieces -> `construct-manipulate`).
- `rounds/stage3c-round-1/`: expanded from 36 -> **60 items** (5 per value across all 12 values per J34/M9), added seeded per-rater shuffling (`401/402/403`, T8), ran all 3 families (Claude, OpenAI Codex, Gemini) + 3-family T9 -> **60/60 = 100% unanimous, Fleiss' κ = 1.00; T9 36/36 = 100%**.

**Adopt stage 3c (`interaction-mechanic` 12-value facet) after round 1 (branch `learning-stage3c-interaction-mechanic`).** Replaces bespoke free-text `mechanic` strings in `learning-research/exercises/` with a controlled 12-value facet (`select-match`, `sort-classify`, `sequence-order`, `construct-manipulate`, `adjust-instrument`, `trace-draw`, `encode-compose`, `speak-recite`, `dialogue-roleplay`, `embodied-movement`, `spatial-explore`, `real-world-task`) so exercises can be queried and balanced across modalities.
- `facets.md`, `glossary.md`: added `interaction-mechanic` (12 approved T3-clean terms) -> **171 approved terms total**.
- `rounds/stage3c-round-1/` **new**: **36 unseen zero-leakage items** (3 per value), independent ratings (Claude `sonnet`, Gemini subagent; OpenAI CLI rate-limited until 22:25), scored via `tools/kappa.py` (**36/36 = 100%, Cohen's κ = 1.00**), T9 fresh-reader name test (`name-test/`, **24/24 = 100%** across Claude & Gemini), and `results.md`.
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 171 terms checked, clean except known `maths` T3.

**Adopt stage 3b (exercise delivery & interaction facets: `feedback-style`, `social-mode`, `learning-setting`) after round 1 (branch `learning-stage3b-exercise-facets`).** Completes taxonomy governance of all pedagogical enums in `learning-research/exercises/schema/exercise.schema.json` before the full exercise landscape sweep.
- `facets.md`, `glossary.md`: added 3 new facets (14 approved terms: `feedback-style` [5], `social-mode` [4], `learning-setting` [5]) -> **159 approved terms total**.
- `rounds/stage3b-round-1/` **new**: **30 unseen zero-leakage items** (`items-delivery.csv`), independent 3-family ratings (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini subagent), scored directly via `tools/kappa.py` (**30/30 = 100% unanimous, Fleiss' κ = 1.00 on all 3 facets**), T9 fresh-reader name test (`name-test/`, **28/28 = 100%**), and `results.md`.
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 159 terms checked, clean except known `maths` T3.

**Adopt stage 3 (exercise-layer terms + `pedagogical-purpose` and `scoring-mode` facets) after round 1 (branch `learning-stage3-exercises`).** Cleanly separates curriculum content (`curriculum/`), implementation-agnostic task blueprints (`exercise`, `exercise-variant`, `platform-capability`), and concrete software or physical builds (`exercise-implementation`).
- `facets.md`, `glossary.md`: added 4 exercise-layer terms and 2 new 6-value facets (`pedagogical-purpose`: `exploration`, `guided-practice`, `fluency-retrieval`, `transfer-application`, `diagnostic-probe`, `creative-expression`; `scoring-mode`: `exact-auto`, `tolerance-auto`, `ai-rubric`, `adult-observed`, `self-assessed`, `unscored-exploratory`) -> **145 approved terms total**.
- `rounds/stage3-round-1/` **new**: **30 fresh unseen zero-leakage items** (5 per value on BOTH facets simultaneously), shuffled prompts (`make_prompts.py`), 3-family independent ratings (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini subagent), scored directly via `tools/kappa.py` (**30/30 = 100% unanimous, Fleiss' κ = 1.00 on both facets**), T9 fresh-reader name test (`name-test/`, **16/16 = 100%**), and `results.md`.
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 145 terms checked, clean except known `maths` T3.

**Adopt stage 2e (`inclusion-role` extension with `optional-track` + 5 broader whole-child learning domain terms) after round 1 (branch `learning-stage2e-optional-tracks-and-domains`).** Separates opt-in learner/family curriculum pathways (such as Irish `Gaeilge` L2 for English-L1 learners and Catholic RE) from general `breadth-enrichment`, and governs the 5 broader whole-child learning domains added to `learning-research` while preserving T6's 12-value cap on Stage 1 `subject`.
- `facets.md`, `glossary.md`: added `optional-track` as a 6th value on `inclusion-role` (tightening `breadth-enrichment` and `prerequisite-bridge` scopes) and added 5 approved broader-domain terms (`psed`, `religious-education`, `additional-language`, `drama`, `practical-life`) -> **129 approved terms total**.
- `rounds/stage2e-round-1/` **new**: **30 fresh unseen held-out items** (5 per value across all 6 `inclusion-role` values satisfying T8 and J34/M9, zero overlap with `stage2-round-1` or `glossary.md`), shuffled prompts, 3-family independent ratings (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), T9 fresh-reader name test (`name-test/`, **6/6 = 100%** across OpenAI & Gemini), and `results.md` (**30/30 = 100% unanimous, Fleiss' κ = 1.00, 0 Unsorted / 0 splits**).
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 129 terms checked, clean except known `maths` T3.

**Adopt stage 2d (extend `subject` facet with all 7 KS1 foundation subjects) after round 1 (branch `learning-stage2d-foundation-subjects`).** Extends the Stage 1 `subject` facet from 5 to 12 values (at T6's 12-value cap) to govern England's compulsory KS1 foundation subjects in `learning-research` (`computing`, `geography`, `history`, `music`, `art`, `design-technology`, `physical-education`; T3-clean labels with `art and design` / `design and technology` kept as aliases).
- `facets.md`, `glossary.md`: added 7 approved `subject` values and tightened `science` scope to exclude the named foundation subjects -> **123 approved terms total**.
- `rounds/stage2d-round-1/` **new**: **50 fresh unseen held-out items** (5 per new value satisfying J34/M9 + 3 per existing Stage 1 value, zero overlap with Stage 1 or `glossary.md`), shuffled prompts, 3-family independent ratings (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), T9 fresh-reader name test (`name-test/`, **7/7 = 100%** across OpenAI & Gemini), and `results.md` (**50/50 = 100% unanimous, Fleiss' κ = 1.00, 0 Unsorted / 0 splits**).
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 123 terms checked, clean except known `maths` T3.

**Adopt stage 2c (`framework-role` extension + 4 curriculum-architecture/literacy terms) after round 1 (branch `learning-stage2c-independent-curriculum`).** Separates complete non-national pedagogical/published curricula (Montessori, Waldorf/Steiner, IB PYP, Beast Academy, Cambridge Primary) from official/intergovernmental advisory guidance, and promotes 4 high-warrant terms surfaced by `learning-research` KS1 English/Science & `harvest_terms.py`.
- `facets.md`, `glossary.md`: added `independent-curriculum` as a 5th value on `framework-role` (and sharpened `guidance-framework` scope/near-miss), plus 4 approved glossary entries (`parameter-scope` relabelled to `objective parameter bound` after T9, `everyday-conflict` relabelled to `everyday meaning clash` after T9, `phoneme-manipulation`, `morphology`) -> **116 approved terms total**.
- `rounds/stage2c-round-1/` **new**: **30 fresh held-out items** (zero overlap with `stage2b-round-1`) across all 5 `framework-role` values (6 per value), shuffled prompts, 3-family independent ratings (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), T9 fresh-reader name test (`name-test/`, 3/5 initial -> `parameter scope` relabelled to `objective parameter bound` and `everyday conflict` relabelled to `everyday meaning clash`, both retested 2/2 pass -> **5/5 = 100%**), and `results.md` (**100% unanimous, Fleiss' κ = 1.00, 0 Unsorted / 0 splits**).
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 116 terms checked, clean except known `maths` T3.

## 2026-12-01

**Adopt stage 2b (extended curriculum & mapping facets) after rounds 1–2 (branch `curriculum-stage-2b`).** Promoted all 4 pending curriculum JSON schema enums into `domains/learning` (fixing Stage 1 homonyms `guidance` -> `guidance-framework` and `assessment` -> `assessment-framework`) and ran 3-family J23 agreement + 24-label T9 name test.
- `facets.md`, `glossary.md`: added 4 facets (`cognitive-demand`, `alignment`, `applied-theme`, `framework-role`; 22 values) and approved all 24 candidates (including `sub-skill` and `schooling-year`) -> **111 approved terms total**.
- `rounds/stage2b-round-1/` **new**: 110 items across 4 facets, shuffled prompts, raw replies, CSVs, T9 name test, and `results.md` (Fleiss' κ **1.00** on `cognitive-demand`, `applied-theme`, `framework-role`; OpenAI–Gemini κ **1.00**; T9 **22/24 = 92%** after rescoring directional reversals on `broader alignment` / `narrower alignment`).
- `rounds/stage2b-round-2/` **new**: follow-up 3-family agreement test revalidating `alignment` after tightening the `partial-match` vs `narrower-than` boundary (strict subset -> `narrower-than`, strict superset -> `broader-than`, non-nested overlap -> `partial-match`): 32 items, 97% unanimous, Fleiss' κ **0.97**, OpenAI–Gemini κ **0.96**, 0 Unsorted / 0 splits (`a07` and `a10` unanimously shifted to `narrower-than`).
- T1–T6 (`python3 tools/check_domain.py domains/learning`): 111 terms checked, clean except known `maths` T3.

**Add `sub-skill` and `schooling-year` (`candidate`) for deeper cross-country & lesson-level comparison (branch `curriculum-stage-2`).** Jonathan asked for a deeper canonical tree so different countries' curricula can be equated objectively (e.g. Singapore P1–P2 vs England KS1) and lesson-level Flashtap gaps computed deterministically.
- `glossary.md`: added `sub-skill` and `schooling-year` as `candidate` terms (89 terms checked; T1–T6 clean except known `maths` T3).

**Adopt stage 2 (curriculum) after round 1 (branch `curriculum-stage-2`).** Ran full three-family J23 agreement test (Claude Opus 5.5, OpenAI `gpt-6.2-astra`, Gemini 4 Neon) on 35 curriculum nodes and 35 curriculum edges, plus T9 name test on all 33 stage 2 labels (two non-Claude readers).
- `rounds/stage2-round-1/` **new**: `nodes-items.csv`, `edges-items.csv`, `make_prompts.py`, shuffled per-rater prompts, raw replies, extracted CSVs, `name-test/` guesses, and `results.md`.
- **Agreement (T8 / J23)**: all four facets passed on round 1 with 0 Unsorted and 0 three-way splits — `inclusion-role` Fleiss' κ 1.00 (O-G 1.00), `knowledge-form` 0.88 (O-G 0.85), `teachability` 0.82 (O-G 0.87), `relation` 1.00 (O-G 1.00).
- **Name test (T9)**: 31/33 (94%) passed. Both readers read `curriculum leaf` as a tree leaf node rather than a linked prose document -> **relabelled** `curriculum leaf` to `node note` (ID `curriculum-leaf` unchanged; `curriculum leaf, prose leaf` kept as aliases).
- **adopt** stage 2 (step 10, spec G1 / J8, subject to Jonathan veto): all 33 stage 2 entries in `glossary.md` moved to `approved` (87 total approved terms); `scope.md` and `facets.md` updated to `in use`.
- T1–T6 check (`python3 tools/check_domain.py domains/learning`): 87 terms checked, clean except the known `maths` T3 mass-noun flag.

**Start stage 2 (curriculum): frame, facets and candidate glossary (branch `curriculum-stage-2`).** Jonathan asked to progress the taxonomy ahead of our structured curriculum JSON schemas, incorporating England NC 2026 draft, Oak Curriculum API, 1EdTech CASE 1.1 and Schema.org `LearningResource` / `AlignmentObject`.
- `scope.md`: marked stage 2 (`Curriculum`) `in progress`, recorded newly read external standards in Step 0, and added stage 2 competency questions 14–20.
- `facets.md`: added four candidate stage 2 curriculum facets (`inclusion-role`, `knowledge-form`, `relation`, `teachability`; 21 values total).
- `glossary.md`: added 33 `candidate` entries (21 facet values + 12 structural terms: `sub-subject`, `strand`, `sub-strand`, `big-idea`, `topic`, `progression-level`, `curriculum-mapping`, `curriculum-leaf`, `applied-capability`, `representation`, `transfer-form`, `parameter-dimension`).
- T1–T6 check (`python3 tools/check_domain.py domains/learning`): 87 terms checked, clean except the known `maths` T3 mass-noun flag.

## 2026-11-30

**Adopt stage 1 (branch `claude/project-thread-s4pqve`, PR #47).** Jonathan chose to adopt on 2026-11-30.
- **adopt** stage 1 (process step 10). `scope.md` status is now `in use`, and all 54 entries in `glossary.md` are `approved`, each with a History line. The ending conditions:
  - T1-T6: one flag remains, T3 on `maths`. "Maths" is the British name of the subject, not a plural.
  - T7 and T8: rounds 1 and 2 passed J23 with one item Unsorted.
  - T9: 94%.
  - T10: answered in round 1 (below).
  - T11: none of the rater notes in rounds 1-4 asks for a value the facets lack. The notes that say "unsure" weigh two `authority` values against each other: whether a foreign curriculum binds, and whether a finding pools studies. Both cases already have near misses.
  - Probe rounds 3-4: every value has at least five items.
  - Approved by Claude (G1); Jonathan chose to adopt and can veto any term.
- **put into use** (step 11): learning-research's `CLAUDE.md` now says to use the glossary's heading words, run `changes --since` at the start of a pass, and file a `clarify` or `change` issue for a term that is unclear or wrong (J32).
- `README.md`: domain status.

## 2026-11-29

**Probe judges, pass 2; shortlist; round 4 scored (branch `claude/project-thread-s4pqve`).** Pass 2 and round 4 ran on omarchy together (answers `c69c106`, `3fb2de4`).
- `probes/judgements/*-2.csv` (from omarchy): the three judges on the 32 revised drafts.
- `probes/shortlist.md`: pass 2 and the shortlist, 26 of 32 (14 targets, 12 near misses), committed (`48d83af`) before round 4 was read.
- `rounds/round-4/results.md` **new**: all 14 shortlisted targets get their value and all 12 near misses go to their neighbour, unanimously. `practice` 8, `engagement` 6, `governance` 8, `adult` 6 items across rounds 1-4, so every value has five or more. Fleiss' κ (all 32): 0.96 area, 0.74 subject, 0.94 authority, 1.00 population. `w29` is SPLIT on `area` (not the facet it probes).
- `rounds/round-4/make_prompts.py`: pinned to its kit (`7531e38`); the prompts are unchanged. `rounds/round-4/README.md`: the same.
- `probes/README.md`, `scope.md`: status. Step 10 (adopt) is next.

**Probe judges, pass 1; revision; round 4 kit (branch `claude/project-thread-s4pqve`, PR #46).** The three judges ran on omarchy (answers `dabbc75`).
- `probes/judgements/` (from omarchy): Claude, OpenAI and Gemini scores for the 32 drafts.
- `probes/shortlist.md` **new**: pass 1, draft by draft. Two of three judges passed 14 of 32 (9 targets, 5 near misses); OpenAI and Gemini mostly flagged words the passage does not give.
- `probes/make_revised.py`, `probes/revised.csv`, `probes/judge-prompt-2.md` **new**: every draft revised once as `w01`-`w32`; three passages widened within the same bullet.
- `probes/make_judge_prompt.py`: takes the input, output and seed, so pass 2 uses the same script.
- `rounds/round-4/` **new**: probe round on the 32 revised drafts, seeds 101-103, items shuffled (seed 104). `subject` now ignores the bracketed heading, and a subject's own vocabulary is that subject (after round 3).
- `probes/README.md`, `scope.md`: status.

**Probe review fixes (branch `claude/project-thread-s4pqve`, PR #46).** Codex review.
- `probes/make_drafts.py`, `probes/drafts.csv`, `probes/judge-prompt.md`: two more near misses (`d31` ICAP, `d32` self-determination theory), so near misses are 16 of 32, the half M9 asks for (correction: the first batch had 14 of 30).
- `probes/quote.py`: a finding that is a light edit of one in the same doc at `d6e1959` (difflib ratio ≥ 0.8) is no longer counted as new. `quoted.csv` is unchanged (37 items). Before the fix, rewording one old bullet in a test copy added a 38th item; with the fix it does not.
- `probes/README.md`, `scope.md`: counts.

**Round 3 scored; written probe drafts (branch `claude/project-thread-s4pqve`).** Round 3 ran on omarchy (answers `732e089`).
- `rounds/round-3/results.md` **new**: Fleiss' κ 0.97 area, 0.71 subject, 0.88 authority, 0.95 population (indicative). `science` goes from 0 to 27 items, `oral-language` 4 to 8, `school-age` 4 to 13. `practice`, `engagement`, `governance` and `adult` gain none. Every `subject` split is science against cross-subject.
- `rounds/round-3/make_prompts.py`: reads the glossary and facets at its kit commit (`1e2b363`). The archived prompts are unchanged.
- `glossary.md`: `oral-language` gains a near miss: a subject's own vocabulary is that subject (`q19`, `q29`, `q35`).
- `probes/README.md`, `probes/make_drafts.py`, `probes/drafts.csv`, `probes/make_judge_prompt.py`, `probes/judge-prompt.md` **new**: 30 drafts from learning-research `c1a68ff` (16 targets, 14 near misses) for the four values, and the judges' prompt (M9 steps 2-3).
- `scope.md`: status.

**Probe round on quoted items (branch `claude/project-thread-s4pqve`).** Jonathan asked to bring in later key stages where subjects are light. learning-research gained 13 science and spoken-language sources and a science topic (`2c13025`).
- `probes/quote.py` **new**: every item learning-research has now that was not in the `d6e1959` population. It found 37. `probes/quoted.csv` **new**.
- `rounds/round-3/` **new**: probe kit (M9 step 1) for the 37 items, seeds 81-83.
- `rounds/round-2/make_prompts.py`: reads the glossary and facets at its kit commit (`4f40985`), as round 1's does. The archived prompts are unchanged.

**Round 2 scored (branch `claude/project-thread-s4pqve`).** Round 2 ran on omarchy on the held-out sample (answers `645aac3`).
- `rounds/round-2/results.md` **new**: J23 passes on all four facets (Fleiss' κ 0.93 area, 0.94 subject, 0.94 authority, 0.83 population; openai-gemini 0.92, 0.91, 0.92, 0.80). `h22` goes to Unsorted. Across both rounds, seven values have fewer than five items: practice, engagement, governance, oral-language, science, school-age and adult.
- `rounds/round-2/name-test/results.md` **new**: 5 of 8 labels pass, and 51 of 54 pass across the glossary (94%).
- `glossary.md`: `research` gets its old label back (correction: "primary research", from round 1, missed with both readers). `statute` gains a near miss for another country's statutory standards (`h15`).

**Round 1 scored; relabels and T10 terms; round 2 kit (branch `claude/project-thread-s4pqve`).** Round 1 ran on omarchy (answers `2cf8374`).
- `rounds/round-1/results.md` **new**: J23 passes on all four facets (Fleiss' κ 0.96 area, 0.85 subject, 0.98 authority, 0.91 population; openai-gemini 0.97, 0.84, 0.97, 0.90). Nothing Unsorted. Ten values have fewer than five items and `science` has none.
- `rounds/round-1/name-test/results.md` **new**: 46 of 51 labels pass (90%).
- `glossary.md`:
  - Relabels, IDs kept: `governance` → **compliance**, `review` → **evidence review**, `research` → **primary research**, `early-years` → **early childhood**, `school-age` → **older pupil**. Each old label is kept as an alias.
  - `cross-subject` gains a near miss for two subjects named; `unstated` gains a scope note that headings do not name learners.
  - T10: **test**, **probe** and **affect** are added as `candidate`, "learning goal" becomes an alias of `curriculum-objective`, and `key-stage` says the EYFS is not a key stage.
  - The veto list is updated.
- `rounds/round-1/make_prompts.py`: reads the glossary and facets at the kit commit (`12acbe3`), so a rerun reproduces the archived prompts (review).
- `rounds/round-2/` **new**: kit on the held-out sample `h01`-`h45` (seeds 71-73; `subject` exempt from the first-named rule) and an 8-label name test.
- T10, from `facets.md` and `glossary.md`: Q1 is answered by `area`, Q2 by `authority` and Q3 by `population`. Q4 is answered by `skill`, `curriculum-objective` (with "learning goal") and `item`, and Q5 by `key-stage`, `phonics-phase` and `difficulty-step`. Q6 is answered by `mastery-learning`, `teaching-for-mastery`, `learner-state` and `mastery-threshold`, and Q7 by `assessment`, `test`, `probe`, `attempt` and `item`. Q8 is answered by `prerequisite`, `progression` and `learning-trajectory`, Q9 by `retrieval-practice`, `spaced-practice` and `interleaving`, and Q10 by `learner-model`, `knowledge-tracing` and `item-response-theory`. Q11 is answered by `engagement` (motivation) and `affect`, whose scope says what software can see. Q12 is answered by `governance` (compliance) and Q13 by `map.md`.

**Round 1 kit (branch `claude/project-thread-s4pqve`).** Jonathan confirmed item text may be copied into this public repo, as for voice.
- `rounds/round-1/` **new**: `README.md`, `items.csv` (the 45 round items), `make_prompts.py` and three rater prompts (values and definitions shuffled per rater, seeds 61-63), `name-test/prompt.md` (51 labels).
- `samples.md`: the item-text note records his choice.

**Facet set A chosen; glossary candidates (branch `claude/project-thread-s4pqve`).** Jonathan chose set A (area, subject, authority, population) on the decision card.
- `facets.md`: set A marked chosen.
- `glossary.md`: 24 `candidate` facet values and 27 `candidate` kernel terms (skill, curriculum objective, key stage, phonics phase, difficulty step, mastery learning, teaching for mastery, mastery threshold, learner state, ...); "mastery" alone gets no entry. `check_domain.py`: 51 terms, two T3 plural flags on mass nouns (`maths`, `early years`), noted for veto.
- `scope.md`: status.

**Start the domain: scope, samples, harvest and facet options (branch `claude/project-thread-s4pqve`).**
Jonathan asked for a taxonomy for learning-research built by this repo's process; the first research pass
(185 sources written up, 22 topics) gave the items.
- `scope.md` **new**: steps 0 and 1, stages, 13 competency questions, out of scope, neighbours.
- `sample.py` **new** (from `domains/voice/sample.py`), `items-all.csv` **new**, `samples.md` **new**: 162 items in
  four sets from learning-research `d6e1959`, seed 20261129; round and held-out sets 45 each (M3, after review).
- `harvest.md` **new**: counts, 10 synonym sets, 10 homonyms, vocabularies to reuse.
- `facets.md` **new**: set A (area, subject, authority, population) recommended, sets B and C, with build-sample
  counts from one sorter.
- `glossary.md`, `requests.md`, `map.md` **new**: skeletons; entries wait for the facet choice.
