# Learning taxonomy: harvest

**In one line**: the words learning-research uses for its concepts, with counts, grouped into synonym sets and
homonyms, and the vocabularies it already leans on (process step 3).

**In plain words**: before choosing any word we counted how often each candidate is used, which words name the
same idea, and which word names more than one. The counts are the warrant each glossary entry will cite.

**How counted**: `grep -oiE '\b<word>'` over the repo's own prose at `d6e1959`: the 22 topic docs, the agenda,
`design/` and the 185 source READMEs (about 220,000 words; stored copies such as `paper.txt` left out). A count
is uses / files and counts every sense. Prefix counts over-count where a word starts others ("test" includes
"tested"; "app" includes "approach" and "apply", so its count is not usable). Build-sample items (`b01`-`b60`)
were read for the senses.

## Counts (candidate words)

| Word | Uses / files | Note |
|---|---|---|
| child | 982 / 140 | the learner in curricula and studies; "pupil" 337 / 73 in English school documents, "student" 278 / 63 in papers, "learner" 521 / 138 in Flashtap and models |
| year | 965 / 148 | year group (England, Wales, Australia, NZ); "grade" 491 / 68 (US, Japan, Singapore P1-P6 as "primary"); also calendar years |
| review | 776 / 134 | three senses (homonym 6) |
| test | 736 / 144 | a national test, a study's outcome measure, the testing effect |
| skill | 636 / 163 | Flashtap's unit; also the plain sense |
| evidence | 553 / 154 | research evidence; Flashtap's evidence of ability; ECD's evidence model |
| curriculum | 520 / 104 | |
| item | 465 / 103 | a test item, a sample item here, a flashcard |
| round | 446 / 163 | Flashtap's unit of play; "rounding" in maths |
| framework | 434 / 83 | statutory framework (EYFS), assessment framework, conceptual framework |
| phonics | 416 / 70 | |
| level | 387 / 98 | five senses (homonym 3) |
| feedback | 363 / 63 | |
| standard | 343 / 94 | US content standard, "expected standard", WCAG, a standard deviation |
| question | 304 / 140 | test question; research question (C1, L1) |
| assessment | 292 / 91 | four senses (homonym 2) |
| check | 295 / 123 | phonics screening check, multiplication tables check, `flashtap content check` |
| teacher | 285 / 94 | "adult" 120 / 54, "grown-up" 77 / 48 (Flashtap's word) |
| mastery | 282 / 82 | three senses (homonym 1); "master(ed)" 92 / 46 |
| guidance | 268 / 69 | non-statutory guidance; also "guided play" |
| step | 247 / 97 | difficulty step; small steps (NCETM); method steps |
| fluen- | 243 / 66 | fluency, fluent; "automatic-" 57 / 33 |
| fact | 239 / 62 | number fact; plain sense |
| outcome | 220 / 84 | learning outcome (Scotland E&Os), a study's outcome measure |
| decod- | 219 / 42 | |
| stage | 215 / 59 | four senses (homonym 4); "key stage" 90 / 33 |
| sequenc- | 186 / 75 | |
| task | 175 / 68 | |
| progression | 163 / 47 | "trajector-" 18 / 10 |
| spac(ing/ed) | 163 / 49 | |
| difficulty | 153 / 61 | |
| statutory | 150 / 55 | "non-statutory" 55 / 31 |
| strand | 147 / 58 | "domain" 109 / 37 |
| transfer | 141 / 73 | |
| BKT | 138 / 23 | "knowledge tracing" 24 / 12; "learner model" 14 / 10 |
| tutor | 122 / 39 | |
| effect size | 117 / 53 | |
| range | 108 / 65 | Birth to 5 Matters' Ranges; number range; plain sense |
| retrieval | 105 / 25 | |
| phase | 103 / 20 | phonics phase (Letters and Sounds) |
| benchmark | 103 / 27 | Scotland's benchmarks; a model benchmark (srs-benchmark) |
| adaptive | 92 / 33 | "personalis-" 56 / 21 |
| interleav- | 90 / 21 | |
| GPC | 88 / 21 | grapheme-phoneme correspondence |
| cardinal | 87 / 25 | |
| reward | 84 / 19 | |
| criteri- | 83 / 29 | ready-to-progress criteria; SSP validation criteria |
| subitis- | 83 / 28 | |
| motivation | 82 / 28 | "engagement" 64 / 34 |
| goal | 80 / 37 | Early Learning Goal |
| independent | 77 / 51 | Flashtap reporting state; independent reading level; independent study |
| misconception | 75 / 34 | "distractor" 45 / 23, "trap" 17 / 15 (Flashtap's word) |
| statement | 71 / 42 | teacher-assessment statements; plain sense |
| prerequisite | 71 / 32 | |
| placement | 60 / 34 | |
| band | 60 / 23 | Development Matters' bands; Singapore's bands |
| attempt | 57 / 37 | Flashtap's attempt event |
| objective | 49 / 30 | curriculum objective (spec) |
| secure | 46 / 30 | |
| worked example | 43 / 18 | "scaffold-" 31 / 15 |
| IRT | 43 / 17 | "Elo" 48 / 11 |
| success rate | 23 / 12 | |
| programme of study | 22 / 14 | |
| probe | 11 / 8 | |
| frustrat-, bored | 9 / 7, 10 / 4 | affect words are rare: the sources are thin here |
| attainment target | 3 / 2 | England's old word; kept only as an alias |

## Synonym sets (one idea, several words)

1. **The unit a learner practises**: skill (Flashtap, 636), knowledge component (EDM), attribute (G-DINA),
   knowledge state item (ALEKS). One idea at Flashtap's grain.
2. **What a curriculum says a learner should know**: objective (spec), Early Learning Goal (EYFS), statutory
   requirement and programme of study statement (England), experience and outcome, benchmark (Scotland),
   content description, achievement standard (Australia), standard, cluster (US), learning target (Hong Kong),
   ready-to-progress criterion (DfE guidance), indicator (ELOF). The owners' labels stay; one entry with them
   as mapped labels.
3. **A secure state of a skill**: mastered, secure, independent, at the expected level, proficient (Ofsted),
   meets (UNESCO), achieved a level (Scotland). Flashtap's reporting states already split these: introduced,
   emerging, independent, generalised, retained.
4. **Practising by recalling**: retrieval practice, testing effect, practice testing, quizzing (WWC), recitation
   (Gates).
5. **Spreading practice over time**: spacing, spaced practice, distributed practice, review (Rosenshine),
   spaced repetition (flashcard software).
6. **The person**: child, pupil, student, learner. Flashtap uses learner; curricula say child or pupil;
   papers say student. One concept; the label is the open choice.
7. **The adult**: teacher, practitioner (EYFS), adult, parent, grown-up (Flashtap).
8. **Fast and accurate recall**: fluency, automaticity, automatic recall, rapid recall, "know by heart".
9. **Wrong-answer design**: misconception, distractor, lure (Roediger), trap (Flashtap), error pattern.
10. **Order of learning**: progression, learning trajectory, learning progression (US progressions), pathway,
    sequence, small steps.

## Homonyms (one word, several ideas)

1. **mastery**: (a) mastery learning, Bloom's approach of moving on only at a criterion (bloom-1984,
   eef-toolkit-mastery-learning); (b) "teaching for mastery", the NCETM and Shanghai teaching approach
   (curriculum-maths-mastery, `b21`, `b29`); (c) a learner's state of having learned a skill; (d) a threshold
   in a model (BKT P(L) at 0.95, OATutor). The CAR's "mastery" is a fourth, looser use (secure learning).
2. **assessment**: (a) a national test or check (KS1 test, phonics check, `b10`); (b) a teacher's judgement
   (EYFS profile, teacher assessment, `b22`); (c) a research outcome measure (PTM5); (d) one item or round in
   a game (ECD's sense).
3. **level**: (a) a curriculum level (Scotland's Early level, `b14`); (b) a reading level (independent,
   instructional); (c) a difficulty level in software (Mindspark); (d) "expected level of development"
   (EYFS); (e) a knower level (Sarnecka).
4. **stage**: (a) key stage; (b) an EYFS stage or band; (c) a phonics phase; (d) a stage of this taxonomy's
   method; Flashtap's "step of difficulty" is a fifth idea that must not be called a stage.
5. **standard**: (a) a US content standard; (b) the "expected standard" cut score; (c) a technical standard
   (WCAG); (d) standard deviation.
6. **review**: (a) an evidence review (`reviews/`); (b) a curriculum review (CAR); (c) reviewing a skill
   again (spacing).
7. **benchmark**: (a) Scotland's curriculum benchmarks; (b) a model benchmark (srs-benchmark); the `prompts`
   sense is (b).
8. **independent**: (a) Flashtap's reporting state; (b) independent reading level (90-95% of words); (c)
   independent of a teacher (self-paced).
9. **framework**: (a) a statutory framework (EYFS); (b) an assessment or test framework (STA blueprint); (c)
   a conceptual framework (ICAP, KLI, ECD).
10. **item**: (a) a test item; (b) a flashcard or word in a scheduler; (c) a sample item in this taxonomy.

## Existing vocabularies to reuse (Z39.19 §11.1.1)

- **The curricula's own labels** (England, Scotland, Australia, US, Singapore): mapped, never renamed (scope).
- **Flashtap** (`docs/content.md`): skill, edge, prerequisite, mechanic, template, round, kind, attempt,
  reporting states. Its words win where the concept is the same.
- **Educational data mining**: knowledge component, Q-matrix, opportunity, slip, guess, learning curve.
- **Evidence-centred design** (mislevy-2003-ecd): student model, evidence model, task model, assembly model.
- **EEF** evidence strength (padlocks) and months of progress; **WWC** levels (Strong, Moderate, Minimal,
  Low).
- IEEE LOM and Schema.org `educationalAlignment`: not read yet (prior knowledge, unchecked); to read before
  step 6.
