# Rater prompt: learning taxonomy, stage 1, round 2

You are classifying 45 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo behind Flashtap, an app of tap-the-right-picture rounds for young learners that chooses what comes next from evidence of ability. The repo covers the curriculum (the early years to Key Stage 1 in England, and other English-speaking and international curricula) and learning science and adaptive learning. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all four questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/` and `repos/` are sources; `curriculum-*.md` and `learning-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading: a heading of "For Flashtap" means the item is the repo's own conclusion.
- area: the part of teaching a child through Flashtap that would change if the item were acted on. A curriculum's list of objectives or their order is `content`; a test or test framework, even one that lists content, is `assessment`. A tool or model takes the area of what it is used for: software that chooses the next activity, its difficulty or when to review (a scheduler, a policy, a bandit) is `sequencing`; a model that estimates what a learner knows or has forgotten is `learner-model`; the learning effect a scheduler rests on (spacing, retrieval) is `practice`. Whether a programme or product improves learning (a trial, an effect on attainment) is `evaluation`, unless the item says which teaching method made the difference, then it takes that method's area.
- subject: the subject the item names. Reading, phonics, spelling and writing are `literacy`; talk and vocabulary are `oral-language`. Use `cross-subject` when the item names no subject, or names two or more subjects (numeracy and literacy, say), whichever comes first; the first-named rule below does not apply to `subject`.
- authority: who stands behind the item. A source's item takes the source's kind (law or a statutory framework: `statute`; non-binding official or professional advice: `guidance`; a synthesis of many studies: `review`; one study, model or tool: `research`). A topic-doc finding under "Evidence" takes the authority of the source it reports; one under "For Flashtap", and anything from `design/`, is `proposal`.
- population: the learners the evidence comes from or the curriculum is written for, by its own labels. Up to the end of KS1, Year 2, Grade 2 or age 7: `early-years`; older pupils only: `school-age`; both: `mixed-age`; adults or university students: `adult`; no learners named (a model, a rule, a proposal that names none): `unstated`. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,subject,authority,population,note
```

## The questions and their values

- **area**: Which part of the work is it about? Values: `content`, `practice`, `assessment`, `evaluation`, `engagement`, `sequencing`, `governance`, `instruction`, `learner-model`
- **subject**: Which subject is it about? Values: `science`, `oral-language`, `literacy`, `maths`, `cross-subject`
- **authority**: How far does it bind Flashtap? Values: `review`, `statute`, `research`, `guidance`, `proposal`
- **population**: Which learners does the evidence come from? Values: `mixed-age`, `unstated`, `school-age`, `adult`, `early-years`

## Definitions of the values

### compliance (`governance`)

- **Definition**: Compliance is an area of the work that covers the rules a learning app for children must keep.
- **Scope**: Includes data protection, profiling, child safety, screen time, accessibility and AI guidance. Excludes design choices made for learning reasons (`engagement`, `instruction`).
- **Aliases**: governance, safety, privacy
- **Near miss**: WHO's screen-time advice is `governance`, though it is guidance, not law: `authority` sorts that.
- **Kind**: thing
- **Facet**: `area`

### proposal (`proposal`)

- **Definition**: Proposal is a level of authority that rests on our own reasoning, not yet adopted.
- **Scope**: Includes "For Flashtap" conclusions in topic docs and the designs in `design/`. Excludes the evidence a proposal cites.
- **Aliases**: design proposal
- **Near miss**: A finding bullet that reports a source's number: `review` or `research`, by its source.
- **Kind**: thing
- **Facet**: `authority`

### oral language (`oral-language`)

- **Definition**: Oral language is a subject that covers speaking, listening and vocabulary.
- **Scope**: Includes talk, listening comprehension, vocabulary and communication and language in the EYFS. Excludes reading words (`literacy`).
- **Aliases**: communication and language, vocabulary
- **Near miss**: Listening to a word and tapping its picture: vocabulary, so `oral-language`, though Flashtap files it under words.
- **Kind**: thing
- **Facet**: `subject`

### content (`content`)

- **Definition**: Content is an area of the work that covers what is learned and in what order.
- **Scope**: Includes curricula, objectives, progressions, skill graphs, word lists and Flashtap's packs. Excludes how the content is taught (`instruction`) or chosen for a learner (`sequencing`).
- **Aliases**: curriculum content
- **Near miss**: A curriculum's assessment framework: it describes a test, so it is `assessment`, even though it lists content.
- **Kind**: thing
- **Facet**: `area`

### learner model (`learner-model`)

- **Definition**: Learner model is an area of the work that covers how what a learner knows is estimated from their answers.
- **Scope**: Includes BKT, logistic models, Elo, IRT, deep knowledge tracing, cognitive diagnosis, knowledge spaces and forgetting models. Excludes what the estimate is used to choose (`sequencing`).
- **Aliases**: student model
- **Near miss**: IRT used to calibrate a national test's items: about building the test, so `assessment`.
- **Kind**: thing
- **Facet**: `area`

### adult (`adult`)

- **Definition**: Adult is a population of learners studied after school.
- **Scope**: Includes undergraduates and online adult learners.
- **Aliases**: college students
- **Near miss**: A Duolingo dataset with unknown ages: `unstated`.
- **Kind**: thing
- **Facet**: `population`

### assessment (`assessment`)

- **Definition**: Assessment is an area of the work that covers how knowing is observed and judged.
- **Scope**: Includes national tests and checks, teacher assessment, item and distractor design, transfer forms and misconception probes. Excludes judging whether a whole programme teaches (`evaluation`).
- **Aliases**: testing
- **Near miss**: A trial's outcome measure such as PTM5: it judges the programme, so `evaluation`.
- **Kind**: thing
- **Facet**: `area`

### primary research (`research`)

- **Definition**: Primary research is a level of authority that rests on one study, model or tool.
- **Scope**: Includes single trials, observational studies, simulations, model papers and code repositories. Excludes syntheses (`review`).
- **Aliases**: research, primary study
- **Near miss**: A theory review such as Ryan and Deci 2000 with no pooled effects: `research`, one argument, not a synthesis.
- **Kind**: thing
- **Facet**: `authority`

### instruction (`instruction`)

- **Definition**: Instruction is an area of the work that covers how something new is taught.
- **Scope**: Includes explicit teaching, demonstrations, worked examples, scaffolds, feedback after an answer, representations and named teaching approaches (mastery teaching, Montessori, play). Excludes practising what is already taught (`practice`).
- **Aliases**: teaching
- **Near miss**: Retrieval practice with feedback: the feedback is instruction only when the item is about the feedback; about recalling, it is `practice`.
- **Kind**: thing
- **Facet**: `area`

### mixed age (`mixed-age`)

- **Definition**: Mixed age is a population of learners that spans two or more of the other values.
- **Scope**: Includes meta-analyses across ages and toolkits averaged across ages.
- **Aliases**: all ages
- **Near miss**: A review that reports early years separately: sort by the part the item quotes.
- **Kind**: thing
- **Facet**: `population`

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers how to tell whether a programme or app teaches.
- **Scope**: Includes trials, effect sizes of whole programmes, outcome measures, metrics and learning curves. Excludes judging one learner's knowing (`assessment`).
- **Aliases**: impact evaluation
- **Near miss**: A spacing experiment's delayed test: it measures one practice effect, so the item is `practice`; `evaluation` is for whether a whole programme or app teaches.
- **Kind**: thing
- **Facet**: `area`

### maths (`maths`)

- **Definition**: Maths is a subject that covers number, measures, shape and data.
- **Scope**: Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`.
- **Aliases**: mathematics, numeracy
- **Near miss**: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **Kind**: thing
- **Facet**: `subject`

### science (`science`)

- **Definition**: Science is a subject that covers the natural world and how it is studied.
- **Scope**: Includes KS1 science, understanding the world in the EYFS and later subjects not yet named. Excludes maths and literacy.
- **Aliases**: understanding the world
- **Near miss**: Sorting animals by kind in a game: `science` content practised through a sort mechanic.
- **Kind**: thing
- **Facet**: `subject`

### engagement (`engagement`)

- **Definition**: Engagement is an area of the work that covers why a learner keeps playing and how play feels.
- **Scope**: Includes motivation, rewards, cheers and scores, games, affect, choice and the adult's part in play. Excludes rules on stopping and screen time (`governance`).
- **Aliases**: motivation
- **Near miss**: ICO standard 5 on sticky features: a rule that binds, so `governance`.
- **Kind**: thing
- **Facet**: `area`

### evidence review (`review`)

- **Definition**: Evidence review is a level of authority that rests on a synthesis of many studies.
- **Scope**: Includes meta-analyses, practice guides, evidence panels and inspectorate research reviews. Excludes one study (`research`) and reviewing a skill again (`practice`).
- **Aliases**: review, meta-analysis
- **Near miss**: Ofsted's subject report: inspection findings from visits, sorted `review` because it synthesises many schools.
- **Kind**: thing
- **Facet**: `authority`

### practice (`practice`)

- **Definition**: Practice is an area of the work that covers how learning is consolidated after it is taught.
- **Scope**: Includes retrieval practice, spacing, interleaving, fluency practice and review of known skills. Excludes how software picks the next item (`sequencing`).
- **Aliases**: consolidation
- **Near miss**: A review scheduler such as FSRS: it chooses when to review, so it is `sequencing`; the spacing effect it rests on is `practice`.
- **Kind**: thing
- **Facet**: `area`

### sequencing (`sequencing`)

- **Definition**: Sequencing is an area of the work that covers how software chooses what a learner does next and how hard it is.
- **Scope**: Includes difficulty steps, target success rates, policies, bandits, reinforcement learning and review schedulers. Excludes how knowledge is estimated (`learner-model`).
- **Aliases**: item selection, scheduling
- **Near miss**: The 85% rule: about how hard practice should be, so `sequencing`, though it is a learning-science result.
- **Kind**: thing
- **Facet**: `area`

### unstated (`unstated`)

- **Definition**: Unstated is a population of learners value used when the item names no learners.
- **Scope**: Includes our own proposals, models described in maths, laws and datasets with no ages. Not a catch-all: an item that names learners takes their value. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
- **Aliases**: no population
- **Near miss**: A law written for children: `early-years` when it names the age range, else `unstated`.
- **Kind**: thing
- **Facet**: `population`

### older pupil (`school-age`)

- **Definition**: Older pupil is a population of learners older than KS1 and still at school.
- **Scope**: Includes KS2 onwards and Grade 3 onwards.
- **Aliases**: school age, older pupils
- **Near miss**: A KS2 test framework: `school-age`, though Flashtap reads it for KS1 content it assumes.
- **Kind**: thing
- **Facet**: `population`

### statute (`statute`)

- **Definition**: Statute is a level of authority that binds Flashtap: law, statutory frameworks and regulators' codes.
- **Scope**: Includes the EYFS framework, the national curriculum, statutory assessment frameworks and the ICO Children's code. Excludes official advice that does not bind (`guidance`).
- **Aliases**: statutory, law
- **Near miss**: Development Matters: published by the DfE but non-statutory, so `guidance`.
- **Kind**: thing
- **Facet**: `authority`

### early childhood (`early-years`)

- **Definition**: Early childhood is a population of learners from birth to the end of KS1, or the same stage elsewhere.
- **Scope**: Includes preschool, Reception, Year 1 and 2, kindergarten to Grade 2, P1-P2. Ages appear only as the curricula's labels.
- **Aliases**: early years, young children
- **Near miss**: A meta-analysis of ages 6-25: `mixed-age`.
- **Kind**: thing
- **Facet**: `population`

### guidance (`guidance`)

- **Definition**: Guidance is a level of authority that advises without binding.
- **Scope**: Includes non-statutory guidance, NCETM materials, WHO and UNICEF guidance and professional frameworks. Excludes syntheses of studies (`review`).
- **Aliases**: non-statutory guidance
- **Near miss**: The EEF Toolkit: it synthesises studies, so `review`.
- **Kind**: thing
- **Facet**: `authority`

### literacy (`literacy`)

- **Definition**: Literacy is a subject that covers reading and writing.
- **Scope**: Includes phonological awareness, phonics, word reading, fluency, comprehension, spelling, handwriting and composition. Excludes talk and vocabulary before reading (`oral-language`).
- **Aliases**: reading, English
- **Near miss**: Vocabulary taught through shared reading: about words heard, so `oral-language`.
- **Kind**: thing
- **Facet**: `subject`

### cross-subject (`cross-subject`)

- **Definition**: Cross-subject is a subject value used when an item names no subject or holds for several.
- **Scope**: Includes learning-science results, learner models, privacy rules and engagement findings not tied to a subject. Not a catch-all: an item that names one subject takes that value.
- **Aliases**: general learning
- **Near miss**: A spacing study on maths facts: it names maths, so `maths`. A framework with a numeracy guide and a literacy guide names two subjects, so `cross-subject`, even when one is named first.
- **Kind**: thing
- **Facet**: `subject`

## Items

```csv
id,item,from
h01,"[How to tell whether Flashtap teaches (L11) / For Flashtap] A small share of engine choices randomised and logged (Flashtap already logs candidates and chances), so policies can be compared offline.",learning-evaluation.md
h02,"What's past is prologue: relations between early mathematics knowledge and high school achievement: In the US NICHD SECCYD cohort (about 830 to 1,050 children), maths skill at 54 months (mostly counting and simple addition and subtraction) predicted maths at age 15 (β = .24 per SD, with heavy controls), and growth in maths between 54 months and first grade predicted it even more (β = .36); correlational.",papers/watts-2014-past-is-prologue/
h03,[The progression in early reading (C6) / For Flashtap] Place by letter knowledge: skip letter drilling for a child who already knows letters (NELP Table 3.4).,curriculum-early-reading.md
h04,"Curriculum and Assessment Review: final report, ""Building a world-class curriculum for all"": The review keeps the 2014 national curriculum's architecture (""evolution not revolution"", p.",curricula/england-curriculum-assessment-review/
h05,"[What England requires from the EYFS to the end of KS1 (C1) / Evidence] EYFS (curricula/england-eyfs-framework): seven areas, 17 ELGs, judged once, best fit, ""expected"" or ""emerging""; the ELGs ""should not be used as a curriculum"" (§1.8). The Sept 2026 edition's maths and literacy ELGs are the ones in flashtap/src/flashtap/packs/curriculum-uk-eyfs.toml.",curriculum-england-eyfs-ks1.md
h06,"[Sequencing and review scheduling (L6) / For Flashtap] Review priority from predicted recall at the moment of choice, with a model that handles gaps of minutes as well as days (FSRS-7-like short-term stability, or HLR with no per-item features).",learning-sequencing-scheduling.md
h07,"GDINA: The Generalized DINA Model Framework (CRAN reference manual): The manual of the standard R package for cognitive diagnosis models. Each learner is a pattern of mastered and unmastered attributes, and each item's chance of success depends only on the attributes its Q-matrix row requires.",repos/gdina-r/
h08,[What England requires from the EYFS to the end of KS1 (C1) / For Flashtap] The revised national curriculum will change KS1 (C2): version the KS1 packs from the start.,curriculum-england-eyfs-ks1.md
h09,"A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on Intrinsic Motivation: Across 128 experiments, expected tangible rewards given for doing, finishing or doing well at an interesting task lowered later free-choice time on it (d = -0.40, -0.36, -0.28), more so in children than college students; positive verbal feedback raised it in ...",papers/deci-1999-rewards-meta/
h10,"[Learner models with little data per child (L5) / Evidence] Baselines: on 349,923,850 Anki reviews, a zero-parameter moving average (log loss 0.337) ties FSRS-7 (0.340); HLR (0.469) and ACT-R (0.403) lose to the plain average (0.395) (repos/srs-benchmark).",learning-learner-models.md
h11,"Improving Mathematics in the Early Years and Key Stage 1 (EEF guidance report): Five recommendations for teaching maths to children aged 3 to 7 (practitioners' knowledge of developmental progressions, daily maths time, manipulatives linked to ideas, teaching that builds on assessed knowledge, brief regular targeted support), with no ...",reviews/eef-early-maths/
h12,"[What England requires from the EYFS to the end of KS1 (C1) / Evidence] Development Matters (curricula/england-development-matters): three bands; ""There is no value in rushing to 10"" (p. 4); composition of 2 to 5 first (p. 96); practice texts hold only taught GPCs (p. 82).",curriculum-england-eyfs-ks1.md
h13,"Mathematics guidance: key stages 1 and 2 (ready-to-progress criteria): The DfE's own core of the primary maths curriculum: a short list of ""ready-to-progress criteria"" per year in six strands (NPV, NF, AS, MD, F, G), each with representations, sentence stems and example assessment questions, plus a fact-fluency order: all ...",curricula/england-maths-guidance-ks1-ks2/
h14,[Assessment design for item templates and transfer (L7) / Evidence] Distractors and misconceptions: MC-DINA ties each coded distractor to a missing attribute; SISM separates misconception from non-mastery (repos/gdina-r); claim a misconception only from several probes over time (Brock and Taber 2020) and use distractor-driven items (Sadler 1998) ...,learning-assessment-design.md
h15,"Common Core State Standards for English Language Arts and Literacy in History/Social Studies, Science, and Technical Subjects: The US English standards for K to 12; for early reading, the Foundational Skills strand sets print concepts, phonological awareness (K-1), phonics and word recognition and fluency (K-5) by grade, ending phonological awareness in Grade 1 with full segmentation ...",curricula/us-common-core-ela/
h16,"[How hard the next item should be (L2) / Evidence] Mindspark placement: 4-5 items a level, climb at 75% or more, stop at 25% or less (papers/muralidharan-2019-mindspark App. C.2).",learning-difficulty.md
h17,"FSRS4Anki (open-spaced-repetition/fsrs4anki GitHub README): The README of FSRS4Anki, which brought the FSRS memory model to Anki as two parts: a scheduler that replaces Anki's own, and an optimiser that fits the parameters to one user's review history.",repos/fsrs4anki/
h18,"[The progression in early number, to the end of KS1 (C4) / Evidence: what is evidence] Addition before symbols: from about 3, children solve hidden-counter addition (3 under a cover, add 1, say 4) (Jordan et al. 2022 via best start part 3); no written equations before Year 1.",curriculum-early-number.md
h19,"Benchmarks: literacy and English (Curriculum for Excellence): Scotland's early reading expectations name sounds, letter blends, rhyme and ""sight vocabulary/tricky words"", but give no grapheme-phoneme order and do not name synthetic phonics; context clues are a listed reading strategy at both Early and First level, unlike England's Reading Framework.",curricula/scotland-benchmarks-literacy/
h20,"[The progression in early number, to the end of KS1 (C4) / Evidence: what is evidence] Knower levels before the cardinal principle: children who recite to ten and count one-to-one still pass through one-, two-, three- and four-knower levels on Give-N, and only cardinal-principle knowers know that adding one moves one word on (papers/sarnecka-2008-counting-number).",curriculum-early-number.md
h21,"National curriculum in England: primary curriculum (key stages 1 and 2, all subjects): The primary half of the national curriculum in one file: the same chapters 1-7 and the same KS1-2 programmes of study for English (with both appendices and the glossary), mathematics, science and the foundation subjects as the separate documents, with languages statutory only at KS2.",curricula/england-nc-primary/
h22,"[Spelling, handwriting, grammar and composition in KS1 (C7) / Evidence] NC English (curricula/england-nc-english): phoneme-grapheme correspondences are ""more variable"" than grapheme-phoneme ones, so spelling needs more word-specific rehearsal (p. 13); positional spelling rules and common exception words by year (Appendix 1 pp. 2-10).",curriculum-writing-spelling.md
h23,"The ICAP Framework: Linking Cognitive Engagement to Active Learning Outcomes: Sorting what a learner overtly does into four modes (Passive: receiving; Active: manipulating; Constructive: generating something new; Interactive: building on a partner's ideas in turn), the authors predict and find in reinterpreted studies that learning rises I > C > A > P.",papers/chi-2014-icap/
h24,"[Sequencing and review scheduling (L6) / Evidence] Arrival rate: a Leitner queue model predicts, and a Mechanical Turk test confirmed, that introducing new items too fast piles them in deck 1 and mastery falls towards zero (papers/reddy-2016-unbounded-learning).",learning-sequencing-scheduling.md
h25,"Preparing for Literacy: Improving Communication, Language and Literacy in the Early Years (EEF guidance report): Seven recommendations for ages 3 to 5 (prioritise communication and language; a balanced approach to early reading under the Simple View; writing capability and motivation; self-regulation; parents and shared reading; purposeful assessment; targeted ...",reviews/eef-preparing-for-literacy/
h26,"[How hard the next item should be (L2) / For Flashtap] The engine chooses for the child (Metcalfe); child choice stays for engagement, between two activities.",learning-difficulty.md
h27,"[Is England's curriculum changing? (C2) / Evidence] Review (curricula/england-curriculum-assessment-review): ""greater emphasis on fluency in number in KS1 ... number bonds and addition and subtraction"" (pp. 94, 96); grammar naming in KS1 ""not developmentally appropriate"" (pp. 75, 78); phonics check kept (p.",curriculum-review-2025.md
h28,"EEF Teaching and Learning Toolkit: Mastery learning: Fixed outcomes, variable time: ""Moderate impact for very low cost based on limited evidence"", +5 months on average from 80 studies (EEF months, averaged across ages and studies), +8 in primary and +6 in maths, with a high bar for mastery ""(usually 80% to 90% ...",reviews/eef-toolkit-mastery-learning/
h29,"[Sequencing and review scheduling (L6) / Evidence] When to review: optimal review rate proportional to the chance of forgetting, observational support from Duolingo (papers/tabibian-2019-memorize); half-life regression cut error by at least 45% against Leitner, and the version without per-word features gave +12.0% next-day activity across 3.3M ...",learning-sequencing-scheduling.md
h30,"Global Proficiency Framework for Mathematics and for Reading, Grades 1 to 9, and the SDG 4.1.1 Minimum Proficiency Levels: The UN's common yardstick for SDG 4.1.1. In maths, to meet ""global minimum proficiency"" at the end of grade 2 a learner counts, reads, writes and orders numbers to 100, skip-counts by twos and tens, adds and subtracts within 20, and doubles up to 10 (maths pp.",curricula/unesco-gpf-maths/
h31,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] Data: only 16% of countries guarantee data privacy in education by law; 89% of 163 pandemic-era products could track children (reviews/unesco-gem-2023-technology).",learning-safety-privacy.md
h32,"Cognitive science approaches in the classroom: a review of the evidence (EEF, 2021): Of the cognitive science strategies tested in real classrooms, retrieval practice (moderate effects, against restudy) and spacing (small, d about 0.1 to 0.2) have the widest support, interleaving has moderate to large effects but only for strategy choice in ...",reviews/eef-cognitive-science-review/
h33,"[How other curricula order early maths and literacy (C3) / Evidence] Shared order: no regrouping before regrouping in Singapore P1 (curricula/singapore-primary-maths-2021 p. 31), Hong Kong (p. 83), the UNESCO framework (pp. 67-68) and the US progressions (curricula/us-common-core-progressions NBT p. 7).",curriculum-international.md
h34,"NCETM Early Years Typical Progression Chart: Cardinality and Counting (one of six key areas): Only one of the NCETM's six key areas of early mathematics is stored (cardinality and counting, December 2018); it is the PDF form of the page in ncetm-cardinality-counting, so the other five areas (comparison, composition, pattern, shape and space, measures, ...",guidance/ncetm-six-key-areas/
h35,"[Child safety, privacy, screen time and accessibility (L10) / For Flashtap] A gentle session length prompt for grown-ups (default off is fine, never a lock-out a child sees as punishment).",learning-safety-privacy.md
h36,"Realising the Ambition: Being Me: Scotland's guidance for ages birth to the end of Primary 1 argues for play-based, developmental practice ""not ... rigid lines of progression"", and wants play pedagogies carried into early primary; it names no phonics programme and gives no number targets.",curricula/scotland-realising-the-ambition/
h37,"[Motivation and engagement for young children (L8) / Evidence] Apps: of 124 popular ""educational"" apps, 58% scored 4 or less of 12; free apps more distracting, through adverts and rewards for every tap (papers/meyer-2021-apps-four-pillars). GraphoGame worked with an adult, not alone (reviews/unesco-gem-2023-technology p. 78).",learning-motivation.md
h38,"Cambridge Early Years: programme landing page: Only the marketing page for Cambridge Early Years is stored, not the framework: it says the programme is for ""3-6 year olds"", is ""child-centred, play-based"" and lets children ""develop at their own pace"", and nothing about what is taught or in what order.",curricula/cambridge-early-years/
h39,"[Motivation and engagement for young children (L8) / For Flashtap] The all-time score per learner is a contingent, tally-style reward: test whether it changes free-choice play (H5) before adding streaks; no leaderboard or comparison with other learners.",learning-motivation.md
h40,"Age appropriate design: a code of practice for online services (the Children's code): The Children's code holds any online service likely to be used by children in the UK, including free and not-for-profit educational apps, to 15 standards: the child's best interests first; a DPIA; high-privacy defaults; data minimisation; no sharing; ...",specs/ico-childrens-code/
h41,"[Spelling, handwriting, grammar and composition in KS1 (C7) / Evidence] Writing framework 2025 (curricula/england-writing-framework): Simple View of Writing; handwriting and spelling explicit from Reception; composition oral first; ""quality is more important than length""; low-stakes spelling retrieval (p. 44); typing not before upper KS2 (p. 46).",curriculum-writing-spelling.md
h42,"Global Education Monitoring Report 2023: Technology in education: a tool on whose terms?: There is ""little robust evidence on digital technology's added value in education"": reviews find small to medium positive effects, much of the evidence comes from sellers, adaptive software helps mainly low performers and when it supplements rather than ...",reviews/unesco-gem-2023-technology/
h43,"[Assessment design for item templates and transfer (L7) / Evidence] Transfer forms: curricula name them (NI shapes regardless of size, colour, orientation; Scotland ""new and unfamiliar situations""; curriculum-international.md); counting arrangement and object kind are difficulty variables (curriculum-early-number.md).",learning-assessment-design.md
h44,"The 2 Sigma Problem: The Search for Methods of Group Instruction as Effective as One-to-One Tutoring: In two University of Chicago dissertations, pupils in grades 4, 5 and 8 taught one-to-one by a tutor with formative tests and correction scored about 2 standard deviations above a conventional class (the average tutored pupil above 98% of the control class), ...",papers/bloom-1984-two-sigma/
h45,"[Evidence for educational apps and adaptive software for children of about 3 to 7 (L9) / Evidence] LMIC personalised learning g = 0.18, adapting to level 0.35 (reviews/major-2021-personalised-lmic); Mindspark +0.36 SD (papers/muralidharan-2019-mindspark); US personalised learning maths 0.27, larger in K-5, few schools let pupils move at their own pace (papers/pane-2015-personalized-learning).",learning-edtech-evidence.md
```
