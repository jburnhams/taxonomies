# Probe round: structure

Classify each item into **exactly one** of the 10 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `learner-state`
- **Definition**: Learner state is a property of a learner and a skill that says how far the skill is learned.
- **Scope**: Includes Flashtap's reporting states introduced, emerging, independent, generalised and retained.
- **Near miss**: A mastery threshold: the cut on the estimate, not the state.

### `skill-graph`
- **Definition**: A skill graph is a content structure of skills joined by typed relations, with each skill placed in a progression sub-level, that an app reads to decide what a learner can start next.
- **Scope**: Includes learning-research's canonical curriculum graph (nodes from `sub-subject` down to `sub-skill`, its `relation` edges such as `prerequisite-strong` and `part-of`, and each skill's `progression-band`) and the graph of skills Flashtap reads. Excludes one curriculum's ordered list (`progression`), the alignment of our nodes to an external framework (`curriculum-mapping`), a learner's estimates over the skills (`learner-state`) and the runtime unlock rule (`pacing-gate`).
- **Near miss**: A knowledge graph of facts such as Wikidata: it links entities and their properties, not skills to learn, so "knowledge graph" is not an alias.

### `prerequisite`
- **Definition**: Prerequisite is a relation from one skill to another that must be secure first.
- **Scope**: Includes Flashtap's edges, authored and reviewed. Excludes order taken only from a curriculum's listing.
- **Near miss**: A curriculum's year placement: convention, not a prerequisite.

### `pacing-gate`
- **Definition**: Pacing gate is a runtime sequencing rule that keeps a later progression sub-level closed until a learner has shown sufficient mastery across active core subjects in the preceding sub-level.
- **Scope**: Includes adaptive-engine sub-level-unlock thresholds (such as requiring two-thirds of active implemented skills overall and a per-subject floor before opening the next `progression-band`), evaluated only over the learner's active tracks and implemented exercises without modifying skill mastery estimates. Excludes a curriculum graph dependency (`prerequisite`), a static cross-subject grouping (`progression-band`) and an age-based school promotion rule (`key-stage`).
- **Near miss**: Requiring counting before addition via a curriculum graph edge: that is a `prerequisite`, not a `pacing-gate`.

### `difficulty-step`
- **Definition**: Difficulty step is a setting of an item template that makes its items harder or easier.
- **Scope**: Includes number range, number of choices, arrangement of objects and Flashtap's steps chosen by the engine. Never called a stage or a level.
- **Near miss**: A curriculum level such as Scotland's Early level (`curriculum-objective` labels).

### `parameter-scope`
- **Definition**: An objective parameter bound is a concrete limit on one or more parameter dimensions recorded on a curriculum mapping objective to capture what range or subset an external framework expects at a given stage.
- **Scope**: Stored on `curriculum-mapping` objectives (`parameter_scope`, for example `number_range: [0, 20]` or `max_denominator: 4`) and displayed by `compare.py matrix` so cross-jurisdiction comparison distinguishes range differences without splitting canonical skill nodes. Excludes the abstract axis defined on the canonical skill (`parameter-dimension`).
- **Near miss**: `number_range` declared on a canonical skill definition: that is the abstract `parameter-dimension`, whereas `[0, 20]` on a mapping objective is an `objective parameter bound` (`parameter-scope`).

### `parameter-scale`
- **Definition**: A parameter scale is an ordered list of the values that one parameter dimension, or several that move together, takes for a skill, each tied to the progression sub-level where it first applies.
- **Scope**: Includes a number-range scale for counting things (up to 10 at `L0.2`, up to 20 at `L0.3`) and a joint scale over number range, arrangement and exposure. It is product-neutral, with each step marked as mapped from curriculum objectives, read from a live app or our judgement, so an app maps its own difficulty steps onto it. Excludes the axis itself (`parameter-dimension`), one framework's limit on one objective (`parameter-scope`) and a single item template's setting (`difficulty-step`).
- **Near miss**: Counting to 20 in a game's third difficulty step: that is a `difficulty-step`, one app's setting, which a parameter scale step is mapped onto.

### `progression`
- **Definition**: Progression is an ordered path of skills or objectives through a strand.
- **Scope**: Includes curricula's progressions, NCETM's spine and the US progressions documents. Excludes the research-based developmental sequence (`learning-trajectory`).
- **Near miss**: Teaching along a learning trajectory: research order, not curriculum order.

### `curriculum-mapping`
- **Definition**: A curriculum mapping is a versioned alignment linking our canonical curriculum nodes to an external framework's codes, wording and edition.
- **Scope**: Stored separately from the canonical graph (as JSON files mirroring Schema.org `AlignmentObject` and 1EdTech CASE 1.1) so multiple frameworks and future editions (such as England NC 2013 vs 2026 draft) map cleanly without altering canonical IDs. Excludes the canonical graph itself.
- **Near miss**: A prerequisite edge between two canonical skills: that is a graph `relation`, not an external mapping.

### `parameter-dimension`
- **Definition**: A parameter dimension is a variable attribute of a skill that controls complexity or range without multiplying separate skill nodes.
- **Scope**: Covers continuous or discrete axes such as number range (`[1, 10]`, `[1, 100]`), spatial arrangement (`line`, `array`, `scattered`), word structure (`CVC`, `CCVC`), or exposure duration, preventing Cartesian explosion in the skill graph (`spec-v0.1.md` §3). Excludes distinct conceptual skills (`skill`). Rule of thumb for two forms of one thing: they are one skill with a parameter dimension only when the later form is the same task on the same material made harder (more of it, as a wider number range that contains the smaller one; a longer or more complex structure, as AB to ABB or CVC to CCVC; or less support, as a line to scattered objects). They are separate skills when the later form brings new things to learn that the earlier form does not contain (each phonics phase's new graphemes) or works on different material that a learner may handle in one form and not the other (patterns of objects against patterns of drawn shapes). When a case could be read either way, split (Jonathan, 2026-12-04: "err on the side of dupes").
- **Near miss**: A discrete `difficulty-step` inside one Flashtap game template: a concrete point chosen along one or more parameter dimensions. One grapheme skill for Phases 2-5 with the phase as its parameter: each phase teaches graphemes the earlier ones do not contain, so each phase is its own `skill`.

## Items

str001: In my lesson notes for mental addition, I follow our product-independent ladder of paired values anchored to sub-levels: sums within 5 with counters at L0.3, sums within 15 with number lines at L1.1, and sums within 50 with bare numerals at L1.4. Every rung records whether it stems from national syllabuses, an observed app, or editorial judgement so individual maths products can align their internal tiers to it.
str003: Pointing to the shared class chart for copying bead sequences, Ms Patel asks her pupils: 'For this single pattern skill, our app-neutral chart places two-colour repeats at sub-level L0.2, three-colour repeats at L0.4, and four-colour repeats at L1.1—which sub-level's repeat count are we practising today, whichever tablet activity we pick?'
str005: Before Thursday's biology session, I inspect the central content network that our learning software consults to determine which abilities Year 3 pupils may tackle next. It organises learnable abilities from broad subject branches down to fine-grained sub-abilities, assigning each entry to a designated sub-level and joining them through typed dependency and composition links.
str002: Curriculum objective: for tracing movement commands on a square grid, apply the shared ordered sequence of combined grid sizes and instruction lengths paired with the sub-level where each first enters—a 3-by-3 grid with two moves at L0.2, a 4-by-4 grid with four moves at L0.4, and a 6-by-6 grid with seven moves at L1.2. Maintained apart from any single coding product, this sequence allows different tools to tie their own exercise presets to common milestones.
str007: On the interactive board, Maya traces the branching web of primary geography capabilities, where wide themes divide into finer sub-capabilities marked with sub-level bands and linked via typed component and build-on arrows. 'Which new fieldwork task will the school programme let you begin right after measuring rainfall?' asks Mr Davies.
str004: In today's phonics tablet game, the third preset of the word-matching template uses five-letter words, four answer buttons, and a two-second flash. Pupils who breeze through the second preset are moved up to this template setting on their next round.
str006: Learning design objective: assemble every primary music competency, from wide domains such as pitch and pulse down to atomic sub-competencies, into one connected architecture where each node holds a sub-level placement and carries labelled part-whole and enabling links. Any adaptive music platform queries this unified architecture to identify which fresh competencies a child is eligible to begin.
str008: During a Year 4 nature enquiry, pupils browse an interactive web of linked encyclopaedia cards connecting animals, habitats, and food chains through typed arrows such as 'inhabits' and 'feeds on'. Each card stores factual attributes about a living thing so children can follow linked facts across the ecosystem for their group poster.
