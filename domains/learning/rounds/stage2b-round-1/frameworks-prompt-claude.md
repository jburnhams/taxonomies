# Learning taxonomy stage 2b, round 1 (framework-role): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,framework-role,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `framework-role` — What role does this mapped external framework play?

- **`guidance-framework`** (guidance framework): Guidance framework is a framework role for a non-binding official or professional progression document mapped onto our canonical graph. Covers DfE Ready-to-Progress criteria, Development Matters, Scotland CfE Benchmarks, US NGSS, NCETM spines and Harlen's Big Ideas. Excludes statutory curricula (`national-curriculum`) and national test blueprints (`assessment-framework`). Near miss: England NC 2013 statutory programme of study: binding statute, so `national-curriculum`.
- **`assessment-framework`** (assessment framework): Assessment framework is a framework role for a national test, screening check or sampling specification mapped onto our canonical graph. Covers England Phonics Screening Check, Multiplication Tables Check (MTC), KS1/KS2 SATs test frameworks, TIMSS and PIRLS. Excludes teaching programmes (`national-curriculum`) and app content packs (`app-content`). Near miss: A statutory Year 4 programme of study: sets what must be taught rather than a test blueprint, so `national-curriculum`.
- **`app-content`** (app content): App content is a framework role for an interactive learning product's pack or lesson catalogue mapped onto our canonical graph. Covers Flashtap TOML packs, Oak National Academy lesson sequences or future adaptive apps mapped for coverage and gap analysis. Excludes official national curricula (`national-curriculum`). Near miss: A DfE teaching framework PDF: official guidance, so `guidance-framework`.
- **`national-curriculum`** (national curriculum): National curriculum is a framework role for a statutory national or state programme of study mapped onto our canonical graph. Covers England NC 2013/2026, EYFS statutory framework, Singapore Primary syllabuses, Australia v9, Scotland CfE outcomes and Japan Course of Study. Excludes advisory progression guides (`guidance-framework`) and test specifications (`assessment-framework`). Near miss: DfE Ready-to-Progress mathematics guidance: advisory rather than statutory law, so `guidance-framework`.

## Items (20 items)

- **f01**: Department for Education, National Curriculum in England: Mathematics programmes of study (statutory).
- **f02**: Ministry of Education Singapore, Primary Mathematics Syllabus P1–P6 (statutory national syllabus).
- **f03**: ACARA, Australian Curriculum Version 9.0: Mathematics and Science (F–10 national curriculum).
- **f04**: Department for Education, EYFS Statutory Framework (September 2026 edition).
- **f05**: MEXT Japan, Elementary School Course of Study: Mathematics (statutory national standard).
- **f06**: DfE & NCETM, Teaching mathematics in primary schools (Ready-to-progress non-statutory criteria).
- **f07**: DfE, Development Matters: non-statutory curriculum guidance for the Early Years Foundation Stage.
- **f08**: Education Scotland, Curriculum for Excellence Benchmarks: Numeracy and Mathematics (advisory).
- **f09**: Association for Science Education (Harlen ed.), Principles and Big Ideas of Science Education.
- **f10**: DfE, The Reading Framework: teaching the foundations of literacy (advisory guidance).
- **f11**: STA, Assessment framework for the Year 1 Phonics Screening Check.
- **f12**: STA, Multiplication Tables Check (MTC) assessment framework for Year 4.
- **f13**: STA, Key Stage 2 Mathematics national curriculum test framework (SATs blueprint).
- **f14**: IEA, TIMSS 2023 Mathematics and Science Assessment Frameworks.
- **f15**: IEA, PIRLS 2026 Reading Assessment Framework.
- **f16**: Flashtap TOML content packs (`maths-number.toml`, `time.toml`, `literacy-early.toml`).
- **f17**: Oak National Academy open API lesson sequences, units and formative quizzes.
- **f18**: Khan Academy Kids interactive skill catalogue mapped to early numeracy and phonics.
- **f19**: Duolingo ABC lesson progression mapped to early reading skills.
- **f20**: White Rose Maths digital app exercise bank mapped to primary maths steps.
