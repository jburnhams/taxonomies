# Rater prompt: learning taxonomy, stage 1, round 4 (written probe)

You are classifying 32 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo behind Flashtap, an app of tap-the-right-picture rounds for young learners that chooses what comes next from evidence of ability. The repo covers the curriculum (the early years to Key Stage 1 in England, and other English-speaking and international curricula) and learning science and adaptive learning. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc).

For every item, answer all four questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/` and `repos/` are sources; `curriculum-*.md` and `learning-*.md` are topic docs; `design/` is the design. The text in [brackets] at the start of a finding names its doc and heading: a heading of "For Flashtap" means the item is the repo's own conclusion.
- area: the part of teaching a child through Flashtap that would change if the item were acted on. A curriculum's list of objectives or their order is `content`; a test or test framework, even one that lists content, is `assessment`. A tool or model takes the area of what it is used for: software that chooses the next activity, its difficulty or when to review (a scheduler, a policy, a bandit) is `sequencing`; a model that estimates what a learner knows or has forgotten is `learner-model`; the learning effect a scheduler rests on (spacing, retrieval) is `practice`. Whether a programme or product improves learning (a trial, an effect on attainment) is `evaluation`, unless the item says which teaching method made the difference, then it takes that method's area.
- subject: the subject the item names. Reading, phonics, spelling and writing are `literacy`; talk and vocabulary are `oral-language`. Use `cross-subject` when the item names no subject, or names two or more subjects (numeracy and literacy, say), whichever comes first; the first-named rule below does not apply to `subject`. The doc and heading in [brackets] set the doc's scope and do not name the item's subject; a subject's own vocabulary (science words) is that subject.
- authority: who stands behind the item. A source's item takes the source's kind (law or a statutory framework: `statute`; non-binding official or professional advice: `guidance`; a synthesis of many studies: `review`; one study, model or tool: `research`). A topic-doc finding under "Evidence" takes the authority of the source it reports; one under "For Flashtap", and anything from `design/`, is `proposal`.
- population: the learners the evidence comes from or the curriculum is written for, by its own labels. Up to the end of KS1, Year 2, Grade 2 or age 7: `early-years`; older pupils only: `school-age`; both: `mixed-age`; adults or university students: `adult`; no learners named (a model, a rule, a proposal that names none): `unstated`. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,area,subject,authority,population,note
```

## The questions and their values

- **area**: Which part of the work is it about? Values: `governance`, `instruction`, `practice`, `engagement`, `learner-model`, `content`, `assessment`, `sequencing`, `evaluation`
- **subject**: Which subject is it about? Values: `literacy`, `maths`, `cross-subject`, `oral-language`, `science`
- **authority**: How far does it bind Flashtap? Values: `guidance`, `review`, `proposal`, `statute`, `research`
- **population**: Which learners does the evidence come from? Values: `school-age`, `adult`, `mixed-age`, `early-years`, `unstated`

## Definitions of the values

### compliance (`governance`)

- **Definition**: Compliance is an area of the work that covers the rules a learning app for children must keep.
- **Scope**: Includes data protection, profiling, child safety, screen time, accessibility and AI guidance. Excludes design choices made for learning reasons (`engagement`, `instruction`).
- **Aliases**: governance, safety, privacy
- **Near miss**: WHO's screen-time advice is `governance`, though it is guidance, not law: `authority` sorts that.
- **Kind**: thing
- **Facet**: `area`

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

### evidence review (`review`)

- **Definition**: Evidence review is a level of authority that rests on a synthesis of many studies.
- **Scope**: Includes meta-analyses, practice guides, evidence panels and inspectorate research reviews. Excludes one study (`research`) and reviewing a skill again (`practice`).
- **Aliases**: review, meta-analysis
- **Near miss**: Ofsted's subject report: inspection findings from visits, sorted `review` because it synthesises many schools.
- **Kind**: thing
- **Facet**: `authority`

### assessment (`assessment`)

- **Definition**: Assessment is an area of the work that covers how knowing is observed and judged.
- **Scope**: Includes national tests and checks, teacher assessment, item and distractor design, transfer forms and misconception probes. Excludes judging whether a whole programme teaches (`evaluation`).
- **Aliases**: testing
- **Near miss**: A trial's outcome measure such as PTM5: it judges the programme, so `evaluation`.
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

### statute (`statute`)

- **Definition**: Statute is a level of authority that binds Flashtap: law, statutory frameworks and regulators' codes.
- **Scope**: Includes the EYFS framework, the national curriculum, statutory assessment frameworks and the ICO Children's code. Excludes official advice that does not bind (`guidance`).
- **Aliases**: statutory, law
- **Near miss**: Development Matters: published by the DfE but non-statutory, so `guidance`. The US Common Core: statutory where a state adopts it, so `statute`, though it does not bind Flashtap in England.
- **Kind**: thing
- **Facet**: `authority`

### instruction (`instruction`)

- **Definition**: Instruction is an area of the work that covers how something new is taught.
- **Scope**: Includes explicit teaching, demonstrations, worked examples, scaffolds, feedback after an answer, representations and named teaching approaches (mastery teaching, Montessori, play). Excludes practising what is already taught (`practice`).
- **Aliases**: teaching
- **Near miss**: Retrieval practice with feedback: the feedback is instruction only when the item is about the feedback; about recalling, it is `practice`.
- **Kind**: thing
- **Facet**: `area`

### guidance (`guidance`)

- **Definition**: Guidance is a level of authority that advises without binding.
- **Scope**: Includes non-statutory guidance, NCETM materials, WHO and UNICEF guidance and professional frameworks. Excludes syntheses of studies (`review`).
- **Aliases**: non-statutory guidance
- **Near miss**: The EEF Toolkit: it synthesises studies, so `review`.
- **Kind**: thing
- **Facet**: `authority`

### cross-subject (`cross-subject`)

- **Definition**: Cross-subject is a subject value used when an item names no subject or holds for several.
- **Scope**: Includes learning-science results, learner models, privacy rules and engagement findings not tied to a subject. Not a catch-all: an item that names one subject takes that value.
- **Aliases**: general learning
- **Near miss**: A spacing study on maths facts: it names maths, so `maths`. A framework with a numeracy guide and a literacy guide names two subjects, so `cross-subject`, even when one is named first.
- **Kind**: thing
- **Facet**: `subject`

### research (`research`)

- **Definition**: Research is a level of authority that rests on one study, model or tool.
- **Scope**: Includes single trials, observational studies, simulations, model papers and code repositories. Excludes syntheses (`review`).
- **Aliases**: primary research, primary study
- **Near miss**: A theory review such as Ryan and Deci 2000 with no pooled effects: `research`, one argument, not a synthesis.
- **Kind**: thing
- **Facet**: `authority`

### maths (`maths`)

- **Definition**: Maths is a subject that covers number, measures, shape and data.
- **Scope**: Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`.
- **Aliases**: mathematics, numeracy
- **Near miss**: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **Kind**: thing
- **Facet**: `subject`

### oral language (`oral-language`)

- **Definition**: Oral language is a subject that covers speaking, listening and vocabulary.
- **Scope**: Includes talk, listening comprehension, vocabulary and communication and language in the EYFS. Excludes reading words (`literacy`).
- **Aliases**: communication and language, vocabulary
- **Near miss**: Listening to a word and tapping its picture: vocabulary, so `oral-language`, though Flashtap files it under words. Teaching science's own words (force, attract): `science`, because a subject's own vocabulary is that subject, not a second one.
- **Kind**: thing
- **Facet**: `subject`

### unstated (`unstated`)

- **Definition**: Unstated is a population of learners value used when the item names no learners.
- **Scope**: Includes our own proposals, models described in maths, laws and datasets with no ages. Not a catch-all: an item that names learners takes their value. A topic doc's heading ("to the end of KS1") sets the doc's scope and does not name the item's learners.
- **Aliases**: no population
- **Near miss**: A law written for children: `early-years` when it names the age range, else `unstated`.
- **Kind**: thing
- **Facet**: `population`

### adult (`adult`)

- **Definition**: Adult is a population of learners studied after school.
- **Scope**: Includes undergraduates and online adult learners.
- **Aliases**: college students
- **Near miss**: A Duolingo dataset with unknown ages: `unstated`.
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

### literacy (`literacy`)

- **Definition**: Literacy is a subject that covers reading and writing.
- **Scope**: Includes phonological awareness, phonics, word reading, fluency, comprehension, spelling, handwriting and composition. Excludes talk and vocabulary before reading (`oral-language`).
- **Aliases**: reading, English
- **Near miss**: Vocabulary taught through shared reading: about words heard, so `oral-language`.
- **Kind**: thing
- **Facet**: `subject`

### proposal (`proposal`)

- **Definition**: Proposal is a level of authority that rests on our own reasoning, not yet adopted.
- **Scope**: Includes "For Flashtap" conclusions in topic docs and the designs in `design/`. Excludes the evidence a proposal cites.
- **Aliases**: design proposal
- **Near miss**: A finding bullet that reports a source's number: `review` or `research`, by its source.
- **Kind**: thing
- **Facet**: `authority`

### older pupil (`school-age`)

- **Definition**: Older pupil is a population of learners older than KS1 and still at school.
- **Scope**: Includes KS2 onwards and Grade 3 onwards.
- **Aliases**: school age, older pupils
- **Near miss**: A KS2 test framework: `school-age`, though Flashtap reads it for KS1 content it assumes.
- **Kind**: thing
- **Facet**: `population`

### learner model (`learner-model`)

- **Definition**: Learner model is an area of the work that covers how what a learner knows is estimated from their answers.
- **Scope**: Includes BKT, logistic models, Elo, IRT, deep knowledge tracing, cognitive diagnosis, knowledge spaces and forgetting models. Excludes what the estimate is used to choose (`sequencing`).
- **Aliases**: student model
- **Near miss**: IRT used to calibrate a national test's items: about building the test, so `assessment`.
- **Kind**: thing
- **Facet**: `area`

### early childhood (`early-years`)

- **Definition**: Early childhood is a population of learners from birth to the end of KS1, or the same stage elsewhere.
- **Scope**: Includes preschool, Reception, Year 1 and 2, kindergarten to Grade 2, P1-P2. Ages appear only as the curricula's labels.
- **Aliases**: early years, young children
- **Near miss**: A meta-analysis of ages 6-25: `mixed-age`.
- **Kind**: thing
- **Facet**: `population`

### engagement (`engagement`)

- **Definition**: Engagement is an area of the work that covers why a learner keeps playing and how play feels.
- **Scope**: Includes motivation, rewards, cheers and scores, games, affect, choice and the adult's part in play. Excludes rules on stopping and screen time (`governance`).
- **Aliases**: motivation
- **Near miss**: ICO standard 5 on sticky features: a rule that binds, so `governance`.
- **Kind**: thing
- **Facet**: `area`

## Items

```csv
id,item,from
w10,"[Motivation and engagement for young children (L8) / Evidence] Playing a learning game alone with no competition had an effect of 0.45, against -0.06 for competitive solo play.",learning-motivation.md
w30,"[Sequencing and review scheduling (L6) / Evidence] FSRS-6 uses 21 parameters, and its default starting estimates of memory stability run from 0.21 to 8.30 days.",learning-sequencing-scheduling.md
w12,"[Motivation and engagement for young children (L8) / For Flashtap] The all-time score is a tally-style reward: before adding streaks, test whether it changes how much children play when they can choose, and have no leaderboard or comparison with other learners.",learning-motivation.md
w32,"[Motivation and engagement for young children (L8) / Evidence] Feeling capable, having a say and feeling connected to others help learners want to do an activity for its own sake, and controlling conditions weaken that.",learning-motivation.md
w27,[Motivation and engagement for young children (L8) / Evidence] Verbal rewards had an effect of +0.43 for college students and +0.11 (not significant) for children.,learning-motivation.md
w16,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] Profiling is to be off by default unless it is ""completely intrinsic"" to the service, a phrase the ICO reads narrowly, or there is a compelling reason.",learning-safety-privacy.md
w09,"[Motivation and engagement for young children (L8) / Evidence] In a review of 128 experiments, tangible rewards for taking part lowered interest more in children (-0.43 and -0.46) than in college students (-0.21).",learning-motivation.md
w18,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] WHO advises no screen time under 2 and at most an hour a day at 2-4, as strong recommendations resting on very low-quality evidence.",learning-safety-privacy.md
w17,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] WCAG 2.2 requires a way to do every drag with a single pointer without dragging, and targets of at least 24 by 24 px (44 at AAA).",learning-safety-privacy.md
w21,"[Motivation and engagement for young children (L8) / For Flashtap] Cheers say what the child got right, and only a tap that answers the question can earn a reward.",learning-motivation.md
w15,"[Instruction, scaffolding and feedback (L3) / Evidence] For pre-readers, words should be spoken with the pictures rather than shown as on-screen text, resting on the multimedia findings for modality (1.00), coherence (0.86) and redundancy (0.10).",learning-instruction-feedback.md
w14,[Motivation and engagement for young children (L8) / Evidence] The ICO's standard 5 forbids data-driven features that make it hard for a child to stop.,learning-motivation.md
w20,"[Motivation and engagement for young children (L8) / Evidence] Free apps were more distracting, through adverts and rewards for every tap.",learning-motivation.md
w26,"[Sequencing and review scheduling (L6) / Evidence] A model of a Leitner box predicted that adding new items too fast piles them up in the first deck and drives mastery towards zero, and a test with Mechanical Turk workers confirmed it.",learning-sequencing-scheduling.md
w31,"[Instruction, scaffolding and feedback (L3) / Evidence] Tapping one answer counts only as active in ICAP, above passive but below constructive and interactive.",learning-instruction-feedback.md
w03,[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Gaps that grow from one review to the next did no better than gaps that stay fixed.,learning-memory-practice.md
w19,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] Only 16% of countries guarantee data privacy in education by law, and 89% of 163 pandemic-era products could track children.",learning-safety-privacy.md
w22,"[Motivation and engagement for young children (L8) / Evidence] GraphoGame worked with an adult, not alone.",learning-motivation.md
w04,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Grade 7 pupils were just as accurate during practice when their maths homework mixed kinds of problem, but did better on tests a day later (d = 0.42) and 30 days later (d = 0.79).",learning-memory-practice.md
w06,"[Sequencing and review scheduling (L6) / Evidence] The best rate of review for an item is proportional to its chance of being forgotten, with observational support from Duolingo.",learning-sequencing-scheduling.md
w29,[Sequencing and review scheduling (L6) / Evidence] Half-life regression without per-word features gave 12.0% more next-day activity across 3.3 million learners.,learning-sequencing-scheduling.md
w05,[Sequencing and review scheduling (L6) / Evidence] Half-life regression cut prediction error by at least 45% against a Leitner box.,learning-sequencing-scheduling.md
w23,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] For 1,354 adults, the best gap before a review was about 20% of the time until the test when it was a few weeks away and 5-7% when it was a year away, and too short a gap cost more than too long.",learning-memory-practice.md
w01,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Recalling an answer beat studying it again (g = 0.50 over 159 effects); when first recall was 50% or below, the effect was 0.73 with feedback and 0.03 without.",learning-memory-practice.md
w11,"[Motivation and engagement for young children (L8) / Evidence] Young children cannot judge what they know (in Grade 1 they skip items they do not know), so a child's choice should be between two good options, not a choice of how hard.",learning-motivation.md
w13,"[Instruction, scaffolding and feedback (L3) / Evidence] The average effect of feedback was 0.79, but 32% of effects were negative; feedback on the task, process and self-regulation worked, and praise gave only 0.12-0.14.",learning-instruction-feedback.md
w08,[Sequencing and review scheduling (L6) / Evidence] Reinforcement-learning sequencing won on flashcard-style tasks with a memory model (11 of 14 studies) and lost on interdependent content (0 of 8).,learning-sequencing-scheduling.md
w25,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Undergraduates learning painters' styles classified new paintings better when each painter's paintings were mixed with other painters' than when they came in a block (61% vs 35% in the first test block), yet most believed the block had worked better.",learning-memory-practice.md
w24,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] College students who kept retrieving items after first recalling them correctly remembered about 80% a week later, against 33-36% when the items were dropped.",learning-memory-practice.md
w07,"[Instruction, scaffolding and feedback (L3) / Evidence] Without prompt feedback on a multiple-choice question, learners learn its wrong options.",learning-instruction-feedback.md
w28,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Of the 317 spacing experiments, 85% were with young adults, only 29 comparisons involved preschool children, and none tested children over long intervals.",learning-memory-practice.md
w02,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Across 317 experiments, spreading practice out beat doing it all at once however long the learning had to last, and the longer the wait before the test, the longer the best gap between practice sessions.",learning-memory-practice.md
```
