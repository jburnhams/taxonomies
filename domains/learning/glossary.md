# Learning taxonomy: glossary

**In one line**: one entry per concept in learning-research, with the word to use, the other words people use
for it, a definition, an example and a near miss.

**Status**: 24 `candidate` values of facet set A (chosen by Jonathan 2026-11-29, [`facets.md`](./facets.md)).
27 `candidate` kernel terms resolve the harvest's synonym sets and homonyms; "mastery" alone gets no entry (homonym 1). Everything is `candidate` until stage 1 passes its rounds (spec G3). Field rules:
[`design/spec.md` §4](../../design/spec.md#4-glossarymd). Counts: [`harvest.md`](./harvest.md). Examples link to
learning-research (private) at `d6e1959`.

## Label choices for Jonathan's veto (J8)

1. **`maths`** is flagged by T3 as a possible plural; it is a mass noun (as voice's `operations`).
2. **`evidence review`** as an authority value means a synthesis of studies only; reviewing a skill again is spacing
   (`practice`), and the 2025 Curriculum and Assessment Review, an official report that does not bind, is `guidance`.
   Round 1's name test relabelled five values; round 2's name test reverted one (`research`) (see `rounds/round-1/name-test/results.md`): `compliance`
   (was governance), `evidence review` (review), `early childhood` (early years),
   `older pupil` (school age). IDs are unchanged.
3. **`cross-subject`** and **`unstated`** are not catch-alls: they are used only when an item names no subject
   or no learners.
4. **`population`** values use the curricula's stage labels, never ages, because Flashtap never sorts a learner by age.

## Area values (`area`)

### content (`content`)

- **Definition**: Content is an area of the work that covers what is learned and in what order.
- **Scope**: Includes curricula, objectives, progressions, skill graphs, word lists and Flashtap's packs. Excludes how the content is taught (`instruction`) or chosen for a learner (`sequencing`).
- **Aliases**: curriculum content
- **Example**: [curriculum-early-number.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-early-number.md), the order of early number.
- **Near miss**: A curriculum's assessment framework: it describes a test, so it is `assessment`, even though it lists content.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: curriculum 520 / 104; progression 163 / 47; agenda area C
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### instruction (`instruction`)

- **Definition**: Instruction is an area of the work that covers how something new is taught.
- **Scope**: Includes explicit teaching, demonstrations, worked examples, scaffolds, feedback after an answer, representations and named teaching approaches (mastery teaching, Montessori, play). Excludes practising what is already taught (`practice`).
- **Aliases**: teaching
- **Example**: [learning-instruction-feedback.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-instruction-feedback.md).
- **Near miss**: Retrieval practice with feedback: the feedback is instruction only when the item is about the feedback; about recalling, it is `practice`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: feedback 363 / 63; worked example 43 / 18; scaffold 31 / 15; agenda L3
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### practice (`practice`)

- **Definition**: Practice is an area of the work that covers how learning is consolidated after it is taught.
- **Scope**: Includes retrieval practice, spacing, interleaving, fluency practice and review of known skills. Excludes how software picks the next item (`sequencing`).
- **Aliases**: consolidation
- **Example**: [learning-memory-practice.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-memory-practice.md).
- **Near miss**: A review scheduler such as FSRS: it chooses when to review, so it is `sequencing`; the spacing effect it rests on is `practice`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: retrieval 105 / 25; spac(ing/ed) 163 / 49; interleav- 90 / 21; agenda L1
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### sequencing (`sequencing`)

- **Definition**: Sequencing is an area of the work that covers how software chooses what a learner does next and how hard it is.
- **Scope**: Includes difficulty steps, target success rates, policies, bandits, reinforcement learning and review schedulers. Excludes how knowledge is estimated (`learner-model`).
- **Aliases**: item selection, scheduling
- **Example**: [learning-sequencing-scheduling.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-sequencing-scheduling.md).
- **Near miss**: The 85% rule: about how hard practice should be, so `sequencing`, though it is a learning-science result.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: sequenc- 186 / 75; difficulty 153 / 61; agenda L2, L6
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### learner model (`learner-model`)

- **Definition**: Learner model is an area of the work that covers how what a learner knows is estimated from their answers.
- **Scope**: Includes BKT, logistic models, Elo, IRT, deep knowledge tracing, cognitive diagnosis, knowledge spaces and forgetting models. Excludes what the estimate is used to choose (`sequencing`).
- **Aliases**: student model
- **Example**: [learning-learner-models.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-learner-models.md).
- **Near miss**: IRT used to calibrate a national test's items: about building the test, so `assessment`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: BKT 138 / 23; knowledge tracing 24 / 12; learner model 14 / 10; agenda L5
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### assessment (`assessment`)

- **Definition**: Assessment is an area of the work that covers how knowing is observed and judged.
- **Scope**: Includes national tests and checks, teacher assessment, item and distractor design, transfer forms and misconception probes. Excludes judging whether a whole programme teaches (`evaluation`).
- **Aliases**: testing
- **Example**: [curriculum-assessments.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-assessments.md).
- **Near miss**: A trial's outcome measure such as PTM5: it judges the programme, so `evaluation`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: assessment 292 / 91; check 295 / 123; item 465 / 103; agenda C9, L7
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### engagement (`engagement`)

- **Definition**: Engagement is an area of the work that covers why a learner keeps playing and how play feels.
- **Scope**: Includes motivation, rewards, cheers and scores, games, affect, choice and the adult's part in play. Excludes rules on stopping and screen time (`governance`).
- **Aliases**: motivation
- **Example**: [learning-motivation.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-motivation.md).
- **Near miss**: ICO standard 5 on sticky features: a rule that binds, so `governance`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: motivation 82 / 28; engagement 64 / 34; reward 84 / 19; agenda L8
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers how to tell whether a programme or app teaches.
- **Scope**: Includes trials, effect sizes of whole programmes, outcome measures, metrics and learning curves. Excludes judging one learner's knowing (`assessment`).
- **Aliases**: impact evaluation
- **Example**: [learning-evaluation.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-evaluation.md).
- **Near miss**: A spacing experiment's delayed test: it measures one practice effect, so the item is `practice`; `evaluation` is for whether a whole programme or app teaches.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: effect size 117 / 53; agenda L9, L11
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### compliance (`governance`)

- **Definition**: Compliance is an area of the work that covers the rules a learning app for children must keep.
- **Scope**: Includes data protection, profiling, child safety, screen time, accessibility and AI guidance. Excludes design choices made for learning reasons (`engagement`, `instruction`).
- **Aliases**: governance, safety, privacy
- **Example**: [learning-safety-privacy.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-safety-privacy.md).
- **Near miss**: WHO's screen-time advice is `governance`, though it is guidance, not law: `authority` sorts that.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: statutory 150 / 55; agenda L10
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 relabelled from "governance" (to "compliance": "safety and privacy" failed T3) after the round 1 name test: both readers took "governance" for the repo's own decision rules. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

## Subject values (`subject`)

### maths (`maths`)

- **Definition**: Maths is a subject that covers number, measures, shape and data.
- **Scope**: Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`.
- **Aliases**: mathematics, numeracy
- **Example**: [curriculum-early-number.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-early-number.md).
- **Near miss**: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **Kind**: thing
- **Facet**: `subject`
- **Status**: approved
- **Warrant**: maths 400+ (all files); agenda C4, C5
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### literacy (`literacy`)

- **Definition**: Literacy is a subject that covers reading and writing.
- **Scope**: Includes phonological awareness, phonics, word reading, fluency, comprehension, spelling, handwriting and composition. Excludes talk and vocabulary before reading (`oral-language`).
- **Aliases**: reading, English
- **Example**: [curriculum-early-reading.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-early-reading.md).
- **Near miss**: Vocabulary taught through shared reading: about words heard, so `oral-language`.
- **Kind**: thing
- **Facet**: `subject`
- **Status**: approved
- **Warrant**: phonics 416 / 70; decod- 219 / 42; agenda C6, C7
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### oral language (`oral-language`)

- **Definition**: Oral language is a subject that covers speaking, listening and vocabulary.
- **Scope**: Includes talk, listening comprehension, vocabulary and communication and language in the EYFS. Excludes reading words (`literacy`).
- **Aliases**: communication and language, vocabulary
- **Example**: [curriculum-oral-language.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-oral-language.md).
- **Near miss**: Listening to a word and tapping its picture: vocabulary, so `oral-language`, though Flashtap files it under words. Teaching science's own words (force, attract): `science`, because a subject's own vocabulary is that subject, not a second one.
- **Kind**: thing
- **Facet**: `subject`
- **Status**: approved
- **Warrant**: oral language 60+; agenda C8
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 near miss for a subject's own vocabulary (round 3: `q19`, `q29`, `q35`). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### science (`science`)

- **Definition**: Science is a subject that covers the natural world and how it is studied.
- **Scope**: Includes KS1 science, understanding the world in the EYFS and later subjects not yet named. Excludes maths and literacy.
- **Aliases**: understanding the world
- **Example**: [curriculum-beyond-core.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-beyond-core.md).
- **Near miss**: Sorting animals by kind in a game: `science` content practised through a sort mechanic.
- **Kind**: thing
- **Facet**: `subject`
- **Status**: approved
- **Warrant**: science 90+; agenda C10
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### cross-subject (`cross-subject`)

- **Definition**: Cross-subject is a subject value used when an item names no subject or holds for several.
- **Scope**: Includes learning-science results, learner models, privacy rules and engagement findings not tied to a subject. Not a catch-all: an item that names one subject takes that value.
- **Aliases**: general learning
- **Example**: [learning-memory-practice.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-memory-practice.md).
- **Near miss**: A spacing study on maths facts: it names maths, so `maths`. A framework with a numeracy guide and a literacy guide names two subjects, so `cross-subject`, even when one is named first.
- **Kind**: thing
- **Facet**: `subject`
- **Status**: approved
- **Warrant**: agenda area L
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 near miss for two subjects named (round 1: 6 of 7 `subject` disagreements were maths against cross-subject). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

## Authority values (`authority`)

### statute (`statute`)

- **Definition**: Statute is a level of authority that binds Flashtap: law, statutory frameworks and regulators' codes.
- **Scope**: Includes the EYFS framework, the national curriculum, statutory assessment frameworks and the ICO Children's code. Excludes official advice that does not bind (`guidance`).
- **Aliases**: statutory, law
- **Example**: [curricula/england-eyfs-framework](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/england-eyfs-framework/).
- **Near miss**: Development Matters: published by the DfE but non-statutory, so `guidance`. The US Common Core: statutory where a state adopts it, so `statute`, though it does not bind Flashtap in England.
- **Kind**: thing
- **Facet**: `authority`
- **Status**: approved
- **Warrant**: statutory 150 / 55
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 near miss for another country's statutory standards (round 2, `h15`). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### guidance (`guidance`)

- **Definition**: Guidance is a level of authority that advises without binding.
- **Scope**: Includes non-statutory guidance, NCETM materials, WHO and UNICEF guidance and professional frameworks. Excludes syntheses of studies (`review`).
- **Aliases**: non-statutory guidance
- **Example**: [guidance/ncetm-spine-1](https://github.com/jburnhams/learning-research/blob/d6e1959/guidance/ncetm-spine-1/).
- **Near miss**: The EEF Toolkit: it synthesises studies, so `review`.
- **Kind**: thing
- **Facet**: `authority`
- **Status**: approved
- **Warrant**: guidance 268 / 69; non-statutory 55 / 31
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### evidence review (`review`)

- **Definition**: Evidence review is a level of authority that rests on a synthesis of many studies.
- **Scope**: Includes meta-analyses, practice guides, evidence panels and inspectorate research reviews. Excludes one study (`research`) and reviewing a skill again (`practice`).
- **Aliases**: review, meta-analysis
- **Example**: [reviews/nrp-2000](https://github.com/jburnhams/learning-research/blob/d6e1959/reviews/nrp-2000/).
- **Near miss**: Ofsted's subject report: inspection findings from visits, sorted `review` because it synthesises many schools.
- **Kind**: thing
- **Facet**: `authority`
- **Status**: approved
- **Warrant**: review 776 / 134 (all senses)
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 relabelled from "review" after the round 1 name test: both readers took "review" for checking work again. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### research (`research`)

- **Definition**: Research is a level of authority that rests on one study, model or tool.
- **Scope**: Includes single trials, observational studies, simulations, model papers and code repositories. Excludes syntheses (`review`).
- **Aliases**: primary research, primary study
- **Example**: [papers/rohrer-2015-interleaved-rct](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/rohrer-2015-interleaved-rct/).
- **Near miss**: A theory review such as Ryan and Deci 2000 with no pooled effects: `research`, one argument, not a synthesis.
- **Kind**: thing
- **Facet**: `authority`
- **Status**: approved
- **Warrant**: papers/ 75 folders, repos/ 9
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 relabelled from "research" after the round 1 name test: one reader took "research" for the repo's own research work. 2026-11-29 relabel reverted after the round 2 name test: both readers took "primary research" for Flashtap's own playtests, worse than "research" (one miss). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### proposal (`proposal`)

- **Definition**: Proposal is a level of authority that rests on our own reasoning, not yet adopted.
- **Scope**: Includes "For Flashtap" conclusions in topic docs and the designs in `design/`. Excludes the evidence a proposal cites.
- **Aliases**: design proposal
- **Example**: [design/flashtap-changes.md](https://github.com/jburnhams/learning-research/blob/d6e1959/design/flashtap-changes.md).
- **Near miss**: A finding bullet that reports a source's number: `review` or `research`, by its source.
- **Kind**: thing
- **Facet**: `authority`
- **Status**: approved
- **Warrant**: For Flashtap sections in 207 files
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

## Population values (`population`)

### early childhood (`early-years`)

- **Definition**: Early childhood is a population of learners from birth to the end of KS1, or the same stage elsewhere.
- **Scope**: Includes preschool, Reception, Year 1 and 2, kindergarten to Grade 2, P1-P2. Ages appear only as the curricula's labels.
- **Aliases**: early years, young children
- **Example**: [papers/outhwaite-2019-maths-apps-rct](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/outhwaite-2019-maths-apps-rct/).
- **Near miss**: A meta-analysis of ages 6-25: `mixed-age`.
- **Kind**: thing
- **Facet**: `population`
- **Status**: approved
- **Warrant**: EYFS, Reception, KS1 labels throughout; competency question 3
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 relabelled from "early years" after the round 1 name test: both readers stopped "early years" at Reception (England's EYFS), not the end of KS1; also clears the T3 plural flag. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### older pupil (`school-age`)

- **Definition**: Older pupil is a population of learners older than KS1 and still at school.
- **Scope**: Includes KS2 onwards and Grade 3 onwards.
- **Aliases**: school age, older pupils
- **Example**: [papers/rohrer-2015-interleaved-rct](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/rohrer-2015-interleaved-rct/), Grade 7.
- **Near miss**: A KS2 test framework: `school-age`, though Flashtap reads it for KS1 content it assumes.
- **Kind**: thing
- **Facet**: `population`
- **Status**: approved
- **Warrant**: grade 491 / 68; competency question 3
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 relabelled from "school age" after the round 1 name test: one reader took "school age" to include ages 5-7. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### adult (`adult`)

- **Definition**: Adult is a population of learners studied after school.
- **Scope**: Includes undergraduates and online adult learners.
- **Aliases**: college students
- **Example**: [papers/cepeda-2008-spacing-ridgeline](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/cepeda-2008-spacing-ridgeline/).
- **Near miss**: A Duolingo dataset with unknown ages: `unstated`.
- **Kind**: thing
- **Facet**: `population`
- **Status**: approved
- **Warrant**: undergraduates, college students; competency question 3
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### mixed age (`mixed-age`)

- **Definition**: Mixed age is a population of learners that spans two or more of the other values.
- **Scope**: Includes meta-analyses across ages and toolkits averaged across ages.
- **Aliases**: all ages
- **Example**: [reviews/eef-toolkit-oral-language](https://github.com/jburnhams/learning-research/blob/d6e1959/reviews/eef-toolkit-oral-language/).
- **Near miss**: A review that reports early years separately: sort by the part the item quotes.
- **Kind**: thing
- **Facet**: `population`
- **Status**: approved
- **Warrant**: EEF "across ages" in 12 toolkit folders
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### unstated (`unstated`)

- **Definition**: Unstated is a population of learners value used when the item names no learners.
- **Scope**: Includes our own proposals, models described in maths, laws and datasets with no ages. Not a catch-all: an item that names learners takes their value. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
- **Aliases**: no population
- **Example**: [repos/fsrs-algorithm-wiki](https://github.com/jburnhams/learning-research/blob/d6e1959/repos/fsrs-algorithm-wiki/).
- **Near miss**: A law written for children: `early-years` when it names the age range, else `unstated`.
- **Kind**: thing
- **Facet**: `population`
- **Status**: approved
- **Warrant**: build sample 16 of 60
- **History**: 2026-11-29 added (facet set A chosen by Jonathan). 2026-11-29 scope note on headings (round 1, `r15`, `r27`). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

## Kernel terms

### skill (`skill`)

- **Definition**: Skill is a unit of knowing that a learner practises and that Flashtap estimates and reports on its own.
- **Scope**: Includes the nodes of Flashtap's skill graph and what educational data mining calls a knowledge component. Excludes a curriculum's statement of it (`curriculum-objective`).
- **Aliases**: knowledge component, KC, attribute
- **Example**: [curriculum-early-number.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-early-number.md): cardinality as its own skill.
- **Near miss**: "Counting to 10" in a curriculum: an objective that maps to several skills.
- **Kind**: thing
- **Status**: approved
- **Warrant**: skill 636 / 163; Flashtap docs/content.md
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### curriculum objective (`curriculum-objective`)

- **Definition**: Curriculum objective is a statement in a curriculum of what a learner should know or do, in its owner's words.
- **Scope**: Includes Early Learning Goals, programme of study statements, Scotland's experiences and outcomes and benchmarks, Australia's content descriptions, US standards and ready-to-progress criteria. Each keeps its owner's label and code.
- **Aliases**: objective, learning goal, learning objective, learning outcome, attainment target, content description, standard
- **Example**: [curricula/england-eyfs-framework](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/england-eyfs-framework/): the 17 ELGs.
- **Near miss**: A Flashtap skill: ours, finer-grained, and mapped to objectives, not one of them.
- **Kind**: thing
- **Status**: approved
- **Warrant**: objective 49 / 30; outcome 220 / 84; goal 80 / 37; standard 343 / 94 (all senses); harvest synonym set 2
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### key stage (`key-stage`)

- **Definition**: Key stage is a curriculum stage of England's national curriculum, spanning school years.
- **Scope**: Includes KS1 (Years 1-2) and KS2 (Years 3-6). Other curricula's stages (Scotland's levels, US grades) are mapped to it, not called key stages, and so is the EYFS, the stage before KS1, which is a statutory framework of its own and not a key stage.
- **Aliases**: KS
- **Example**: [curricula/england-nc-maths](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/england-nc-maths/).
- **Near miss**: A phonics phase: a stage of a programme, not of the curriculum (`phonics-phase`).
- **Kind**: thing
- **Status**: approved
- **Warrant**: key stage 90 / 33; harvest homonym 4
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### phonics phase (`phonics-phase`)

- **Definition**: Phonics phase is a block of a phonics programme's teaching order.
- **Scope**: Includes Letters and Sounds Phases 1-6 and the units of validated programmes. Excludes curriculum stages (`key-stage`).
- **Aliases**: phase
- **Example**: [curricula/england-letters-and-sounds](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/england-letters-and-sounds/): Phase 2 has 19 letters in 5 sets.
- **Near miss**: A difficulty step inside a round (`difficulty-step`).
- **Kind**: thing
- **Status**: approved
- **Warrant**: phase 103 / 20
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### difficulty step (`difficulty-step`)

- **Definition**: Difficulty step is a setting of an item template that makes its items harder or easier.
- **Scope**: Includes number range, number of choices, arrangement of objects and Flashtap's steps chosen by the engine. Never called a stage or a level.
- **Aliases**: step of difficulty
- **Example**: [learning-difficulty.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-difficulty.md).
- **Near miss**: A curriculum level such as Scotland's Early level (`curriculum-objective` labels).
- **Kind**: property
- **Status**: approved
- **Warrant**: step 247 / 97; difficulty 153 / 61; harvest homonyms 3, 4
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### item template (`item-template`)

- **Definition**: Item template is a recipe that makes many items of one kind from parameters and a seed.
- **Scope**: Includes Flashtap's templates in rounds.py and evidence-centred design's task model. Excludes the screen behaviour shared by templates (`mechanic`).
- **Aliases**: template, task model
- **Example**: [learning-assessment-design.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-assessment-design.md).
- **Near miss**: A national test's item: one fixed item, not a recipe (`item`).
- **Kind**: thing
- **Status**: approved
- **Warrant**: template in Flashtap; task model in mislevy-2003-ecd
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### item (`item`)

- **Definition**: Item is a single question a learner answers, with one scored response.
- **Scope**: Includes a test item, one Flashtap round's question and a flashcard in a scheduler. Excludes a sample item in this taxonomy's method.
- **Aliases**: question
- **Example**: [curricula/england-phonics-screening-framework](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/england-phonics-screening-framework/).
- **Near miss**: A round with several taps: one item when it is scored once.
- **Kind**: thing
- **Status**: approved
- **Warrant**: item 465 / 103; harvest homonym 10
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### mechanic (`mechanic`)

- **Definition**: Mechanic is a way of answering on screen that several item templates share.
- **Scope**: Includes tap one picture, give a number, put in order, match pairs and sort.
- **Example**: [curriculum-writing-spelling.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-writing-spelling.md): an encoding mechanic.
- **Near miss**: An item template: the content and parameters on top of a mechanic.
- **Kind**: thing
- **Status**: approved
- **Warrant**: Flashtap docs/content.md
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### attempt (`attempt`)

- **Definition**: Attempt is a happening in which a learner answers one item, recorded with its result and time.
- **Scope**: Includes Flashtap's append-only attempt events and EDM's opportunity. Excludes a session of several attempts.
- **Aliases**: opportunity, response
- **Example**: [papers/koedinger-2023-learning-rate](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/koedinger-2023-learning-rate/): 7 opportunities to 80%.
- **Near miss**: An item: the question, not the answering of it.
- **Kind**: happening
- **Status**: approved
- **Warrant**: attempt 57 / 37; opportunity in EDM sources
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### prerequisite (`prerequisite`)

- **Definition**: Prerequisite is a relation from one skill to another that must be secure first.
- **Scope**: Includes Flashtap's edges, authored and reviewed. Excludes order taken only from a curriculum's listing.
- **Aliases**: edge
- **Example**: [curriculum-international.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-international.md): order is not evidence.
- **Near miss**: A curriculum's year placement: convention, not a prerequisite.
- **Kind**: property
- **Status**: approved
- **Warrant**: prerequisite 71 / 32
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### progression (`progression`)

- **Definition**: Progression is an ordered path of skills or objectives through a strand.
- **Scope**: Includes curricula's progressions, NCETM's spine and the US progressions documents. Excludes the research-based developmental sequence (`learning-trajectory`).
- **Aliases**: sequence, pathway
- **Example**: [curricula/us-common-core-progressions](https://github.com/jburnhams/learning-research/blob/d6e1959/curricula/us-common-core-progressions/).
- **Near miss**: Teaching along a learning trajectory: research order, not curriculum order.
- **Kind**: thing
- **Status**: approved
- **Warrant**: progression 163 / 47; harvest synonym set 10
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### learning trajectory (`learning-trajectory`)

- **Definition**: Learning trajectory is a sequence of levels of thinking that children pass through, from research, with tasks for each.
- **Scope**: Includes Clements and Sarama's trajectories and knower levels. Excludes curriculum progressions.
- **Example**: [papers/sarnecka-2008-counting-number](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/sarnecka-2008-counting-number/).
- **Near miss**: A curriculum's year-by-year list (`progression`).
- **Kind**: thing
- **Status**: approved
- **Warrant**: trajector- 18 / 10
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### retrieval practice (`retrieval-practice`)

- **Definition**: Retrieval practice is a way of practising in which a learner recalls or picks an answer instead of being shown it.
- **Scope**: Includes the testing effect, quizzing and cued recall.
- **Aliases**: testing effect, practice testing
- **Example**: [papers/rowland-2014-testing-effect](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/rowland-2014-testing-effect/).
- **Near miss**: Restudy: being shown again, no retrieval.
- **Kind**: happening
- **Status**: approved
- **Warrant**: retrieval 105 / 25
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### spaced practice (`spaced-practice`)

- **Definition**: Spaced practice is a way of practising the same skill spread over sessions with gaps between them.
- **Scope**: Includes distributed practice and spaced repetition. Excludes mixing kinds within a session (`interleaving`).
- **Aliases**: spacing, distributed practice, spaced repetition
- **Example**: [papers/cepeda-2008-spacing-ridgeline](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/cepeda-2008-spacing-ridgeline/).
- **Near miss**: Interleaving: mixing kinds, not spreading in time.
- **Kind**: happening
- **Status**: approved
- **Warrant**: spac(ing/ed) 163 / 49
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### interleaving (`interleaving`)

- **Definition**: Interleaving is a way of practising that mixes kinds of item within a session.
- **Scope**: Includes Rohrer's mixed maths homework. Excludes spreading over time (`spaced-practice`).
- **Aliases**: mixed practice
- **Example**: [papers/rohrer-2015-interleaved-rct](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/rohrer-2015-interleaved-rct/).
- **Near miss**: Flashtap's breathers between runs: a pause in practice, not interleaving.
- **Kind**: happening
- **Status**: approved
- **Warrant**: interleav- 90 / 21
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### fluency (`fluency`)

- **Definition**: Fluency is a property of a skill that a learner recalls or does accurately and fast.
- **Scope**: Includes automatic recall of facts and reading words per minute. Reported by Flashtap, not part of mastery.
- **Aliases**: automaticity, rapid recall
- **Example**: [curriculum-early-number.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-early-number.md): correct but slow answers.
- **Near miss**: Accuracy alone: right answers by counting are not fluent.
- **Kind**: property
- **Status**: approved
- **Warrant**: fluen- 243 / 66; automatic- 57 / 33
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### transfer (`transfer`)

- **Definition**: Transfer is a property of a skill that a learner uses it on a form not practised.
- **Scope**: Includes Flashtap's held-out transfer rounds and Scotland's "new and unfamiliar situations".
- **Aliases**: generalisation
- **Example**: [curriculum-international.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-international.md).
- **Near miss**: Retention: the same form later, not a new form.
- **Kind**: property
- **Status**: approved
- **Warrant**: transfer 141 / 73
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### mastery learning (`mastery-learning`)

- **Definition**: Mastery learning is a teaching approach in which a learner moves on only after meeting a criterion on the current unit.
- **Scope**: Includes Bloom's programmes, Teaching at the Right Level and Flashtap's progress by evidence. Excludes the NCETM approach (`teaching-for-mastery`).
- **Example**: [learning-mastery.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-mastery.md).
- **Near miss**: Teaching for mastery: whole-class pace, not a criterion per learner.
- **Kind**: thing
- **Status**: approved
- **Warrant**: mastery 282 / 82 (all senses); harvest homonym 1
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### teaching for mastery (`teaching-for-mastery`)

- **Definition**: Teaching for mastery is a teaching approach in English primary maths with small steps, whole-class pace, representations and daily fact practice.
- **Scope**: Includes NCETM and Maths Hubs materials and the Shanghai exchange.
- **Aliases**: mastery approach, maths mastery
- **Example**: [curriculum-maths-mastery.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-maths-mastery.md).
- **Near miss**: Mastery learning (`mastery-learning`).
- **Kind**: thing
- **Status**: approved
- **Warrant**: harvest homonym 1
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### mastery threshold (`mastery-threshold`)

- **Definition**: Mastery threshold is a value of a learner model's estimate above which a skill counts as learned.
- **Scope**: Includes BKT's P(L) at 0.95 and an 80-90% accuracy bar.
- **Aliases**: mastery criterion
- **Example**: [repos/oatutor](https://github.com/jburnhams/learning-research/blob/d6e1959/repos/oatutor/).
- **Near miss**: A target success rate for practice (`sequencing`), lower than the threshold.
- **Kind**: property
- **Status**: approved
- **Warrant**: harvest homonym 1
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### learner state (`learner-state`)

- **Definition**: Learner state is a property of a learner and a skill that says how far the skill is learned.
- **Scope**: Includes Flashtap's reporting states introduced, emerging, independent, generalised and retained.
- **Aliases**: reporting state, mastered, secure
- **Example**: [https://github.com/jburnhams/flashtap/blob/main/docs/content.md](https://github.com/jburnhams/flashtap/blob/main/docs/content.md).
- **Near miss**: A mastery threshold: the cut on the estimate, not the state.
- **Kind**: property
- **Status**: approved
- **Warrant**: secure 46 / 30; independent 77 / 51; harvest synonym set 3
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### knowledge tracing (`knowledge-tracing`)

- **Definition**: Knowledge tracing is a learner model that updates the chance a learner knows a skill after each attempt.
- **Scope**: Includes BKT and its variants and deep knowledge tracing. Excludes item response theory.
- **Aliases**: BKT, DKT
- **Example**: [papers/khajah-2016-how-deep-kt](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/khajah-2016-how-deep-kt/).
- **Near miss**: Elo: a logistic ability estimate, not a knows/does-not-know state.
- **Kind**: thing
- **Status**: approved
- **Warrant**: BKT 138 / 23; knowledge tracing 24 / 12
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### item response theory (`item-response-theory`)

- **Definition**: Item response theory is a learner model that gives each learner an ability and each item a difficulty on one scale.
- **Scope**: Includes 1PL, 2PL, 3PL models and Elo as an online version.
- **Aliases**: IRT
- **Example**: [papers/baker-2001-irt-basics](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/baker-2001-irt-basics/).
- **Near miss**: Knowledge tracing: a state per skill, not one scale.
- **Kind**: thing
- **Status**: approved
- **Warrant**: IRT 43 / 17; Elo 48 / 11
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### misconception (`misconception`)

- **Definition**: Misconception is a property of a learner that holds a wrong rule that gives predictable wrong answers.
- **Scope**: Includes error patterns read from distractors. Reported as a hypothesis after several probes, never part of mastery.
- **Aliases**: error pattern
- **Example**: [learning-assessment-design.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-assessment-design.md).
- **Near miss**: A slip: a one-off wrong answer.
- **Kind**: property
- **Status**: approved
- **Warrant**: misconception 75 / 34
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### distractor (`distractor`)

- **Definition**: Distractor is a wrong option in an item, chosen to reveal a misconception.
- **Scope**: Includes Flashtap's traps and Roediger's lures.
- **Aliases**: trap, lure
- **Example**: [papers/roediger-2006-test-enhanced](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/roediger-2006-test-enhanced/).
- **Near miss**: A random wrong option that reveals nothing.
- **Kind**: thing
- **Status**: approved
- **Warrant**: distractor 45 / 23; trap 17 / 15
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### learner (`learner`)

- **Definition**: Learner is a role of the person who practises in Flashtap or is taught in a source.
- **Scope**: Includes child, pupil and student in sources' words. Never carries an age.
- **Aliases**: child, pupil, student
- **Example**: [https://github.com/jburnhams/flashtap/blob/main/docs/content.md](https://github.com/jburnhams/flashtap/blob/main/docs/content.md).
- **Near miss**: A grown-up who plays alongside (`grown-up`).
- **Kind**: role
- **Status**: approved
- **Warrant**: learner 521 / 138; child 982 / 140; harvest synonym set 6
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### grown-up (`grown-up`)

- **Definition**: Grown-up is a role of an adult who supports a learner's play or teaching.
- **Scope**: Includes parents, teachers and practitioners in sources' words.
- **Aliases**: teacher, practitioner, parent
- **Example**: [learning-edtech-evidence.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-edtech-evidence.md).
- **Near miss**: A learner (`learner`).
- **Kind**: role
- **Status**: approved
- **Warrant**: grown-up 77 / 48; teacher 285 / 94; harvest synonym set 7
- **History**: 2026-11-29 added. 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### test (`test`)

- **Definition**: Test is a fixed set of items given to judge what a learner knows at one time, scored the same way for everyone.
- **Scope**: Includes national tests and checks (the KS1 tests, the phonics screening check, the reception baseline) and a study's outcome measure. Excludes the testing effect, which is a way of learning (`retrieval-practice`).
- **Aliases**: check, test framework
- **Example**: [curriculum-assessments.md](https://github.com/jburnhams/learning-research/blob/d6e1959/curriculum-assessments.md).
- **Near miss**: The testing effect: recalling in order to learn, so `retrieval-practice`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: test 736 / 144; harvest homonym 2; competency question 7
- **History**: 2026-11-29 added for T10 (competency question 7). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### probe (`probe`)

- **Definition**: Probe is an item given to check a skill or a misconception, not to practise it.
- **Scope**: Includes Flashtap's transfer rounds, held out of practice, and misconception probes. Excludes items whose answers feed practice (`item`).
- **Aliases**: transfer probe, misconception probe
- **Example**: [learning-assessment-design.md](https://github.com/jburnhams/learning-research/blob/d6e1959/learning-assessment-design.md): claim a misconception only from several probes over time.
- **Near miss**: A practice item that happens to show a misconception: it is practised and scored, so `item`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: probe 11 / 8; Flashtap's transfer kinds; competency question 7
- **History**: 2026-11-29 added for T10 (competency question 7). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).

### affect (`affect`)

- **Definition**: Affect is a property of a learner that says how play feels to them at the time: enjoyment, boredom or frustration.
- **Scope**: Includes what a learner reports (Flashtap's face ratings) and what software can only infer (quitting, long pauses, fast guessing). Excludes why a learner keeps playing, which is motivation (`engagement`).
- **Aliases**: enjoyment, boredom, frustration
- **Example**: [papers/wilson-2019-eighty-five-percent](https://github.com/jburnhams/learning-research/blob/d6e1959/papers/wilson-2019-eighty-five-percent/): boredom and anxiety mapped onto accuracy.
- **Near miss**: Motivation: a reason to keep playing, not a feeling at one moment (`engagement`).
- **Kind**: property
- **Status**: approved
- **Warrant**: frustrat- 9 / 7, bored 10 / 4 (thin: harvest); agenda L8; competency question 11
- **History**: 2026-11-29 added for T10 (competency question 11). 2026-11-30 approved (stage 1 adopted: rounds 1-2 passed J23, T9 94%, every value five items after probe rounds 3-4; Jonathan chose to adopt).
