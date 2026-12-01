# Learning taxonomy stage 2b, round 1 (alignment): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,alignment,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `alignment` — How closely does the external objective match the mapped canonical node(s)?

- **`exact-match`** (exact match): Exact match is an alignment indicating that an external curriculum objective matches the mapped canonical nodes in scope and demand. Used in `curriculum-mapping` files when the external statement neither omits key parts of the canonical node(s) nor extends beyond them. Excludes range or depth differences (`partial-match`). Near miss: Mapping Australia Year 2 "twos only" to `tables.2_5_10`: narrower parameter range, so `partial-match`.
- **`out-of-scope`** (out of scope): Out of scope is an alignment indicating that an external curriculum objective is recorded for completeness but deliberately not mapped to canonical nodes. Used to document statutory statements intentionally excluded from our curriculum or app scope (such as collective worship or non-digital physical performance) with a rationale note. Excludes partial coverage (`partial-match`). Near miss: A science fair-test objective mapped to a canonical node with `hands-on-practical` teachability: in our curriculum graph even if not in Flashtap, so `exact-match`.
- **`enrichment-source`** (enrichment source): Enrichment source is an alignment indicating that an external objective is cited as the origin of a depth or breadth enrichment node in our curriculum. Used in enrichment mapping files to trace why a non-England-statutory node (such as early pushes and pulls from Scotland/NGSS) was added at a given level. Excludes direct statutory alignment (`exact-match`). Near miss: Mapping England Year 1 statutory materials to `science.materials.everyday_properties`: core statutory alignment, so `exact-match`.
- **`partial-match`** (partial match): Partial match is an alignment indicating that an external curriculum objective overlaps the mapped canonical nodes but differs in parameter range, subset or depth. Used when an external objective covers only part of a canonical node's range (such as Australia Year 4 10x10 tables vs England 12x12) or mixes matched and unmatched elements. Excludes full equivalence (`exact-match`). Near miss: An external objective that is a strict superset spanning multiple unmapped topics: that is `broader-than`.
- **`narrower-than`** (narrower alignment): Narrower alignment is an alignment indicating that an external curriculum objective covers only a specific sub-case inside a broader canonical node. Used when an external standard specifies one narrow case of a canonical skill or topic without differing in general framing. Excludes coarse high-level objectives (`broader-than`). Near miss: An objective that overlaps partially while also adding unrelated requirements: that is `partial-match`.
- **`broader-than`** (broader alignment): Broader alignment is an alignment indicating that an external curriculum objective is coarser and encompasses more than the mapped canonical nodes. Used when a high-level framework statement spans an entire strand or multiple concepts of which only some canonical nodes are linked. Excludes narrower objectives (`narrower-than`). Near miss: An objective covering 2s only inside a 2/5/10 node: smaller scope, so `partial-match` or `narrower-than`.

## Items (30 items)

- **a01**: External: England Y2 'Recall and use multiplication and division facts for the 2, 5 and 10 tables' -> Canonical: `maths.number.multiplication.tables.2_5_10` (2, 5, 10 tables).
- **a02**: External: England Y1 'Identify and name a variety of everyday materials and group by simple physical properties' -> Canonical: `science.materials.everyday_properties`.
- **a03**: External: England Y3 'Add and subtract fractions with the same denominator within one whole' -> Canonical: `maths.number.fractions.add_sub_like_within_whole`.
- **a04**: External: England Y1 'Tell the time to the hour and half past' -> Canonical: `maths.measurement.time.hour_half`.
- **a05**: External: England Y2 'Know the number of minutes in an hour and hours in a day' -> Canonical: `maths.measurement.time.facts`.
- **a06**: External: Australia Y4 'Recall multiplication facts up to 10x10' -> Canonical: `maths.number.multiplication.tables.6_7_9_11_12` (covers up to 10x10 but omits 11x and 12x).
- **a07**: External: Australia Y2 'Recall multiplication facts for twos' -> Canonical: `maths.number.multiplication.tables.2_5_10` (covers 2s only, omits 5s and 10s).
- **a08**: External: Japan G2 'Multiply 1-digit numbers 1x1 to 9x9' -> Canonical: `maths.number.multiplication.tables.6_7_9_11_12` (stops at 9x9, omits 11x and 12x).
- **a09**: External: US G1 'Count to 120' -> Canonical: `maths.number.place_value.to_100` (overlaps 0-100 and extends to 120).
- **a10**: External: Singapore P1 'Mental calculation within 20 and 2-digit + ones without renaming' -> Canonical: `maths.number.add_sub.mental_two_digit` (covers no-renaming subset only).
- **a11**: External: England NC 2026 framework 'In history, geography and science, substantive and disciplinary knowledge are separated' -> Canonical: `science.working_scientifically.fair_test` (one concrete enquiry skill inside that whole-curriculum rule).
- **a12**: External: England EYFS ELG 'Have a deep understanding of number to 10, including composition' -> Canonical: `maths.number.cardinality.give_n` (one specific skill inside a much wider ELG).
- **a13**: External: Wales 'What Matters: The world around us is full of living things which depend on each other' -> Canonical: `science.biology.habitats_and_food_chains` (coarse statement spanning KS1 to KS4).
- **a14**: External: Singapore P3 'Diversity of living and non-living things, plants, animals, fungi and bacteria' -> Canonical: `science.biology.living_dead_never_alive` (spans several unmapped biology topics too).
- **a15**: External: England NC KS1 'Working scientifically across all KS1 science topics' -> Canonical: `science.materials.everyday_properties` (broad cross-topic mandate mapped to one node).
- **a16**: External: US G1 'Partition circles and rectangles into two and four equal shares' -> Canonical: `maths.number.fractions.quarter_shape` (specifies circles and rectangles only, a sub-case of general shapes).
- **a17**: External: State standard 'Identify oak and maple leaves locally' -> Canonical: `science.biology.common_plants_and_structure` (two specific tree species inside general wild/garden plants).
- **a18**: External: Local syllabus 'Read the 5-minute intervals on a clock face using 5, 10, 15 past only' -> Canonical: `maths.measurement.time.five_minutes` (specific sub-case of 5-minute reading).
- **a19**: External: Draft objective 'Spell the days of the week Monday to Friday' -> Canonical: `english.transcription.spell_from_phonemes` (narrow word-list sub-case inside spelling).
- **a20**: External: Early years checklist 'Count 1 to 5 lined-up plastic bears' -> Canonical: `maths.number.cardinality.count_objects` (narrow concrete sub-case of counting sets).
- **a21**: External: Scotland Early level `SCN 0-07a` 'Recognise simple pushes and pulls' -> Cited in `international-enrichment.json` as the origin of L1 breadth node `science.forces.early_push_pull`.
- **a22**: External: Singapore P1 'Adding and subtracting within 100 using algorithms' -> Cited as the origin of L1 breadth enrichment node `maths.number.add_sub.written_algorithms_100`.
- **a23**: External: US NGSS `K-PS2-1` 'Compare different strengths of pushes and pulls' -> Cited as enrichment origin for L1 `science.forces.early_push_pull`.
- **a24**: External: Harlen 2010 Big Idea 1 'All matter is made of very small particles' -> Cited as conceptual depth origin for `science.materials.particle_model`.
- **a25**: External: Scotland Benchmarks 'Understands that the equals sign represents a balance' -> Cited as depth enrichment origin for `maths.number.composition.bar_model_missing_part`.
- **a26**: External: England Education Act 'Provide a daily act of collective worship' -> Recorded with `nodes: []` and note 'Intentionally excluded from curriculum graph'.
- **a27**: External: England NC PE 'Swim competently, confidently and proficiently over a distance of at least 25 metres' -> Recorded with `nodes: []` and note 'Physical swimming out of current core scope'.
- **a28**: External: England EYFS ELG 'Manage their own basic hygiene and personal needs, including dressing and going to the toilet' -> Recorded with `nodes: []` and note 'Personal self-care excluded'.
- **a29**: External: England NC Music 'Play and perform in solo and ensemble contexts using their voices' -> Recorded with `nodes: []` and note 'Music not yet in scope'.
- **a30**: External: England NC KS1 'Hold a pencil comfortably and correctly' -> Recorded with `nodes: []` in digital pack mapping with note 'Physical pencil grip excluded from tap-only pack'.
