# Learning taxonomy stage 2c, round 1 (framework-role): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,framework-role,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `framework-role` — What role does this mapped external framework play?

- **`assessment-framework`** (assessment framework): Assessment framework is a framework role for a national test, screening check or sampling specification mapped onto our canonical graph. Covers England Phonics Screening Check, Multiplication Tables Check (MTC), KS1/KS2 SATs test frameworks, TIMSS and PIRLS. Excludes teaching programmes (`national-curriculum`) and app content packs (`app-content`). Near miss: A statutory Year 4 programme of study: sets what must be taught rather than a test blueprint, so `national-curriculum`.
- **`guidance-framework`** (guidance framework): Guidance framework is a framework role for a non-binding official, professional or intergovernmental progression document mapped onto our canonical graph. Covers DfE Ready-to-Progress criteria, Development Matters, Scotland CfE Benchmarks, US Common Core, US NGSS, UNESCO Global Proficiency Framework, NCETM spines and Harlen's Big Ideas. Excludes statutory curricula (`national-curriculum`), independent pedagogical or published curricula (`independent-curriculum`) and test blueprints (`assessment-framework`). Near miss: The Montessori Foundation Scope & Sequence: a complete independent pedagogical curriculum rather than official or intergovernmental guidance, so `independent-curriculum`.
- **`national-curriculum`** (national curriculum): National curriculum is a framework role for a statutory national or state programme of study mapped onto our canonical graph. Covers England NC 2013/2026, EYFS statutory framework, Singapore Primary syllabuses, Australia v9, Scotland CfE outcomes and Japan Course of Study. Excludes advisory progression guides (`guidance-framework`) and test specifications (`assessment-framework`). Near miss: DfE Ready-to-Progress mathematics guidance: advisory rather than statutory law, so `guidance-framework`.
- **`independent-curriculum`** (independent curriculum): Independent curriculum is a framework role for a complete non-national pedagogical or published curriculum mapped onto our canonical graph. Covers alternative pedagogical traditions and published multi-year programmes with their own scope and sequence — such as Montessori Foundation, Waldorf/Steiner, IB Primary Years Programme (PYP), Cambridge Primary and Beast Academy (AoPS). Excludes statutory national curricula (`national-curriculum`), official/intergovernmental advisory guidance (`guidance-framework`) and interactive software content packs (`app-content`). Near miss: UNESCO Global Proficiency Framework (GPF): an intergovernmental reference benchmark rather than a teaching curriculum, so `guidance-framework`.
- **`app-content`** (app content): App content is a framework role for an interactive learning product's pack or lesson catalogue mapped onto our canonical graph. Covers Flashtap TOML packs, Oak National Academy lesson sequences or future adaptive apps mapped for coverage and gap analysis. Excludes official national curricula (`national-curriculum`). Near miss: A DfE teaching framework PDF: official guidance, so `guidance-framework`.

## Items (30 items)

- **f01**: New Zealand Ministry of Education Te Mātaiaho: The Refreshed New Zealand Curriculum (Years 0–8 Mathematics and Statistics, statutory national curriculum)
- **f02**: Finland National Agency for Education (EDUFI) National Core Curriculum for Basic Education (Grades 1–6, statutory national curriculum)
- **f03**: Ireland Department of Education Primary Mathematics Curriculum (Junior Infants to 6th Class, 2023 statutory national curriculum)
- **f04**: Wales Curriculum for Wales Statutory Framework: Languages, Literacy and Communication Area of Learning and Experience (statutory national framework)
- **f05**: Ontario Ministry of Education The Ontario Curriculum, Grades 1–8: Mathematics (2020 provincial statutory curriculum)
- **f06**: Northern Ireland CCEA Statutory Primary Curriculum (Foundation Stage and Key Stage 1 statutory curriculum)
- **f07**: UNESCO Institute for Statistics Global Proficiency Framework for Mathematics and Reading (intergovernmental minimum proficiency reference)
- **f08**: US Next Generation Science Standards (NGSS) K–2 Disciplinary Core Ideas (voluntary multi-state advisory framework)
- **f09**: US Common Core State Standards for English Language Arts and Literacy (voluntary multi-state model standards)
- **f10**: Birth to 5 Matters: Non-statutory Guidance for the Early Years Foundation Stage (Early Years Coalition sector guidance)
- **f11**: NCETM Primary Mastery Professional Development Materials: Number, Addition and Subtraction Spine (professional teaching guidance)
- **f12**: Australian Early Years Learning Framework Version 2.0 (EYLF, national early-childhood practice guidance)
- **f13**: The Montessori Foundation Scope and Sequence (Infants through Age 12, complete Montessori pedagogical curriculum)
- **f14**: Art of Problem Solving Beast Academy Levels 1–5 Curriculum Overview (published enrichment mathematics curriculum)
- **f15**: International Baccalaureate Primary Years Programme (IB PYP) Mathematics Scope and Sequence (independent international school programme)
- **f16**: San Francisco Waldorf School Curriculum by Subject (Grades 1–8 Steiner/Waldorf pedagogical curriculum)
- **f17**: Cambridge International Primary English Curriculum Framework (independent international published programme)
- **f18**: Singapore Math Dimensions Math PK–5 Publisher Curriculum Scope and Sequence (independent published mathematics curriculum)
- **f19**: OECD Programme for International Student Assessment (PISA) Mathematics Assessment and Analytical Framework (international test blueprint)
- **f20**: US National Assessment of Educational Progress (NAEP) Grade 4 Mathematics Assessment Framework (national sampling test blueprint)
- **f21**: Australia ACARA National Assessment Program – Literacy and Numeracy (NAPLAN) Year 3 Numeracy Test Specification
- **f22**: England STA Key Stage 1 Reading National Curriculum Test Framework (national test specification)
- **f23**: England STA Key Stage 2 English Grammar, Punctuation and Spelling Test Framework (national end-of-key-stage test blueprint)
- **f24**: Early Grade Reading Assessment (EGRA) Toolkit Core Subtask Specification (international oral reading screening instrument)
- **f25**: IXL Primary Maths Skill Plan Catalogue (interactive adaptive practice platform skill tree)
- **f26**: DoodleMaths Adaptive Practice Programme Unit Catalogue (interactive app exercise progression)
- **f27**: Reading Eggs Early Phonics Map and Lesson Catalogue (interactive literacy app lesson sequence)
- **f28**: Sumdog Primary Numeracy Game Skill Catalogue (interactive game-based maths skill list)
- **f29**: Century Tech Primary Science Micro-Lesson Nugget Catalogue (adaptive learning platform content tree)
- **f30**: Teach Your Monster to Read Phonics Level Catalogue (interactive phonics game level progression)
