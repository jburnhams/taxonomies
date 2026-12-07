# Stage 3e Round 1: Progression & Pacing Concept Disambiguation

Classify each item into **exactly one** of the 5 controlled terms below, or `Unsorted` if none fits.
Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,concept` (no markdown fences, no commentary).

## Terms

### `difficulty-step`
- **Definition**: Difficulty step is a setting of an item template that makes its items harder or easier.
- **Scope**: Includes number range, number of choices, arrangement of objects and Flashtap's steps chosen by the engine. Never called a stage or a level.
- **Near miss**: A curriculum level such as Scotland's Early level (`curriculum-objective` labels).

### `progression`
- **Definition**: Progression is an ordered path of skills or objectives through a strand.
- **Scope**: Includes curricula's progressions, NCETM's spine and the US progressions documents. Excludes the research-based developmental sequence (`learning-trajectory`).
- **Near miss**: Teaching along a learning trajectory: research order, not curriculum order.

### `progression-band`
- **Definition**: Progression sub-level is an ordered cross-subject subdivision of a progression level, finer than the level it sits in, that groups canonical skills of comparable developmental demand across subjects so learners advance broadly rather than in one subject alone.
- **Scope**: Includes canonical cross-subject sub-tiers nested inside a `progression-level` (such as `L0.1`–`L0.4` within `L0` or `L1.1`–`L1.3` within `L1`, analogous to Development Matters' bands, Birth to 5 Matters' Ranges and CEFR sub-levels), constrained so no `prerequisite` edge runs backwards across sub-levels. Excludes a coarse multi-year stage (`progression-level`), a range of several levels grouped together (the reverse nesting), a single-strand ordered skill list (`progression`), a single item template's setting (`difficulty-step`), the values a skill takes in each sub-level (`parameter-scale`) and the runtime unlock rule (`pacing-gate`).
- **Near miss**: `L0` (*Early Foundations*) as a whole: that is a coarse `progression-level`, not a `progression-band`. A range of several levels, such as "levels 3 to 5" or a "beginner band": the reverse nesting, which is larger than a level, not a sub-level.

### `pacing-gate`
- **Definition**: Pacing gate is a runtime sequencing rule that keeps a later progression sub-level closed until a learner has shown sufficient mastery across active core subjects in the preceding sub-level.
- **Scope**: Includes adaptive-engine sub-level-unlock thresholds (such as requiring two-thirds of active implemented skills overall and a per-subject floor before opening the next `progression-band`), evaluated only over the learner's active tracks and implemented exercises without modifying skill mastery estimates. Excludes a curriculum graph dependency (`prerequisite`), a static cross-subject grouping (`progression-band`) and an age-based school promotion rule (`key-stage`).
- **Near miss**: Requiring counting before addition via a curriculum graph edge: that is a `prerequisite`, not a `pacing-gate`.

### `progression-level`
- **Definition**: A progression level is a coarse multi-year stage on our curriculum's ability-based ladder, anchored to national curriculum stages as context rather than age gates.
- **Scope**: Our canonical coarse level scale (`L0` Early Foundations through `L6` Upper Secondary) used to locate topics and skills by broad developmental sophistication while keeping Flashtap's rule that learners progress by evidence of ability, never age. Excludes a statutory school stage (`key-stage`), a finer cross-subject tier nested inside a level (`progression-band`) and a single-strand sequence (`progression`).
- **Near miss**: `L1.2` (*Mid Core Foundations*): a finer cross-subject subdivision inside `L1`, which is a `progression-band`, not a `progression-level`; England `Key Stage 1` is a statutory legal stage (`key-stage`) belonging to DfE, mapped onto `L1`.

## Items

- `p15`: An authored strand-level ordering of historical chronology skills from personal timelines to local history to ancient civilisations.
- `p21`: A scheduler rule that refuses to serve any `L1.2` rounds until the learner has demonstrated at least 67% of active `L1.1` skills and at least 50% in each active core subject.
- `p22`: A software scheduler check that inspects only the activities a child has opted into and has available in the app to decide whether the next cross-disciplinary tier becomes playable.
- `p05`: Defining seven macro ability tiers from early childhood (`L0`) through upper secondary (`L6`) as the backbone of the curriculum ladder.
- `p20`: The four-rung ladder of `(choices, top)` settings defined on Flashtap's `BONDS_10` template that the adaptive stair moves up or down.
- `p03`: Tagging the entire topic of algebraic manipulation as belonging to coarse ability tier `L5` on the canonical `L0`–`L6` ladder.
- `p12`: NCETM's additive reasoning spine laying out the step-by-step sequence of arithmetic skills within the calculation strand.
- `p09`: A developmental slice clustering early colour words, counting three objects, turn-taking and recognising common pets across multiple curriculum areas.
- `p18`: Switching the arrangement parameter of an object-counting template from a neat horizontal line to a scattered cluster to make items harder.
- `p25`: A configurable unlock policy in the recommendation engine that opens tier `k+1` only once the learner crosses the cross-subject mastery floor in tier `k`.
- `p23`: Holding back `L0.4` arithmetic rounds for a child who aced all `L0.3` Maths skills but has not yet shown half of `L0.3`'s active Phonics skills.
- `p16`: Raising a counting round's `top` parameter from 5 to 10 and increasing the number of on-screen choices from 3 to 6 inside the same template.
- `p17`: Shortening the flash duration on a subitising round from 2.0 seconds to 0.8 seconds and disallowing a second peek within the same item template.
- `p08`: Placing consonant-blend decoding, two-digit subtraction and classifying vertebrate groups into the same cross-disciplinary checkpoint slice inside a broader stage.
- `p04`: Comparing how coarse tier `L3` (Consolidating Primary) aligns with Scotland Second Level and Singapore Primary 5–6.
- `p19`: Stepping a clock-reading template from 2 answer choices to 4 choices and widening its distractor closeness without changing the underlying skill.
- `p02`: The top-level ability tier `L4` (Lower Secondary Foundations) used to anchor whole subjects to Key Stage 3 expectations without gating by age.
- `p01`: The broad multi-year tier `L2` (Developing Fluency) in the canonical curriculum ladder that spans roughly Lower Key Stage 2 across all subjects.
- `p14`: The US Common Core progression document tracing the sequence of geometry skills within a single mathematical domain from shapes to proofs.
- `p06`: The cross-subject tier `L0.2` grouping early everyday vocabulary, counting to 5, matching identical letters and distinguishing living from non-living things inside `L0`.
- `p10`: Exporting four ordered sub-tiers inside `L0` so any learning app knows which Maths, Phonics and Science skills sit side-by-side at the same developmental point.
- `p07`: Grouping early sentence writing, place value to 100, seasonal weather and basic map symbols into the middle slice of a key-stage tier so all subjects move forward together.
- `p24`: A runtime breadth check evaluated at the start of every session to prevent a learner from racing two tiers ahead in Maths while leaving Literacy untouched.
- `p13`: The ordered sequence of phonics skills within the decoding strand from single-letter GPCs to consonant digraphs, vowel digraphs and split digraphs.
- `p11`: The ordered list of fraction skills inside the Number strand moving from equal halves to quarters, thirds, equivalent fractions and adding unlike denominators.
