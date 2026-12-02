# Learning taxonomy: facets

**In one line**: four sorting questions for every source and finding in learning-research (which part
of the work, which subject, how much authority, and which learners), set A, chosen by Jonathan 2026-11-29, with the two alternatives he did not take.

**In plain words**: a facet is a question you can ask of any item, with a short list of answers. With set A you
could find, for example, "every research finding about practice that was tested on children of Flashtap's
ages", which is the question a design doc most often needs. Stage 1 only needs facets that work across the
whole repo; the curriculum and adaptive-learning areas get finer ones in stages 2 and 3 (proposal M1).

**Status**: set A chosen by Jonathan, 2026-11-29 (process step 4). Its 24 values have `candidate` entries in
[`glossary.md`](./glossary.md); they are tested in round 1.

## How these were found

- **Compared unlike items** (constant comparison) in the build sample: a curriculum's times-table placement
  (`b19`), a scheduler's memory model (`b35`), WHO's screen-time limit (`b37`), a rule for report wording
  (`b55`) and a reading meta-analysis (`b02`). Each is about one part of the work (what is learned, how it is
  practised, how software chooses, safety); each is about a subject or about none; each has a different
  standing (law, advice, research, our own proposal); and the research ones differ most in who was studied.
- **Reused the repo's own questions**: the agenda's areas C and L and its questions C1-C10, L1-L12 give the
  area values; the source folders (`curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/`) give the
  authority values; CLAUDE.md's rule that an effect size is "the authors' claim for their population" and
  competency question 3 give the population facet.
- **Checked against general categories** (OBO Foundry Table 1): `area` is a part of the work, `subject` a
  thing (the content), `authority` a quality of the item, `population` a role (who was studied).
- **Tried on the build sample** (60 items, one sorter, not a round): every item took one value of each facet.
  Counts in the tables below.

## Set A (chosen): area, subject, authority, population

### Area (`area`)

- **Question**: Which part of the work is it about?
- **Principle**: the part of teaching a child through Flashtap that would change if the item were acted on.
- **Values**: `content`, `instruction`, `practice`, `sequencing`, `learner-model`, `assessment`, `engagement`, `evaluation`, `governance`
- **Value notes**:
  - `content`: what is learned and in what order: curricula, objectives, progressions, skill graphs, packs.
  - `instruction`: how something new is taught: explicit teaching, worked examples, demonstrations,
    feedback, representations, teaching approaches (mastery, Montessori, play).
  - `practice`: how learning is consolidated: retrieval, spacing, interleaving, fluency practice, review.
  - `sequencing`: how software chooses what comes next and how hard: difficulty, target success rates,
    policies, bandits, schedulers.
  - `learner-model`: how what a learner knows is estimated: BKT, IRT, Elo, deep knowledge tracing,
    cognitive diagnosis, forgetting models.
  - `assessment`: how knowing is observed and judged: tests, checks, item design, distractors, transfer
    forms, teacher assessment.
  - `engagement`: motivation, rewards, games, affect, the adult's part in play.
  - `evaluation`: how to tell whether the whole thing teaches: trials, outcome measures, metrics.
  - `governance`: law, privacy, safety, screen time, accessibility.
- **Build sample**: content 14, instruction 12, sequencing 9, practice 8, assessment 4, learner-model 4,
  engagement 4, governance 3, evaluation 2.

### Subject (`subject`)

- **Question**: Which subject is it about?
- **Values**: `maths`, `literacy`, `oral-language`, `science`, `computing`, `geography`, `history`, `music`, `art`, `design-technology`, `physical-education`, `cross-subject`
- **Value notes**: `literacy` covers reading, phonics, spelling and writing; `oral-language` covers talk and
  vocabulary; `computing`, `geography`, `history`, `music`, `art`, `design-technology` and `physical-education`
  cover England's seven compulsory KS1 foundation subjects (added in Stage 2d, revalidated in
  [`rounds/stage2d-round-1/results.md`](./rounds/stage2d-round-1/results.md)); `cross-subject` is for items
  that hold for any subject (a spacing result, a privacy rule). It is not a catch-all: it is used only when
  the item names no subject or several.
- **Build sample**: cross-subject 35, maths 11, literacy 8, oral-language 4, science 2.

### Authority (`authority`)

- **Question**: How far does it bind Flashtap?
- **Principle**: who stands behind the item and what follows if Flashtap ignores it (competency question 2).
- **Values**: `statute`, `guidance`, `review`, `research`, `proposal`
- **Value notes**:
  - `statute`: law, statutory frameworks and regulators' codes (EYFS, NC, ICO Children's code).
  - `guidance`: official or professional advice that does not bind (Development Matters, NCETM, WHO).
  - `review`: a synthesis of studies (meta-analysis, practice guide, panel, inspectorate review).
  - `research`: one study or one model or tool.
  - `proposal`: our own conclusion or design (a "For Flashtap" bullet, `design/`).
- **Build sample**: research 18, review 15, proposal 13, statute 8, guidance 6.

### Population (`population`)

- **Question**: Which learners does the evidence come from?
- **Principle**: the learners the source studied or the curriculum is written for, by the curricula's own
  labels; Flashtap never sorts a learner by age, but it must know when a finding is carried over from older
  learners (competency question 3).
- **Values**: `early-years`, `school-age`, `adult`, `mixed-age`, `unstated`
- **Value notes**: `early-years` is the EYFS to the end of KS1 or its equivalents (preschool to Grade 2);
  `school-age` is older pupils; `mixed-age` spans both; `unstated` is for items with no learners named
  (a model's maths, our own proposals).
- **Build sample**: early-years 26, unstated 16, mixed-age 9, school-age 5, adult 4.

## Set B: area split into two levels

As set A, but `area` becomes two facets: `field` (`curriculum`, `learning-science`, `adaptive-software`,
`governance`) and a finer `topic` with the agenda's 22 questions as values.

- **For**: matches the agenda and Jonathan's two broad areas word for word.
- **Against**: 22 values breaks T6 (at most a dozen); the topic list is a list of questions, which will change
  as research does, so items would need re-sorting.

## Set C: evidence strength in place of authority

As set A, but `authority` is replaced by `design` (`law-or-guidance`, `randomised`, `quasi-experimental`,
`correlational`, `meta-analysis`, `opinion`, `simulation`).

- **For**: answers "how good is this evidence" directly.
- **Against**: a finding in a topic doc often cites several designs, and our own proposals have none; raters
  will disagree more (the voice domain's experience with mixed items). Better as a stage 3 facet for
  `research` and `review` items only.

## Recommendation

Set A. Each facet answers a competency question (1: area, 2: authority, 3: population; subject sorts every
curriculum question), every value occurred in the build sample, and none needs more than nine values. Set B's
split is kept for stage 2 and 3 facets, and set C's `design` is a natural stage 3 facet.

---

## Stage 2: Curriculum facets (in use, 2026-12-01)

Four facets for items inside our structured curriculum (`area = content`), adopted ahead of the curriculum JSON
schemas so every schema enum maps 1:1 to an `approved` controlled vocabulary term in [`glossary.md`](./glossary.md).
Stage 2 round 1 passed J23 on all four facets (Fleiss' κ 0.82–1.00; OpenAI–Gemini Cohen's κ 0.85–1.00; 0 Unsorted;
T9 94%; see [`rounds/stage2-round-1/results.md`](./rounds/stage2-round-1/results.md)).

### Inclusion role (`inclusion-role`)

- **Question**: Why is this node in our curriculum?
- **Principle**: the provenance role of a concept or skill relative to England's statutory curriculum (competency question 15). Extended to 6 values in Stage 2e (`optional-track` added to separate opt-in learner/family tracks from general `breadth-enrichment`; revalidated in [`rounds/stage2e-round-1/results.md`](./rounds/stage2e-round-1/results.md)).
- **Values**: `statutory-core`, `official-guidance`, `depth-enrichment`, `breadth-enrichment`, `prerequisite-bridge`, `optional-track`
- **Value notes**:
  - `statutory-core`: required by England's statutory National Curriculum or EYFS framework.
  - `official-guidance`: recommended by official England guidance (DfE Ready-to-Progress, Development Matters, Reading/Writing Frameworks, NCETM).
  - `depth-enrichment`: added from mastery, disciplinary or international sources to deepen understanding at a level.
  - `breadth-enrichment`: added from outside England's statutory programme at that level to widen general subject coverage for all learners.
  - `prerequisite-bridge`: added to make an implicit conceptual step explicit between statutory objectives.
  - `optional-track`: belongs to an opt-in, learner- or family-specific curriculum track (such as a specific heritage/additional language or denominational RE programme) enabled only when selected.

### Knowledge form (`knowledge-form`)

- **Question**: What form of knowledge does this node represent?
- **Principle**: the epistemological nature of what is learned, grounded in England NC 2026 draft (substantive vs disciplinary, learning how to learn) and Anderson & Krathwohl (competency question 16).
- **Values**: `factual`, `conceptual`, `procedural`, `disciplinary`, `metacognitive`
- **Value notes**:
  - `factual`: discrete facts, terminology, symbols and conventions recalled directly.
  - `conceptual`: relationships, structures, classifications, models and explanatory principles.
  - `procedural`: methods, algorithms, routines and techniques for carrying out a task.
  - `disciplinary`: subject-specific ways of establishing claims, investigating, reasoning or creating.
  - `metacognitive`: knowledge and regulation of how one learns, remembers, plans and monitors.

### Relation (`relation`)

- **Question**: How does one curriculum node connect to another?
- **Principle**: the directed semantic relationship carried by a graph edge, grounded in `spec-v0.1.md` §3, 1EdTech CASE 1.1, Harlen's Big Ideas and Oak threads (competency question 17).
- **Values**: `prerequisite-strong`, `facilitates`, `part-of`, `spirals-into`, `cross-link`, `confounded-by`, `misconception-of`
- **Value notes**:
  - `prerequisite-strong`: normally necessary before the target node; must be acyclic.
  - `facilitates`: helpful preparation that supports but does not block the target node.
  - `part-of`: taxonomic composition inside a parent grouping; makes no prerequisite claim.
  - `spirals-into`: longitudinal deepening of the same big idea at a higher progression level.
  - `cross-link`: meaningful lateral connection across strands or subjects.
  - `confounded-by`: another skill or modality that can mask or distort evidence of this node.
  - `misconception-of`: links a named misconception to the concept or skill it distorts.

### Teachability (`teachability`)

- **Question**: How can this node be taught and observed?
- **Principle**: the primary medium required to teach and gather valid evidence for a curriculum node, separating interactive software tasks from practical enquiry and adult dialogue (competency question 18).
- **Values**: `digital-interactive`, `hands-on-practical`, `adult-mediated`, `extended-creation`
- **Value notes**:
  - `digital-interactive`: can be practised and observed through self-contained interactive software tasks.
  - `hands-on-practical`: requires physical manipulatives, apparatus, fieldwork, making or first-hand enquiry.
  - `adult-mediated`: requires spoken dialogue, explanation, debate or judgement with a grown-up or peer.
  - `extended-creation`: requires sustained open-ended writing, design, performance or multi-stage project work.

---

## Stage 2b: Extended curriculum & mapping facets (in use, 2026-12-01)

Four facets promoted from `learning-research/curriculum/schema/` pending enums so every schema enum is governed by `taxonomies` with zero homonym collisions against Stage 1. Stage 2b round 1 passed J23 with 100% unanimous agreement (Fleiss' κ = 1.00 on all four facets; T9 92% / 22 of 24; [`rounds/stage2b-round-1/results.md`](./rounds/stage2b-round-1/results.md)).

### Cognitive demand (`cognitive-demand`)

- **Question**: What level of cognitive processing does this node demand?
- **Principle**: Anderson & Krathwohl's (2001) revised cognitive process dimension.
- **Values**: `remember`, `understand`, `apply`, `analyse`, `evaluate`, `create`
- **Value notes**:
  - `remember`: retrieve facts, symbols or conventions from memory.
  - `understand`: construct meaning, classify, compare, summarise or explain.
  - `apply`: execute a procedure, method or model in a situation.
  - `analyse`: break into parts, distinguish structure, infer or relate evidence.
  - `evaluate`: judge reliability, suitability or validity against criteria.
  - `create`: plan, design or compose an original product, text or investigation.

### Alignment (`alignment`)

- **Question**: How closely does an external curriculum objective match the mapped canonical nodes?
- **Principle**: degree and direction of semantic alignment in `curriculum-mapping` files (Schema.org `AlignmentObject` / 1EdTech CASE 1.1).
- **Values**: `exact-match`, `partial-match`, `broader-than`, `narrower-than`, `enrichment-source`, `out-of-scope`
- **Value notes**:
  - `exact-match`: the external objective matches the mapped canonical node(s) in scope and demand.
  - `partial-match`: the external objective overlaps the mapped canonical node(s) while also adding requirements outside them (neither a strict subset nor a strict superset).
  - `broader-than`: the external objective is a strict superset that covers all of the mapped canonical node(s) and extends beyond them.
  - `narrower-than`: the external objective is a strict subset that covers only part of the mapped canonical node(s) with nothing outside them.
  - `enrichment-source`: cited as depth or breadth enrichment from another jurisdiction or mastery source.
  - `out-of-scope`: recorded for completeness but deliberately not mapped to canonical nodes.

### Applied theme (`applied-theme`)

- **Question**: Which cross-cutting applied capability theme does this node develop?
- **Principle**: England NC 2026 draft framework cross-curricular themes (pp. 13–20, Tables 1–2).
- **Values**: `digital-ai-literacy`, `financial-literacy`, `media-literacy`, `learning-how-to-learn`, `oracy`, `numeracy-across-curriculum`

### Framework role (`framework-role`)

- **Question**: What role does this mapped external framework play?
- **Principle**: separates statutory national curricula from non-binding official/intergovernmental guidance, independent pedagogical/published curricula, test specifications and app content packs (avoiding homonyms with Stage 1 `guidance` and `assessment`). Revalidated with 5 values in [`rounds/stage2c-round-1/results.md`](./rounds/stage2c-round-1/results.md) (Fleiss' κ = 1.00 across 30 items).
- **Values**: `national-curriculum`, `guidance-framework`, `independent-curriculum`, `assessment-framework`, `app-content`
- **Value notes**:
  - `national-curriculum`: statutory national or state programme of study (England NC, EYFS, Singapore Primary, Australia v9, Japan Course of Study).
  - `guidance-framework`: non-binding official, professional or intergovernmental standards and progression benchmarks (DfE Ready-to-Progress, Development Matters, Scotland CfE Benchmarks, US Common Core, US NGSS, UNESCO GPF).
  - `independent-curriculum`: complete non-national pedagogical or published curriculum with its own scope and sequence (Montessori Foundation, Waldorf/Steiner, IB PYP, Beast Academy).
  - `assessment-framework`: national or international test, screening check or sampling blueprint (Phonics Screening Check, MTC, SATs, TIMSS, PIRLS).
  - `app-content`: interactive learning product's pack or lesson catalogue (Flashtap TOML packs, Oak National Academy sequences).

---

## Stage 3: Exercise & task-design facets (2026-12-02)

Two facets governing the exercise layer (`exercises/` in `learning-research`), cleanly separating curriculum content (`curriculum/`), implementation-agnostic task blueprints (`exercise` / `exercise-variant`), and concrete software or physical builds (`exercise-implementation`). Validated in [`rounds/stage3-round-1/results.md`](./rounds/stage3-round-1/results.md).

### Pedagogical purpose (`pedagogical-purpose`)

- **Question**: Why is the learner doing this exercise?
- **Principle**: the primary instructional role an exercise plays in the learning cycle, distinguishing discovery, scaffolded acquisition, automaticity, transfer, misconception diagnosis and open-ended creation.
- **Values**: `exploration`, `guided-practice`, `fluency-retrieval`, `transfer-application`, `diagnostic-probe`, `creative-expression`
- **Value notes**:
  - `exploration`: open-ended discovery, manipulation or inquiry to build intuition before formal instruction.
  - `guided-practice`: scaffolded practice with hints, models or step-by-step support while acquiring a new skill.
  - `fluency-retrieval`: rapid recall, spaced retrieval or speeded practice to consolidate automaticity on an acquired skill.
  - `transfer-application`: applying learned skills in novel, mixed, contextual or real-world problem situations.
  - `diagnostic-probe`: targeted check designed to surface a specific misconception or boundary error.
  - `creative-expression`: open-ended making, composing, performing or authoring where the learner creates an original work.

### Scoring mode (`scoring-mode`)

- **Question**: How is evidence of the learner's performance judged?
- **Principle**: the evaluation mechanism that turns a learner's interaction into evidence (or deliberately records no right/wrong score).
- **Values**: `exact-auto`, `tolerance-auto`, `ai-rubric`, `adult-observed`, `self-assessed`, `unscored-exploratory`
- **Value notes**:
  - `exact-auto`: software checks the response deterministically against an exact target answer or finite set of valid answers.
  - `tolerance-auto`: software scores a continuous, spatial, acoustic or motor response within a defined numeric, spatial or timing tolerance.
  - `ai-rubric`: an AI model evaluates an open-ended spoken, written, drawn or conversational response against explicit rubric criteria.
  - `adult-observed`: a parent, teacher or practitioner observes and judges performance directly in person or via playback.
  - `self-assessed`: the learner checks or reflects on their own work against a model, checklist or criteria.
  - `unscored-exploratory`: no right/wrong score is recorded; engagement, creation or open discovery is the goal.

---

## Stage 3b: Exercise delivery & interaction facets (2026-12-02)

Three facets governing how an `exercise` delivers feedback, who participates with the learner, and the physical or virtual environment in which it runs, ensuring every pedagogical enum in `learning-research/exercises/schema/exercise.schema.json` is taxonomy-governed. Validated in [`rounds/stage3b-round-1/results.md`](./rounds/stage3b-round-1/results.md).

### Feedback style (`feedback-style`)

- **Question**: How does the exercise respond to a learner's attempt or action?
- **Principle**: the instructional feedback mechanism presented to the learner during or after an attempt.
- **Values**: `immediate-corrective`, `explanatory-hint`, `natural-consequence`, `conversational-coaching`, `open-reflective`
- **Value notes**:
  - `immediate-corrective`: direct right/wrong signal (tick, chime, highlight or try-again cue) without extended explanation.
  - `explanatory-hint`: targeted pedagogical hint, worked demonstration or misconception-specific explanation shown after an attempt.
  - `natural-consequence`: the simulated world, physical model or visual/audio environment reacts directly to the learner's action so they observe the effect and self-correct without an explicit error message.
  - `conversational-coaching`: interactive turn-by-turn spoken or text dialogue (human or AI) that recasts, asks Socratic follow-ups or nudges the learner forward.
  - `open-reflective`: non-evaluative showcase, playback or reflective prompt with no right/wrong verdict.

### Social mode (`social-mode`)

- **Question**: Who participates with the learner during this exercise?
- **Principle**: the interpersonal grouping supported or required by the exercise (multi-valued on an `exercise`).
- **Values**: `solo`, `adult-co-play`, `peer-pair`, `small-group`
- **Value notes**:
  - `solo`: completed independently by one learner without another person actively participating.
  - `adult-co-play`: done together with a parent, carer or teacher actively prompting, modelling or playing alongside the learner.
  - `peer-pair`: done by two learners collaborating, taking turns or playing head-to-head.
  - `small-group`: done by three or more learners together (e.g. circle game, ensemble music, team game or group drama).

### Learning setting (`learning-setting`)

- **Question**: In what physical or virtual environment does the learner perform this exercise?
- **Principle**: the primary spatial and physical delivery context of the exercise (multi-valued on an `exercise`).
- **Values**: `screen-seated`, `tabletop-hands-on`, `indoor-movement`, `outdoor-nature`, `vr-space`
- **Value notes**:
  - `screen-seated`: seated or stationary interaction with a 2D or 3D screen (tablet, laptop, desktop or phone) without physical manipulatives or whole-body movement.
  - `tabletop-hands-on`: hands-on manipulation of real physical objects, paper, blocks, art materials or instruments at a desk or table (with or without a companion camera or screen).
  - `indoor-movement`: whole-body physical movement, dancing, balance, drama or active games in an indoor open floor space.
  - `outdoor-nature`: outdoor exploration, fieldwork, gardening, nature observation or outdoor physical play.
  - `vr-space`: immersive virtual reality or spatial augmented reality inside a headset.

---

## Stage 3c: Interaction mechanic facet (2026-12-02)

A controlled 12-value facet classifying *what the learner physically or digitally does* in an `exercise`, replacing bespoke free-text mechanic strings so exercises can be queried and balanced across subjects and modalities. Validated in [`rounds/stage3c-round-1/results.md`](./rounds/stage3c-round-1/results.md).

### Interaction mechanic (`interaction-mechanic`)

- **Question**: What primary action does the learner perform to interact with this exercise?
- **Principle**: the core observable learner interaction archetype (digital, physical, vocal, embodied or spatial), at T6's 12-value cap.
- **Values**: `select-match`, `sort-classify`, `sequence-order`, `construct-manipulate`, `adjust-instrument`, `trace-draw`, `encode-compose`, `speak-recite`, `dialogue-roleplay`, `embodied-movement`, `spatial-explore`, `real-world-task`
- **Value notes**:
  - `select-match`: pick, tap or pair from discrete options (multiple-choice, twins, memory pairs, toggling fixed regions).
  - `sort-classify`: assign items into two or more labelled categories, buckets, hoops or Venn sets.
  - `sequence-order`: place items, numbers, events, timeline cards or steps into an ordered sequence.
  - `construct-manipulate`: assemble, combine, partition or rearrange discrete virtual or physical spatial/quantity pieces (blocks, counters, arrays, tangrams, coins, circuits) to form a target quantity, model or structure; excludes symbolic word, letter, code or music tile authoring (`encode-compose`).
  - `adjust-instrument`: continuously dial, slide or position a measurement or control instrument (clock hands, number-line slider, balance scale, ruler, turn dial).
  - `trace-draw`: produce guided or freehand 2D strokes via stylus, finger, pencil or brush (letter/numeral formation, sketching, painting, dot-grid copying).
  - `encode-compose`: author, type or assemble structured symbolic or media output (spelling with letter tiles, building sentences with word magnets, typing/writing text, composing music grids, snapping code blocks).
  - `speak-recite`: produce single-turn or rhythmic spoken or sung output (reading aloud, chanting, pronouncing phonemes, singing) without multi-turn conversation.
  - `dialogue-roleplay`: engage in multi-turn back-and-forth spoken or text conversation, character role-play or Socratic inquiry with a person or AI.
  - `embodied-movement`: perform whole-body physical movement, dance, balance, clapping/rhythm gestures, sport actions or drama staging.
  - `spatial-explore`: navigate and investigate a 3D, VR, AR or real-world outdoor environment (steering, walking, spotting landmarks or habitats, compass navigation).
  - `real-world-task`: carry out an everyday practical-life, crafting, cooking, gardening or tabletop board/card game routine in the physical world.
