# Rater prompt: learning taxonomy, stage 1, round 1

You are classifying 45 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo behind Flashtap, an app of tap-the-right-picture rounds for young learners that chooses what comes next from evidence of ability. The repo covers the curriculum (the early years to Key Stage 1 in England, and other English-speaking and international curricula) and learning science and adaptive learning. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all four questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/` and `repos/` are sources; `curriculum-*.md` and `learning-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading: a heading of "For Flashtap" means the item is the repo's own conclusion.
- area: the part of teaching a child through Flashtap that would change if the item were acted on. A curriculum's list of objectives or their order is `content`; a test or test framework, even one that lists content, is `assessment`. A tool or model takes the area of what it is used for: software that chooses the next activity, its difficulty or when to review (a scheduler, a policy, a bandit) is `sequencing`; a model that estimates what a learner knows or has forgotten is `learner-model`; the learning effect a scheduler rests on (spacing, retrieval) is `practice`. Whether a programme or product improves learning (a trial, an effect on attainment) is `evaluation`, unless the item says which teaching method made the difference, then it takes that method's area.
- subject: the subject the item names. Reading, phonics, spelling and writing are `literacy`; talk and vocabulary are `oral-language`. Use `cross-subject` only when the item names no subject or several.
- authority: who stands behind the item. A source's item takes the source's kind (law or a statutory framework: `statute`; non-binding official or professional advice: `guidance`; a synthesis of many studies: `review`; one study, model or tool: `research`). A topic-doc finding under "Evidence" takes the authority of the source it reports; one under "For Flashtap", and anything from `design/`, is `proposal`.
- population: the learners the evidence comes from or the curriculum is written for, by its own labels. Up to the end of KS1, Year 2, Grade 2 or age 7: `early-years`; older pupils only: `school-age`; both: `mixed-age`; adults or university students: `adult`; no learners named (a model, a rule, a proposal that names none): `unstated`.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,subject,authority,population,note
```

## The questions and their values

- **area**: Which part of the work is it about? Values: `content`, `assessment`, `learner-model`, `governance`, `sequencing`, `evaluation`, `engagement`, `instruction`, `practice`
- **subject**: Which subject is it about? Values: `science`, `oral-language`, `maths`, `cross-subject`, `literacy`
- **authority**: How far does it bind Flashtap? Values: `research`, `proposal`, `statute`, `guidance`, `review`
- **population**: Which learners does the evidence come from? Values: `school-age`, `early-years`, `adult`, `unstated`, `mixed-age`

## Definitions of the values

### guidance (`guidance`)

- **Definition**: Guidance is a level of authority that advises without binding.
- **Scope**: Includes non-statutory guidance, NCETM materials, WHO and UNICEF guidance and professional frameworks. Excludes syntheses of studies (`review`).
- **Aliases**: non-statutory guidance
- **Near miss**: The EEF Toolkit: it synthesises studies, so `review`.
- **Kind**: thing
- **Facet**: `authority`

### assessment (`assessment`)

- **Definition**: Assessment is an area of the work that covers how knowing is observed and judged.
- **Scope**: Includes national tests and checks, teacher assessment, item and distractor design, transfer forms and misconception probes. Excludes judging whether a whole programme teaches (`evaluation`).
- **Aliases**: testing
- **Near miss**: A trial's outcome measure such as PTM5: it judges the programme, so `evaluation`.
- **Kind**: thing
- **Facet**: `area`

### practice (`practice`)

- **Definition**: Practice is an area of the work that covers how learning is consolidated after it is taught.
- **Scope**: Includes retrieval practice, spacing, interleaving, fluency practice and review of known skills. Excludes how software picks the next item (`sequencing`).
- **Aliases**: consolidation
- **Near miss**: A review scheduler such as FSRS: it chooses when to review, so it is `sequencing`; the spacing effect it rests on is `practice`.
- **Kind**: thing
- **Facet**: `area`

### governance (`governance`)

- **Definition**: Governance is an area of the work that covers the rules a learning app for children must keep.
- **Scope**: Includes data protection, profiling, child safety, screen time, accessibility and AI guidance. Excludes design choices made for learning reasons (`engagement`, `instruction`).
- **Aliases**: safety, privacy
- **Near miss**: WHO's screen-time advice is `governance`, though it is guidance, not law: `authority` sorts that.
- **Kind**: thing
- **Facet**: `area`

### statute (`statute`)

- **Definition**: Statute is a level of authority that binds Flashtap: law, statutory frameworks and regulators' codes.
- **Scope**: Includes the EYFS framework, the national curriculum, statutory assessment frameworks and the ICO Children's code. Excludes official advice that does not bind (`guidance`).
- **Aliases**: statutory, law
- **Near miss**: Development Matters: published by the DfE but non-statutory, so `guidance`.
- **Kind**: thing
- **Facet**: `authority`

### unstated (`unstated`)

- **Definition**: Unstated is a population of learners value used when the item names no learners.
- **Scope**: Includes our own proposals, models described in maths, laws and datasets with no ages. Not a catch-all: an item that names learners takes their value.
- **Aliases**: no population
- **Near miss**: A law written for children: `early-years` when it names the age range, else `unstated`.
- **Kind**: thing
- **Facet**: `population`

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
- **Near miss**: A spacing study on maths facts: it names maths, so `maths`.
- **Kind**: thing
- **Facet**: `subject`

### proposal (`proposal`)

- **Definition**: Proposal is a level of authority that rests on our own reasoning, not yet adopted.
- **Scope**: Includes "For Flashtap" conclusions in topic docs and the designs in `design/`. Excludes the evidence a proposal cites.
- **Aliases**: design proposal
- **Near miss**: A finding bullet that reports a source's number: `review` or `research`, by its source.
- **Kind**: thing
- **Facet**: `authority`

### instruction (`instruction`)

- **Definition**: Instruction is an area of the work that covers how something new is taught.
- **Scope**: Includes explicit teaching, demonstrations, worked examples, scaffolds, feedback after an answer, representations and named teaching approaches (mastery teaching, Montessori, play). Excludes practising what is already taught (`practice`).
- **Aliases**: teaching
- **Near miss**: Retrieval practice with feedback: the feedback is instruction only when the item is about the feedback; about recalling, it is `practice`.
- **Kind**: thing
- **Facet**: `area`

### maths (`maths`)

- **Definition**: Maths is a subject that covers number, measures, shape and data.
- **Scope**: Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`.
- **Aliases**: mathematics, numeracy
- **Near miss**: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **Kind**: thing
- **Facet**: `subject`

### adult (`adult`)

- **Definition**: Adult is a population of learners studied after school.
- **Scope**: Includes undergraduates and online adult learners.
- **Aliases**: college students
- **Near miss**: A Duolingo dataset with unknown ages: `unstated`.
- **Kind**: thing
- **Facet**: `population`

### sequencing (`sequencing`)

- **Definition**: Sequencing is an area of the work that covers how software chooses what a learner does next and how hard it is.
- **Scope**: Includes difficulty steps, target success rates, policies, bandits, reinforcement learning and review schedulers. Excludes how knowledge is estimated (`learner-model`).
- **Aliases**: item selection, scheduling
- **Near miss**: The 85% rule: about how hard practice should be, so `sequencing`, though it is a learning-science result.
- **Kind**: thing
- **Facet**: `area`

### school age (`school-age`)

- **Definition**: School age is a population of learners older than KS1 and still at school.
- **Scope**: Includes KS2 onwards and Grade 3 onwards.
- **Aliases**: older pupils
- **Near miss**: A KS2 test framework: `school-age`, though Flashtap reads it for KS1 content it assumes.
- **Kind**: thing
- **Facet**: `population`

### science (`science`)

- **Definition**: Science is a subject that covers the natural world and how it is studied.
- **Scope**: Includes KS1 science, understanding the world in the EYFS and later subjects not yet named. Excludes maths and literacy.
- **Aliases**: understanding the world
- **Near miss**: Sorting animals by kind in a game: `science` content practised through a sort mechanic.
- **Kind**: thing
- **Facet**: `subject`

### content (`content`)

- **Definition**: Content is an area of the work that covers what is learned and in what order.
- **Scope**: Includes curricula, objectives, progressions, skill graphs, word lists and Flashtap's packs. Excludes how the content is taught (`instruction`) or chosen for a learner (`sequencing`).
- **Aliases**: curriculum content
- **Near miss**: A curriculum's assessment framework: it describes a test, so it is `assessment`, even though it lists content.
- **Kind**: thing
- **Facet**: `area`

### research (`research`)

- **Definition**: Research is a level of authority that rests on one study, model or tool.
- **Scope**: Includes single trials, observational studies, simulations, model papers and code repositories. Excludes syntheses (`review`).
- **Aliases**: primary study
- **Near miss**: A theory review such as Ryan and Deci 2000 with no pooled effects: `research`, one argument, not a synthesis.
- **Kind**: thing
- **Facet**: `authority`

### mixed age (`mixed-age`)

- **Definition**: Mixed age is a population of learners that spans two or more of the other values.
- **Scope**: Includes meta-analyses across ages and toolkits averaged across ages.
- **Aliases**: all ages
- **Near miss**: A review that reports early years separately: sort by the part the item quotes.
- **Kind**: thing
- **Facet**: `population`

### learner model (`learner-model`)

- **Definition**: Learner model is an area of the work that covers how what a learner knows is estimated from their answers.
- **Scope**: Includes BKT, logistic models, Elo, IRT, deep knowledge tracing, cognitive diagnosis, knowledge spaces and forgetting models. Excludes what the estimate is used to choose (`sequencing`).
- **Aliases**: student model
- **Near miss**: IRT used to calibrate a national test's items: about building the test, so `assessment`.
- **Kind**: thing
- **Facet**: `area`

### engagement (`engagement`)

- **Definition**: Engagement is an area of the work that covers why a learner keeps playing and how play feels.
- **Scope**: Includes motivation, rewards, cheers and scores, games, affect, choice and the adult's part in play. Excludes rules on stopping and screen time (`governance`).
- **Aliases**: motivation
- **Near miss**: ICO standard 5 on sticky features: a rule that binds, so `governance`.
- **Kind**: thing
- **Facet**: `area`

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers how to tell whether a programme or app teaches.
- **Scope**: Includes trials, effect sizes of whole programmes, outcome measures, metrics and learning curves. Excludes judging one learner's knowing (`assessment`).
- **Aliases**: impact evaluation
- **Near miss**: A spacing experiment's delayed test: it measures one practice effect, so the item is `practice`; `evaluation` is for whether a whole programme or app teaches.
- **Kind**: thing
- **Facet**: `area`

### early years (`early-years`)

- **Definition**: Early years is a population of learners from the EYFS to the end of KS1, or the same stage elsewhere.
- **Scope**: Includes preschool, Reception, Year 1 and 2, kindergarten to Grade 2, P1-P2. Ages appear only as the curricula's labels.
- **Aliases**: young children
- **Near miss**: A meta-analysis of ages 6-25: `mixed-age`.
- **Kind**: thing
- **Facet**: `population`

### review (`review`)

- **Definition**: Review is a level of authority that rests on a synthesis of many studies.
- **Scope**: Includes meta-analyses, practice guides, evidence panels and inspectorate research reviews. Excludes one study (`research`) and reviewing a skill again (`practice`).
- **Aliases**: evidence review, meta-analysis
- **Near miss**: Ofsted's subject report: inspection findings from visits, sorted `review` because it synthesises many schools.
- **Kind**: thing
- **Facet**: `authority`

### oral language (`oral-language`)

- **Definition**: Oral language is a subject that covers speaking, listening and vocabulary.
- **Scope**: Includes talk, listening comprehension, vocabulary and communication and language in the EYFS. Excludes reading words (`literacy`).
- **Aliases**: communication and language, vocabulary
- **Near miss**: Listening to a word and tapping its picture: vocabulary, so `oral-language`, though Flashtap files it under words.
- **Kind**: thing
- **Facet**: `subject`

## Items

```csv
id,item,from
r01,"Letters and Sounds: Principles and Practice of High Quality Phonics: The 2007 DfES phonics programme Flashtap's default pack follows: six phases, with Phase Two teaching 19 letters in five weekly sets (s a t p / i n m d / g o c k / ck e u r / h b f,ff l,ll ss) and five tricky words, Phase Three 25 more graphemes so each of ...",curricula/england-letters-and-sounds/
r02,"[Spelling, handwriting, grammar and composition in KS1 (C7) / Evidence] GPS test (KS2, curricula/england-gps-test-framework): 70 marks, 66-84% selected response, a 20-word dictated spelling paper; assumes KS1 grammar and spelling are consolidated.",curriculum-writing-spelling.md
r03,"Changing how literacy is taught: evidence on synthetic phonics (stored as ""Teaching to teach"" literacy): When English local authorities got a literacy consultant to train schools in synthetic phonics (2005-2010), children in the first trained schools scored about 0.2 to 0.3 SD higher on age-5 teacher-assessed literacy and about 0.07 SD on age-7 reading, but on ...",papers/machin-2018-synthetic-phonics/
r04,[Oral language and vocabulary (C8) / Evidence] Vocabulary and comprehension: receptive vocabulary predicts later comprehension r = .25 against grammar .64 (reviews/nelp-2008 p. 75); taught vocabulary transfers about d = 0.1 to standardised comprehension (reviews/castles-2018-reading-wars).,curriculum-oral-language.md
r05,"National curriculum in England: English programmes of study (key stages 1 and 2, with spelling and grammar appendices): England's statutory English for ages 5 to 11, with KS1 set out year by year ""to reflect the rapid pace of development in word reading"": phonics is ""the route to decode words"", Year 1 readers respond ""speedily with the correct sound to graphemes ...",curricula/england-nc-english/
r06,"[The progression in early number, to the end of KS1 (C4) / For Flashtap] Fact skills need a fluency state from response time, not only accuracy (Ofsted's ""get by""); Flashtap already reports fluency, and the KS1 pack should make automatic recall of facts within 10 the target named in the curriculum mapping.",curriculum-early-number.md
r07,"A Region of Proximal Learning Model of Study Time Allocation: When people choose what to study, they skip what they already know, start with the easiest items not yet learned, and stop on an item when they feel they have stopped learning (not when they reach a criterion); the authors say it is still open whether this is the best strategy.",papers/metcalfe-2005-proximal-learning/
r08,[The progression in early reading (C6) / Evidence] WWC: phonemic awareness linked to letters Strong; decoding and word writing Strong (reviews/wwc-foundational-reading).,curriculum-early-reading.md
r09,"Reception baseline assessment framework: England's statutory on-entry check in the first six weeks of reception is a one-to-one, untimed, routed assessment on a touchscreen (at least 9.7 inches) with a practitioner on a second device: 40 marks, under 20 minutes, half mathematics (select, count, ...",curricula/england-reception-baseline/
r10,"[Sequencing and review scheduling (L6) / Evidence] RL and bandits: 21 of 41 studies found RL policies significantly better, winning with flashcard-style tasks plus memory models (11 of 14) and losing for interdependent content (0 of 8) (papers/doroudi-2019-rl-sequencing); ZPDES and RiARiT bandits beat an expert sequence with about 400 pupils (papers/clement-2015-bandits-its).",learning-sequencing-scheduling.md
r11,"[Assessment design for item templates and transfer (L7) / Evidence] ECD: student, evidence, task and assembly models delivered by activity selection, presentation, response processing and summary scoring; task variables ""systematically manipulate the evidential value""; ignoring dependence ""can lead to over-counting evidence"" (papers/mislevy-2003-ecd p.",learning-assessment-design.md
r12,"Japan, Course of Study: elementary mathematics (2008 edition, English translation) and the 2017 elementary General Provisions: Japan's grade 1-2 mathematics (in the 2008 Course of Study, the edition stored here, which the 2017 revision replaced) puts 2-digit numbers, simple 3-digit numbers and ""ten as a unit"" in grade 1 and the whole multiplication table (""to be able to correctly ...",curricula/japan-course-of-study-maths/
r13,"[How to tell whether Flashtap teaches (L11) / Evidence] Learning vs performance: spacing, variation and testing hurt practice performance and help retention (papers/soderstrom-2015-learning-performance, wrong file stored; papers/bjork-2011-desirable-difficulties); testing effects appear at a day or more (papers/rowland-2014-testing-effect).",learning-evaluation.md
r14,"Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development, and Well-Being: The standard short statement of self-determination theory: three innate psychological needs, competence, autonomy and relatedness, support intrinsic motivation and the internalisation of extrinsic goals; contexts that feel controlling (expected tangible ...",papers/ryan-2000-sdt/
r15,"[The progression in early number, to the end of KS1 (C4) / Evidence: what is convention] Year placement of ranges and tables differs by country (see curriculum-international.md).",curriculum-early-number.md
r16,"Nurturing Early Learners (NEL) Framework 2022, with the Educators' Guides for Numeracy and for Language and Literacy: Singapore's preschool framework for ages four to six sets learning goals for the end of Kindergarten 2 that ""the majority of children are able to attain""; for numeracy that is rote counting to at least 20, counting reliably to at least 10, conservation, ...",curricula/singapore-nel-framework/
r17,"[What England requires from the EYFS to the end of KS1 (C1) / Evidence] KS1 English (curricula/england-nc-english, curricula/england-reading-framework, curricula/england-writing-framework): Year 2 word reading starts once Year 1 GPCs are read ""accurately and speedily"" (p.",curriculum-england-eyfs-ks1.md
r18,"Te Mātaiaho: Mathematics and statistics, years 0-8 (draft, August 2024): New Zealand's 2024 draft maths curriculum is year by year from the first six months of school, framed as mastery (""each step is mastered and automaticity is achieved before progressing""): subitise to 5 then 10, recall addition facts to 10 in Year 1 and to 20 ...",curricula/nz-maths-statistics/
r19,"[Mastery learning and teaching at the right level (L4) / Evidence] EEF mastery learning: +5 months, +8 in primary, bar 80-90%, ""much less effective"" when self-paced (reviews/eef-toolkit-mastery-learning); individualised instruction +4, +3 in primary, technology ""as effective"" (reviews/eef-toolkit-individualised-instruction).",learning-mastery.md
r20,"Key stage 2 mathematics test framework: The specification for the KS2 maths tests: three papers (arithmetic 40 marks in 30 minutes, two reasoning papers of 35 marks in 40 minutes each), a content domain coded by year, strand and substrand (for example 3N1), four cognitive-demand strands each rated ...",curricula/england-ks2-maths-test-framework/
r21,"[Pedagogies from elsewhere (L12) / Evidence] Singapore NEL: numeracy and literacy outcomes for the end of K2, CPA in the numeracy guide (curricula/singapore-nel-framework).",learning-pedagogies.md
r22,"Improving Mathematics in Key Stages 2 and 3 (EEF guidance report): Eight recommendations for maths at ages 7 to 14, each with a short ""Evidence summary"" box naming the meta-analyses behind it; for Flashtap the key lines are that ""Quick retrieval of number facts is important for success"", that fluent recall, deliberate choice ...",reviews/eef-maths-ks2-ks3/
r23,"[How other curricula order early maths and literacy (C3) / Evidence] Mastery wording: Scotland: a level is achieved when applied ""in new and unfamiliar situations"" (benchmarks p. 3); NZ draft: mastered and automatic before moving on (p. 9); Wales: speed ""should not become proxies for mathematical capability"" (draft p. 10).",curriculum-international.md
r24,"Education technology: an evidence-based review: Across experimental studies, giving children devices does little for learning on its own, while computer-assisted learning (CAL), mostly maths tutoring software, shows ""enormous promise"": of 29 RCTs in developed countries, 20 found positive effects (15 in maths), eight none and one a negative effect.",reviews/escueta-2017-edtech/
r25,"[Pedagogies from elsewhere (L12) / Evidence] Montessori: 32 studies, g = 0.24 academic (language 0.17, maths 0.22), 0.33 nonacademic; moderators imprecise; tables disagree on random-assignment counts; an author declared a conflict (reviews/randolph-2023-montessori).",learning-pedagogies.md
r26,"Assisting students struggling with mathematics: intervention in the elementary grades (WWC practice guide, 2021): For K-6 pupils with or at risk of maths difficulties, all six recommendations have strong evidence: systematic instruction (review, accessible numbers, incremental sequence, visual and verbal supports, immediate feedback), precise mathematical language, ...",reviews/wwc-struggling-maths/
r27,"[The progression in early number, to the end of KS1 (C4) / For Flashtap] Add a Give-N style round (""give me 3"") and a ""how many?"" round after counting, and treat cardinality as its own skill, not implied by counting (Sarnecka).",curriculum-early-number.md
r28,"Government response to the Curriculum and Assessment Review: The government accepts the review's direction: a revised national curriculum published by spring 2027 for first teaching in all subjects from September 2028, KS1-3 maths re-sequenced ""particularly in the 'number' domain"", primary grammar content and the GPS ...",curricula/england-car-government-response/
r29,"[The progression in early reading (C6) / Evidence] Rules: decodable texts ""almost entirely"" taught GPCs, no picture guessing, no sight-word lists, extra daily practice for the lowest 20% on the same programme (SSP validation notes 1, 4, 6); decodable ""alongside or a little behind"" teaching; at-risk children found in the first 3 weeks; do not drill pseudo-words (curricula/england-reading-framework pp.",curriculum-early-reading.md
r30,"[How other curricula order early maths and literacy (C3) / Evidence] Literacy: Wales moved from ""use context and pictures"" (2020) to systematic synthetic phonics with no guessing (2026 draft, pp. 60-62, 83); Scotland and Ireland still list context cues and fix no GPC order (curricula/scotland-benchmarks-literacy, curricula/ireland-primary-language).",curriculum-international.md
r31,"Longitudinal evaluation of the Mathematics Teacher Exchange: China-England (final report, technical report and three interim reports): This is the evaluation of sending English primary teachers to Shanghai and hosting Shanghai teachers in England (48 schools in 2014/15, 70 in 2016/17). Taking part had no measurable effect on KS1 or KS2 maths attainment.",reviews/dfe-maths-teacher-exchange/
r32,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] Screen time: WHO: no screen time under 2, at most 1 hour a day at 2-4, ""less is better""; strong recommendations on very low-quality evidence; ""playing computer games"" is listed although the glossary says ""passively watching"" (specs/who-2019-under-5-screen); Singapore's KKH 1 hour a day at 3-6 (curricula/singapore-nel-framework p.",learning-safety-privacy.md
r33,"Foundations for success: the final report of the National Mathematics Advisory Panel: Children arrive at school with number knowledge that predicts their maths for years, and that knowledge can be raised in preschool and kindergarten; conceptual understanding, procedural fluency and automatic recall of facts support each other, so the ...",reviews/nmap-2008/
r34,"[Assessment design for item templates and transfer (L7) / For Flashtap] A misconception is reported only after it recurs on two or more templates or sessions, as learners/misconceptions.py names patterns as hypotheses; keep it out of mastery.",learning-assessment-design.md
r35,"Enhancing Human Learning via Spaced Repetition Optimization: If recall decays as m(t) = exp(−n(t)·(t − t_r)) and each review multiplies the forgetting rate n by (1 − α) on success or (1 + β) on failure, then the schedule that best trades recall against the number of reviews (quadratic loss) reviews each item at a rate ...",papers/tabibian-2019-memorize/
r36,[Oral language and vocabulary (C8) / For Flashtap] A grown-up's screen can suggest shared reading off screen; Flashtap does not replace it.,curriculum-oral-language.md
r37,"Intelligent tutoring systems and learning outcomes: a meta-analysis: Across 107 effect sizes (14,321 learners, elementary school to university), intelligent tutoring systems beat other teaching by g = 0.41 (random effects): 0.44 against whole-class teaching, 0.57 against non-adaptive computer teaching, 0.36 against textbooks, ...",papers/ma-2014-its-meta/
r38,"[How other curricula order early maths and literacy (C3) / Evidence] number range: Australia 120 in Y1 and 1000 in Y2; subitising to 5 in Australia F and NZ, to 6 perceptual and 10 conceptual in NI P1.",curriculum-international.md
r39,"A Brief Introduction to Evidence-Centered Design: An assessment is an argument from what a learner does to what they know, and evidence-centered design (ECD) splits it into a student model (what we believe about the learner), evidence models (how a response becomes observables and how observables update the ...",papers/mislevy-2003-ecd/
r40,"[Learner models with little data per child (L5) / Evidence] Choosing a model: none is best in general; choose by kind of knowledge (KLI: logistic for facts and fluency, BKT for fine-grained skills) and purpose; inputs such as response times matter more than the model (H3); evaluate online on new learners, not random splits; AUC is wrong for a policy using ...",learning-learner-models.md
r41,"Telling the story: the English education subject report: What inspectors found in English across 50 schools plus 25 early reading visits, against the 2022 research review: phonics teaching has improved ""markedly"" (every primary school visited uses a systematic synthetic programme, most daily from Reception to the ...",reviews/ofsted-subject-report-english/
r42,"[Learner models with little data per child (L5) / Evidence] Elo: uncertainty U(n) = 1/(1 + 0.05n); about 10 answers for a fair skill estimate, about 100 learners for item difficulty (papers/pelanek-2016-elo).",learning-learner-models.md
r43,"Singapore English Language Syllabus 2020, Primary: Singapore's primary English syllabus in its public form: six areas of language learning with learning outcomes and band-level progression charts (lower primary P1-P2 upward), and one sentence on early reading, ""attention to phonemic awareness, phonics and early literacy skills at the start of Primary 1"" (p.",curricula/singapore-english-2020/
r44,"[Oral language and vocabulary (C8) / For Flashtap] Each word in a pack is said in a short sentence as well as alone (the voice build makes both), and the same words recur across kinds of round.",curriculum-oral-language.md
r45,"Unbounded Human Learning: Optimal Scheduling for Spaced Repetition: Modelling a Leitner flashcard system as a network of queues with an exponential forgetting curve P[recall] = exp(−θ·d/q) gives a small optimisation for how often to review each deck, and predicts, as a Mechanical Turk vocabulary experiment confirmed, a sharp ...",papers/reddy-2016-unbounded-learning/
```
