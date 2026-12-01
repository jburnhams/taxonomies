# Learning taxonomy stage 2b, round 1 (cognitive-demand): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,cognitive-demand,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `cognitive-demand` — What level of cognitive processing does this node demand?

- **`analyse`** (analyse): Analyse is a cognitive demand for breaking material into parts, comparing underlying structures, inferring unstated causes or relating evidence. Covers making inferences from story dialogue, comparing fractions with different denominators, using branching classification keys, interpreting data tables and examining food-web interdependence. Excludes judging against explicit criteria (`evaluate`). Near miss: Sorting pictures into mammals and birds by a taught rule: basic classification, so `understand`.
- **`understand`** (understand): Understand is a cognitive demand for constructing meaning by classifying, comparing, interpreting, summarising or explaining relationships. Covers grouping animals or materials by properties, explaining place value, interpreting part-whole diagrams and answering literal or sequence questions about a story. Excludes direct rote recall (`remember`) and executing procedures (`apply`). Near miss: Executing column subtraction on a three-digit problem: carrying out a procedure, so `apply`.
- **`remember`** (remember): Remember is a cognitive demand for retrieving discrete facts, symbols, definitions or conventions directly from long-term memory. Covers recall of number bonds, multiplication tables, GPCs, unit conversions and named classifications. Excludes explaining why (`understand`) or executing a multi-step method (`apply`). Near miss: Explaining why 2/4 equals 1/2: constructs conceptual meaning, so `understand`.
- **`create`** (create): Create is a cognitive demand for planning, designing or composing an original text, investigation, solution or artefact. Covers writing original narratives, designing a fair scientific test from a question, and producing a digital or physical design. Excludes executing a fixed procedure (`apply`). Near miss: Copying or tracing letter shapes accurately: routine execution, so `apply`.
- **`apply`** (apply): Apply is a cognitive demand for carrying out a learned procedure, algorithm, method or representation to solve a task. Covers blending phonemes to decode words, measuring with rulers, setting clock hands, calculating sums and differences, and constructing simple food chains or pictograms. Excludes decomposing structure or inferring unstated causes (`analyse`). Near miss: Judging which material is most suitable for an umbrella based on competing properties: requires criterion-based judgement, so `evaluate`.
- **`evaluate`** (evaluate): Evaluate is a cognitive demand for making justified judgements about suitability, reliability, bias or validity against explicit criteria. Covers judging whether a material is suitable for a use, evaluating source bias and misinformation in texts, and appraising whether experimental evidence supports a conclusion. Excludes producing an original design or composition (`create`). Near miss: Identifying the parts of an argument without judging its reliability: that is `analyse`.

## Items (30 items)

- **c01**: Recall that there are 60 minutes in an hour and 24 hours in a day.
- **c02**: Recall number bonds and related subtraction facts to 10 automatically.
- **c03**: Name the five vertebrate animal groups: fish, amphibians, reptiles, birds and mammals.
- **c04**: Say the pure phoneme for each taught Phase 2 single-letter grapheme.
- **c05**: Recite the twelve months of the year in order.
- **c06**: Explain why a tree is classified as a plant rather than a separate category.
- **c07**: Group everyday objects by the material they are made of rather than their colour or function.
- **c08**: Recognise that 2/4 and 1/2 represent the same proportion of a whole.
- **c09**: Summarise the sequence of key events in a story heard aloud.
- **c10**: Explain how the particle arrangement of a solid differs from that of a liquid.
- **c11**: Use formal columnar addition to calculate 348 + 275 with regrouping.
- **c12**: Blend taught graphemes from left to right to decode an unfamiliar CVC word.
- **c13**: Measure the length of a desk to the nearest centimetre using a ruler.
- **c14**: Set the hands of an analogue clock to show twenty-five past four.
- **c15**: Use a proportional bar model to solve a missing-part subtraction word problem.
- **c16**: Infer a character's unspoken motive from clues in their dialogue and actions.
- **c17**: Use a branching classification key to identify an unfamiliar invertebrate.
- **c18**: Predict how removing a predator would affect populations across a food web.
- **c19**: Compare two experimental data tables to identify which variable changed the outcome.
- **c20**: Compare and order unit and like fractions with denominators up to 12.
- **c21**: Judge whether a news article shows bias or misinformation using source evidence.
- **c22**: Evaluate which of three candidate materials is best suited for a waterproof raincoat and justify why.
- **c23**: Appraise whether a classmate's scientific conclusion is supported by their recorded results.
- **c24**: Critique whether an AI-generated summary accurately reflects the original source text.
- **c25**: Judge whether a financial advert is a scam using verification criteria.
- **c26**: Plan and design a fair scientific test to investigate how temperature affects dissolving.
- **c27**: Compose an original multi-paragraph adventure story with planned characters and plot.
- **c28**: Design and build a prototype bridge from card to span 30 cm and hold 500 g.
- **c29**: Compose a short original rhythm and melody pattern for two percussion instruments.
- **c30**: Formulate a new mathematical word problem whose solution requires 3/4 of 24.
