# Rater prompt: learning taxonomy, stage 1, round 3 (probe)

You are classifying 37 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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

- **area**: Which part of the work is it about? Values: `assessment`, `practice`, `learner-model`, `engagement`, `sequencing`, `instruction`, `content`, `governance`, `evaluation`
- **subject**: Which subject is it about? Values: `oral-language`, `maths`, `science`, `cross-subject`, `literacy`
- **authority**: How far does it bind Flashtap? Values: `review`, `guidance`, `proposal`, `research`, `statute`
- **population**: Which learners does the evidence come from? Values: `unstated`, `early-years`, `mixed-age`, `school-age`, `adult`

## Definitions of the values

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

### learner model (`learner-model`)

- **Definition**: Learner model is an area of the work that covers how what a learner knows is estimated from their answers.
- **Scope**: Includes BKT, logistic models, Elo, IRT, deep knowledge tracing, cognitive diagnosis, knowledge spaces and forgetting models. Excludes what the estimate is used to choose (`sequencing`).
- **Aliases**: student model
- **Near miss**: IRT used to calibrate a national test's items: about building the test, so `assessment`.
- **Kind**: thing
- **Facet**: `area`

### statute (`statute`)

- **Definition**: Statute is a level of authority that binds Flashtap: law, statutory frameworks and regulators' codes.
- **Scope**: Includes the EYFS framework, the national curriculum, statutory assessment frameworks and the ICO Children's code. Excludes official advice that does not bind (`guidance`).
- **Aliases**: statutory, law
- **Near miss**: Development Matters: published by the DfE but non-statutory, so `guidance`. The US Common Core: statutory where a state adopts it, so `statute`, though it does not bind Flashtap in England.
- **Kind**: thing
- **Facet**: `authority`

### engagement (`engagement`)

- **Definition**: Engagement is an area of the work that covers why a learner keeps playing and how play feels.
- **Scope**: Includes motivation, rewards, cheers and scores, games, affect, choice and the adult's part in play. Excludes rules on stopping and screen time (`governance`).
- **Aliases**: motivation
- **Near miss**: ICO standard 5 on sticky features: a rule that binds, so `governance`.
- **Kind**: thing
- **Facet**: `area`

### content (`content`)

- **Definition**: Content is an area of the work that covers what is learned and in what order.
- **Scope**: Includes curricula, objectives, progressions, skill graphs, word lists and Flashtap's packs. Excludes how the content is taught (`instruction`) or chosen for a learner (`sequencing`).
- **Aliases**: curriculum content
- **Near miss**: A curriculum's assessment framework: it describes a test, so it is `assessment`, even though it lists content.
- **Kind**: thing
- **Facet**: `area`

### mixed age (`mixed-age`)

- **Definition**: Mixed age is a population of learners that spans two or more of the other values.
- **Scope**: Includes meta-analyses across ages and toolkits averaged across ages.
- **Aliases**: all ages
- **Near miss**: A review that reports early years separately: sort by the part the item quotes.
- **Kind**: thing
- **Facet**: `population`

### maths (`maths`)

- **Definition**: Maths is a subject that covers number, measures, shape and data.
- **Scope**: Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`.
- **Aliases**: mathematics, numeracy
- **Near miss**: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **Kind**: thing
- **Facet**: `subject`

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

### research (`research`)

- **Definition**: Research is a level of authority that rests on one study, model or tool.
- **Scope**: Includes single trials, observational studies, simulations, model papers and code repositories. Excludes syntheses (`review`).
- **Aliases**: primary research, primary study
- **Near miss**: A theory review such as Ryan and Deci 2000 with no pooled effects: `research`, one argument, not a synthesis.
- **Kind**: thing
- **Facet**: `authority`

### compliance (`governance`)

- **Definition**: Compliance is an area of the work that covers the rules a learning app for children must keep.
- **Scope**: Includes data protection, profiling, child safety, screen time, accessibility and AI guidance. Excludes design choices made for learning reasons (`engagement`, `instruction`).
- **Aliases**: governance, safety, privacy
- **Near miss**: WHO's screen-time advice is `governance`, though it is guidance, not law: `authority` sorts that.
- **Kind**: thing
- **Facet**: `area`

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

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers how to tell whether a programme or app teaches.
- **Scope**: Includes trials, effect sizes of whole programmes, outcome measures, metrics and learning curves. Excludes judging one learner's knowing (`assessment`).
- **Aliases**: impact evaluation
- **Near miss**: A spacing experiment's delayed test: it measures one practice effect, so the item is `practice`; `evaluation` is for whether a whole programme or app teaches.
- **Kind**: thing
- **Facet**: `area`

### older pupil (`school-age`)

- **Definition**: Older pupil is a population of learners older than KS1 and still at school.
- **Scope**: Includes KS2 onwards and Grade 3 onwards.
- **Aliases**: school age, older pupils
- **Near miss**: A KS2 test framework: `school-age`, though Flashtap reads it for KS1 content it assumes.
- **Kind**: thing
- **Facet**: `population`

### cross-subject (`cross-subject`)

- **Definition**: Cross-subject is a subject value used when an item names no subject or holds for several.
- **Scope**: Includes learning-science results, learner models, privacy rules and engagement findings not tied to a subject. Not a catch-all: an item that names one subject takes that value.
- **Aliases**: general learning
- **Near miss**: A spacing study on maths facts: it names maths, so `maths`. A framework with a numeracy guide and a literacy guide names two subjects, so `cross-subject`, even when one is named first.
- **Kind**: thing
- **Facet**: `subject`

### science (`science`)

- **Definition**: Science is a subject that covers the natural world and how it is studied.
- **Scope**: Includes KS1 science, understanding the world in the EYFS and later subjects not yet named. Excludes maths and literacy.
- **Aliases**: understanding the world
- **Near miss**: Sorting animals by kind in a game: `science` content practised through a sort mechanic.
- **Kind**: thing
- **Facet**: `subject`

### adult (`adult`)

- **Definition**: Adult is a population of learners studied after school.
- **Scope**: Includes undergraduates and online adult learners.
- **Aliases**: college students
- **Near miss**: A Duolingo dataset with unknown ages: `unstated`.
- **Kind**: thing
- **Facet**: `population`

### early childhood (`early-years`)

- **Definition**: Early childhood is a population of learners from birth to the end of KS1, or the same stage elsewhere.
- **Scope**: Includes preschool, Reception, Year 1 and 2, kindergarten to Grade 2, P1-P2. Ages appear only as the curricula's labels.
- **Aliases**: early years, young children
- **Near miss**: A meta-analysis of ages 6-25: `mixed-age`.
- **Kind**: thing
- **Facet**: `population`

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

### instruction (`instruction`)

- **Definition**: Instruction is an area of the work that covers how something new is taught.
- **Scope**: Includes explicit teaching, demonstrations, worked examples, scaffolds, feedback after an answer, representations and named teaching approaches (mastery teaching, Montessori, play). Excludes practising what is already taught (`practice`).
- **Aliases**: teaching
- **Near miss**: Retrieval practice with feedback: the feedback is instruction only when the item is about the feedback; about recalling, it is `practice`.
- **Kind**: thing
- **Facet**: `area`

### evidence review (`review`)

- **Definition**: Evidence review is a level of authority that rests on a synthesis of many studies.
- **Scope**: Includes meta-analyses, practice guides, evidence panels and inspectorate research reviews. Excludes one study (`research`) and reviewing a skill again (`practice`).
- **Aliases**: review, meta-analysis
- **Near miss**: Ofsted's subject report: inspection findings from visits, sorted `review` because it synthesises many schools.
- **Kind**: thing
- **Facet**: `authority`

## Items

```csv
id,item,from
q01,"Australian Curriculum v9.0: Science (Foundation to Year 6, with the F-10 scope and sequence): Australia's science starts in Foundation (the first school year) with grouping plants and animals ""based on external features"", how objects move, and the materials objects are made of; Year 1 adds living things' needs, daily and seasonal change and pushes and ...",curricula/australia-v9-science/
q02,"GCSE subject content: combined science: GCSE combined science is the far end of the KS1 topics: the particle model explains states and changes of state, ecosystems and material cycles extend food chains, classification and evolution extend animal groups, and the document asks students to ...",curricula/england-gcse-combined-science/
q03,"Key stage 2 science sampling test framework (2016): The 2016 KS2 science sampling test turned the KS2 science programme into coded, paper-testable strands (B3a to P6g), said which practical strands a paper can only half reach and how (""classification ...",curricula/england-ks2-science-sampling/
q04,"National curriculum in England: secondary curriculum (key stages 3 and 4 framework document): KS3 science turns the primary topics into the ""big ideas"" of structure and function, the particle model and energy transfer (cells, the particle model of solids, liquids and gases, food webs, forces as pushes or pulls, sound as vibration, light and the eye), ...",curricula/england-nc-secondary/
q05,"Curriculum for Excellence: sciences experiences and outcomes, and the sciences benchmarks: Scotland's sciences begin at Early level (from age three to the end of Primary 1) with sorting objects ""as living, non-living or once living"", naming the basic parts of plants, sorting toys by push or pull, naming the three states of water, matching body ...",curricula/scotland-eo-sciences/
q06,"Singapore MOE: Science teaching and learning syllabus, Primary Three to Six (Standard / Foundation): Singapore starts science in Primary 3, with classifying living and non-living things into broad groups (flowering and non-flowering plants; amphibians, birds, fish, insects, mammals, reptiles; fungi; bacteria), relating materials to their properties, the life ...",curricula/singapore-primary-science-2023/
q07,"Next Generation Science Standards: DCI arrangements, K-2 and 3-5 (and the whole K-12 set): The US standards begin in kindergarten with what plants and animals ""need to survive"", pushes and pulls, sunlight's warming and local weather; first grade adds animals' and plants' external parts, parents and offspring, light and sound, and sky patterns; ...",curricula/us-ngss/
q08,"Curriculum for Wales: Science and Technology Area (statements of what matters, principles of progression, descriptions of learning): Wales gives science and technology no topic list: six mandatory ""statements of what matters"" (inquiry, design and engineering, living things, matter, forces and energy, computation) and ""I can ..."" descriptions of learning at five progression steps, where ...",curricula/wales-science-technology/
q09,"Improving Primary Science: guidance report: Six recommendations for primary science (pupils of five to 11, the report's own range): explicitly teach science vocabulary, especially words with an everyday and a scientific meaning; get pupils to explain their thinking; guide working scientifically step by ...",reviews/eef-primary-science/
q10,"EEF guidance report: Improving secondary science: Seven recommendations for teaching science at Key Stages 3 and 4 (preconceptions, self-regulation, models, memory, practical work, the language of science, feedback), each with a qualitative ""Where's the evidence?"" summary rather than an effect size; the ...",reviews/eef-secondary-science/
q11,"Finding the optimum: the science subject report: In 50 schools visited in 2021-22, science was strongest where pupils learned connected knowledge and remembered it, and weakest where covering content or finishing practical activities became the goal; few schools checked for specific misconceptions or ...",reviews/ofsted-subject-report-science/
q12,"We need to talk: the report of the Commission on the Future of Oracy Education in England: A policy case for making oracy ""the fourth 'R'"" from the early years to post-16, built on a three-part definition (learning to talk, learning through talk, learning about talk) and four modes of talk, with entitlements rather than tests; it adds no new ...",reviews/oracy-commission-2024/
q13,"More accurate student modeling through contextual estimation of slip and guess probabilities in Bayesian Knowledge Tracing: Standard BKT fits often break the model's own meaning (75% of 253 skills had guess or slip over 0.5, and 23% could not reach mastery after 10 right in a row); estimating guess and slip per answer from context (help requests, time taken, recent errors) removes most of that and raises A' from 0.66 to 0.75.",papers/baker-2008-contextual-slip-guess/
q14,"Principles and big ideas of science education: Ten international science educators set out ten principles and fourteen ""big ideas"" (ten of science, four about science) that every student should reach by the end of compulsory schooling, each written as a narrative from small, concrete ideas to abstract ...",papers/harlen-2010-big-ideas/
q15,"The expertise reversal effect: Instructional designs that help novices (integrated diagrams and text, worked examples, extra explanation, audio with pictures) become redundant and then harmful as learners gain expertise, because experts must reconcile the guidance with schemas they already ...",papers/kalyuga-2003-expertise-reversal/
q16,"The Knowledge-Learning-Instruction (KLI) framework: bridging the science-practice chasm to enhance robust student learning: KLI links three things: the kind of knowledge component being learned (by whether its conditions and responses are constant or variable, from facts to principles), the learning process it needs (memory and fluency, induction and refinement, understanding and ...",papers/koedinger-2012-kli/
q17,"[Oral language and vocabulary (C8) / Later key stages (added 2026-11-29)] Secondary spoken English (KS3-4): speeches, debate, discussion and performance in Standard English, judged by teachers; nothing a tap can reach (curricula/england-nc-secondary).",curriculum-oral-language.md
q18,"[Oral language and vocabulary (C8) / Later key stages (added 2026-11-29)] Oracy Commission 2024: oracy as ""the fourth 'R'"" from the early years to post-16, defined as learning to talk, through talk and about talk, with entitlements and no tests.",curriculum-oral-language.md
q19,"[Oral language and vocabulary (C8) / Later key stages (added 2026-11-29)] Disciplinary vocabulary: science's hardest words are everyday words with a science meaning (force, attract, surface; ""pure""). EEF asks for few words, taught explicitly and used in talk (reviews/eef-primary-science p. 6, reviews/eef-secondary-science, curricula/england-gcse-combined-science).",curriculum-oral-language.md
q20,"[Oral language and vocabulary (C8) / For Flashtap] Past KS1, the spoken-language curriculum is talk between people, so Flashtap's part stays receptive vocabulary and listening.",curriculum-oral-language.md
q21,"[Science from KS1 onwards (C11) / Evidence: what England requires, and where it leads] KS1 (statutory, in force): animal classes and diets, body parts and senses, everyday materials and their properties, the seasons, living, dead and never alive, habitats and simple food chains, and life cycles.",curriculum-science.md
q22,"[Science from KS1 onwards (C11) / Evidence: what England requires, and where it leads] KS2: the 2016 sampling test coded each KS2 strand, rated items on recall, application and evaluation, and said which practical strands a paper reaches only ""using secondary data"". It was withdrawn in 2024 (curricula/england-ks2-science-sampling).",curriculum-science.md
q23,"[Science from KS1 onwards (C11) / Evidence: what England requires, and where it leads] KS3-4: the primary topics become the ""big ideas"": cells, the particle model, energy transfer, forces as pushes or pulls, and food webs (curricula/england-nc-secondary).",curriculum-science.md
q24,"[Science from KS1 onwards (C11) / Evidence: what England requires, and where it leads] Under review: the Curriculum and Assessment Review asks for a clearer foundation in primary science, and the government accepts. The revised curriculum is due by spring 2027 (curriculum-review-2025.md).",curriculum-science.md
q25,[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] Ofsted's 2023 subject report found few schools checking for specific misconceptions. It warns that quizzes on content not yet learned may consolidate them (reviews/ofsted-subject-report-science).,curriculum-science.md
q26,[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] The 2021 research review says to claim a misconception only from several probes over time (reviews/ofsted-research-review-science).,curriculum-science.md
q27,"[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] EEF recommends multiple-choice questions built on common misconceptions, before and during a topic, for primary and secondary alike. Its first trap is floating and sinking (""light floats, heavy sinks""; reviews/eef-primary-science pp. 25-26, reviews/eef-secondary-science).",curriculum-science.md
q28,"[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] Harlen: children's ideas ""make sense to them"" and resist change (pp. 24-25).",curriculum-science.md
q29,"[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] Vocabulary: teach a few words explicitly, above all words with an everyday and a science meaning: force, attract, surface, pole (EEF primary p. 6).",curriculum-science.md
q30,"[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] Classification is content-bound: sorting animals tests animal knowledge, not a general sorting skill (Ofsted research review).",curriculum-science.md
q31,"[Science from KS1 onwards (C11) / Evidence: teaching and assessing it] What a picture game cannot do: first-hand enquiry, practical work, prediction tested against data, and argument with others. These are the core of every source above, and Harlen's Principle 7 does not count activities without science content.",curriculum-science.md
q32,"[Science from KS1 onwards (C11) / For Flashtap] A science pack, when it comes, starts with Scotland's and Australia's common core, which is also England's Y1: group by observable features, living or not, push or pull, and materials and their properties. Animal classes and life cycles follow as England places them.",curriculum-science.md
q33,"[Science from KS1 onwards (C11) / For Flashtap] Each distractor is a named misconception from the lists above, stored as a trap (mistakes.py). A misconception is reported only after it recurs, and is rechecked with a held-out transfer form in a new context before the skill counts as generalised.",curriculum-science.md
q34,[Science from KS1 onwards (C11) / For Flashtap] Do not schedule retrieval of a skill with a live misconception until a teaching round has been passed (Ofsted 2023).,curriculum-science.md
q35,[Science from KS1 onwards (C11) / For Flashtap] Words whose everyday and science senses differ get their own skill: one round shows the two senses as pictures.,curriculum-science.md
q36,"[Science from KS1 onwards (C11) / For Flashtap] Picture checks: diagrams keep labels on the picture, and a picture that misleads (sizes in the solar system, red and blue blood) is not used (EEF).",curriculum-science.md
q37,"[Science from KS1 onwards (C11) / For Flashtap] The grown-up's screen offers one predict-then-look activity per science skill, with the question to ask. Reports say Flashtap checked ideas, not inquiry.",curriculum-science.md
```
