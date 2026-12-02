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

- **f01**: England National Curriculum in England: Mathematics programmes of study (Key Stages 1 and 2, statutory DfE 2013)
- **f02**: Singapore Ministry of Education Primary Mathematics Syllabus (P1–P6, 2021 national syllabus)
- **f03**: Australian Curriculum Version 9.0: English (Foundation to Year 6, ACARA national curriculum)
- **f04**: England Statutory Framework for the Early Years Foundation Stage (EYFS, DfE statutory framework)
- **f05**: Japan MEXT Course of Study for Elementary School Mathematics (national statutory course of study)
- **f06**: DfE Mathematics Guidance: Key Stages 1 and 2 Ready-to-Progress Criteria (non-statutory official guidance)
- **f07**: Education Scotland Curriculum for Excellence Benchmarks: Literacy and English (non-statutory national benchmarks)
- **f08**: UNESCO Institute for Statistics Global Proficiency Framework for Mathematics and Reading (intergovernmental minimum proficiency reference)
- **f09**: US Next Generation Science Standards (NGSS) K–2 Disciplinary Core Ideas (voluntary multi-state framework)
- **f10**: NCETM Primary Mastery Professional Development Materials: Number, Addition and Subtraction Spine (professional guidance)
- **f11**: The Montessori Foundation Scope and Sequence (Infants through Age 12, complete Montessori pedagogical curriculum)
- **f12**: Art of Problem Solving Beast Academy Levels 1–5 Curriculum Overview (published enrichment mathematics curriculum)
- **f13**: International Baccalaureate Primary Years Programme (IB PYP) Mathematics Scope and Sequence (independent international school programme)
- **f14**: San Francisco Waldorf School Curriculum by Subject (Grades 1–8 Steiner/Waldorf pedagogical curriculum)
- **f15**: Cambridge International Primary English Curriculum Framework (independent international published programme)
- **f16**: IEA Trends in International Mathematics and Science Study (TIMSS 2023) Grade 4 Assessment Frameworks
- **f17**: IEA Progress in International Reading Literacy Study (PIRLS 2026) Grade 4 Assessment Framework
- **f18**: England Standards and Testing Agency (STA) Phonics Screening Check Assessment Framework (Year 1 statutory check specification)
- **f19**: England STA Multiplication Tables Check (MTC) Assessment Framework (Year 4 national check blueprint)
- **f20**: England STA Key Stage 2 Mathematics Test Framework (national end-of-key-stage SATs specification)
- **f21**: Flashtap Early Maths TOML Pack Catalogue (13 interactive app skill packs for early learners)
- **f22**: Oak National Academy Primary Science Lesson Sequence Catalogue (online interactive lesson and quiz units)
- **f23**: Khan Academy Kids Early Reading & Counting App Activity Map (mobile learning app content tree)
- **f24**: Duolingo Math Elementary Course Unit List (interactive app skill-tree catalogue)
- **f25**: Flashtap Literacy Phonics Pack (interactive decoding and grapheme-matching app pack)
- **f26**: Wales Curriculum for Wales Statutory Framework: Mathematics and Numeracy Area of Learning and Experience (statutory national framework)
- **f27**: England DfE Development Matters: Non-statutory Curriculum Guidance for the Early Years Foundation Stage (official advisory guidance)
- **f28**: Singapore Math Dimensions Math PK–5 Publisher Curriculum Scope and Sequence (independent published mathematics curriculum)
- **f29**: OECD Programme for International Student Assessment (PISA) Mathematics Assessment and Analytical Framework (international test blueprint)
- **f30**: IXL Primary Maths Skill Plan Catalogue (interactive adaptive practice platform skill tree)
