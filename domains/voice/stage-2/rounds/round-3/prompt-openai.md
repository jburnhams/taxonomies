# Rater prompt: voice taxonomy, stage 2 (evaluation area), round 3

You are classifying 12 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the evaluation area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- in_area: `yes` if the item is about judging how close the output is (`evaluation`, defined below): listening tests, LLM judges, automatic metrics, held-out sets, splits, leakage, how a test is run and what a result may decide. `no` if another area fits better: a model or method that produces the voice is `generation` (even when its paper reports scores, unless the item's point is the scores' method); watermarks, privacy and licences are `governance`; a quality check on Jonathan's own takes before training is `preparation`. If `no`, still answer the other three with the closest values.
- component: the part of an evaluation that would have to change to change the item. What is judged (the items, held-out sets, splits, leakage, test cases, the real takes used as references): `test-material`. Whether a judge or metric can be trusted (agreement with people, biases, blind spots, calibration): `judge-quality`. How the judgement is asked for and reported (question wording, scale, pairing and order, ties, numbers of raters and items, statistics): `procedure`. What a result is allowed to decide (accept a take, compare checkpoints, choose a teacher, a milestone, the primary outcome, a reported claim): `use`. A bias found in a judge is `judge-quality`; a rule that corrects for it (show both orders) is `procedure`.
- judge: the judge whose verdict the item is about. Jonathan himself: `jonathan`. Other people: `listeners`. A language model or audio language model asked in words: `llm-judge`. A program or model that computes a score (including MOS predictors such as UTMOS, speaker verifiers, authorship embeddings used as scores): `automatic-metric`. Only if the item holds whoever judges (a held-out set or leakage rule, a statistics rule): `any-judge`.
- reference: what the output is compared with. Nothing, judged on its own (MOS, naturalness predictors, AI-text detectors, a classifier that only describes the output): `alone`. Another system's or checkpoint's output (A/B between systems, Elo, CMOS): `other-output`. Real human speech or writing, usually Jonathan's (speaker similarity to his take, the hidden reference, authorship against his messages, A/B against his real take, held-out real data): `real-reference`. What the output was asked to be (the requested style, an accent word list, an instruction, the words of the text): `request`. If the item names no comparison at all, `alone`.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,in_area,component,judge,reference,note
```

## The area

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers judging how close the output is to the real voice.
- **Scope**: Includes listening tests, pairwise judgements, automatic metrics and their calibration, LLM judges, held-out sets, splits and leakage, baselines and benchmarks. Excludes checks on Jonathan's own takes before training (`preparation`).
- **Aliases**: assessment, testing
- **Near miss**: A watermark on every generated clip: it is listed beside the diagnostics, but it protects against misuse, so it is `governance`.
- **Kind**: thing

## The questions and their values

- **in_area**: Is the item about the evaluation area? Values: `yes`, `no`
- **component**: Which part of an evaluation is it about? Values: `test-material`, `procedure`, `use`, `judge-quality`
- **judge**: Who or what gives the verdict? Values: `jonathan`, `automatic-metric`, `llm-judge`, `any-judge`, `listeners`
- **reference**: What is the output set against? Values: `real-reference`, `request`, `alone`, `other-output`

## Definitions of the values

### listener (`listeners`)

- **Definition**: A listener is a judge who is a person other than Jonathan, rating or comparing outputs.
- **Scope**: Includes crowd and expert listeners and readers, MOS and MUSHRA panels, and people who know him. Excludes Jonathan himself (`jonathan`).
- **Aliases**: raters, readers, human raters, crowd
- **Near miss**: Jonathan: also a person judging, but the one whose voice it is.
- **Kind**: role

### automatic metric (`automatic-metric`)

- **Definition**: An automatic metric is a score computed by a program or model from outputs, without a person judging.
- **Scope**: Includes WER and CER, speaker similarity, UTMOS, DNSMOS, LUAR, BLEU, BERTScore, MAUVE and AI-text detectors. Excludes LLM judges, which are asked a question in words (`llm-judge`).
- **Aliases**: metric, objective metric, automatic score
- **Near miss**: An LLM judge: also a model, but it answers a question in words.
- **Kind**: thing

### request (`request`)

- **Definition**: Request is a reference value for a judgement of an output against what it was asked to be.
- **Scope**: Includes identifying the requested style, the accent word list, instruction following, and WER against the text it was asked to say. Excludes his real take of the same text (`real-reference`).
- **Aliases**: requested target
- **Near miss**: Alone: a classifier's label that only describes the output is alone; checked against the requested style, it is request.
- **Kind**: property

### another output (`other-output`)

- **Definition**: Another output is a reference value for a judgement of an output against another system's or checkpoint's output.
- **Scope**: Includes A/B between systems, Elo, CMOS and pairwise LLM judging. Excludes A/B against his real take (`real-reference`).
- **Near miss**: Real reference: the primary test sets outputs against his own real take, which is a real reference even though it is pairwise.
- **Kind**: property

### LLM judge (`llm-judge`)

- **Definition**: An LLM judge is a role of a language model that is asked to rate or compare outputs.
- **Scope**: Includes pairwise and absolute judges, audio language models judging speech, judges given examples (TICL), and critics in refinement loops when their score is used. Excludes automatic metrics and the model that generated the output judging itself without a separate call.
- **Aliases**: LLM-as-a-judge, LLM rater, LLM evaluator, judge model
- **Near miss**: A critic in refinement: also an LLM rating output, but its job is to improve the draft, so it is part of `generation` unless its score is reported.
- **Kind**: role

### alone (`alone`)

- **Definition**: Alone is a reference value for a judgement of an output on its own, against nothing.
- **Scope**: Includes MOS and ACR, naturalness predictors, AI-text detectors and a classifier describing the output. Excludes a classifier checked against what was asked (`request`).
- **Aliases**: absolute, no reference
- **Near miss**: Other output: CMOS and A/B compare two outputs; MOS rates one alone.
- **Kind**: property

### test material (`test-material`)

- **Definition**: Test material is a part of an evaluation that is what gets judged: the items, references and splits.
- **Scope**: Includes held-out sets, splits by session and text, leakage rules, test cases, sentence lists and the real takes used as references. Excludes who judges them (`judge-quality`).
- **Near miss**: Procedure: how many items each judge sees is `procedure`; which items they are is test material.
- **Kind**: thing

### use (`use`)

- **Definition**: A use is a part of an evaluation that is what a result is allowed to decide.
- **Scope**: Includes accepting a take, comparing checkpoints, choosing a teacher, a milestone, the primary outcome, and what may be reported as a claim. Excludes whether the judge is good enough (`judge-quality`).
- **Near miss**: Judge quality: "rank systems well, single clips badly" is judge quality; "never accept a take on it" is use.
- **Kind**: role

### Jonathan (`jonathan`)

- **Definition**: Jonathan is a judge who is the person whose voice it is.
- **Scope**: Includes the primary test, his accent word list, "sounds like me", "would you rather send?" and his sense of ownership. Excludes other people who know him (`listeners`).
- **Aliases**: him, the speaker, the author
- **Near miss**: Listeners: also people, but not him; the coverage audit says no source compares the two.
- **Kind**: role

### judge quality (`judge-quality`)

- **Definition**: Judge quality is a part of an evaluation that is whether a judge or metric can be trusted.
- **Scope**: Includes agreement with people at system and clip level, biases, blind spots, and calibration on his data. Excludes how a trusted judge is asked (`procedure`).
- **Near miss**: Use: whether a trusted judge may accept a take is `use`; whether it can be trusted is judge quality.
- **Kind**: property

### procedure (`procedure`)

- **Definition**: A procedure is a part of an evaluation that is how a judgement is asked for and reported.
- **Scope**: Includes the question's wording, the scale, pairing and display order, ties, the number of raters and items, and the statistics reported. Excludes which items are judged (`test-material`).
- **Near miss**: Judge quality: a bias found in a judge is judge quality; a rule that corrects for it (both orders) is procedure.
- **Kind**: thing

### real reference (`real-reference`)

- **Definition**: Real reference is a reference value for a judgement of an output against real human speech or writing.
- **Scope**: Includes speaker similarity to his real take, the hidden reference in MUSHRA, authorship against his corpus, held-out real data, and another author's real text when a metric's method is the point. Excludes what was asked for (`request`).
- **Aliases**: reference-based
- **Near miss**: Request: a word list he chose is what was asked; his recording of it is the real reference.
- **Kind**: property

### any judge (`any-judge`)

- **Definition**: Any judge is a judge value for an item that holds whoever judges.
- **Scope**: Includes held-out set and leakage rules, statistics rules and test-case design that apply to every judge. Excludes an item about one judge's bias.
- **Near miss**: Whole voice: the trait value for an item that names no part; any judge is for an item that names no judge.
- **Kind**: role

## Items

```csv
id,item,from
ep01,"[Experiments / Written] W5: Panza-style fine-tune vs P4, with and without retrieval, per medium. Decides by: pairwise on the sealed set; privacy audit pass.",voice-design/experiments.md
ep02,"[Experiments / Spoken] S1 (agenda 1): Does coaching help him sound expressive without sounding acted? Arms: plain text, label, scenario card, Azure coaching demo before, Azure coaching demo after first take; randomised within style, same sentences across arms. Decides by: blind forced-choice style identification + ""real or acted?"" (unbiased hit rate), by him and 2–3 listeners; F0 spread vs his unscripted reference.",voice-design/experiments.md
ep03,"[Experiments / Spoken] S2 (agenda 2): Which teacher reproduces his voice, accent and styles? Arms: VoxCPM2, Qwen3-TTS Base and FT, IndexTTS2, CosyVoice FT; Step-Audio-EditX as editor on the winner; Chatterbox frozen baseline; instruction-following measured before and after fine-tuning; OpenVoice control; same 5–10 min input. Decides by: his blind pairwise choice vs real take per style; accent word list; calibrated similarity; WER read with rate.",voice-design/experiments.md
ep04,"[Experiments / Spoken] S5 (agenda 4): How much synthetic data, and does it wash out his style? Arms: 0, 1, 5, 10, 20 h synthetic; with/without final real-only fine-tune. Decides by: pairwise vs real take; style identification; pitch/rate variance vs real.",voice-design/experiments.md
ep05,"[Written design / Decisions] W-D10: Evaluation primary = Jonathan's blind pairwise choice (""which would you rather send?"", ""which sounds like you?""), both orders, real replies mixed in; automatic metrics calibrated on his ceiling and floor; LLM judges pairwise, both orders, a different model family, never shown the profile.",voice-design/written.md
ep06,[Experiments / Spoken] Common rules: held-out set frozen first; both display orders; question wording written in the experiment; ties allowed; no result inspected before the confirmatory set is fixed.,voice-design/experiments.md
ep07,"[Experiments / Spoken] S9: Can an audio LLM judge stand in for him when comparing checkpoints? Arms: Gemini, GPT-4o audio, a distilled local judge; pairwise, both orders, loudness-normalised. Decides by: agreement with his choices on a frozen 50-sentence judging set, per trait (identity, style, naturalness).",voice-design/experiments.md
ep08,[Experiments / Spoken] S3 (agenda 3): How many minutes per kind of data? Arms: student trained at 5 / 10 / 20 / 40 min of neutral; 1 / 3 / 5 min per style. Decides by: pairwise preference vs previous step; held-out style identification.,voice-design/experiments.md
ep09,"[Spoken design / Decisions] D13: Audio LLM judges only compare systems or checkpoints, after S9 validates them on his choices; never accept or reject a take.",voice-design/spoken.md
ep10,"[Experiments / Spoken] S7: Which automatic checks track his judgement? Arms: WER, two verifiers, DNSMOS, UTMOS, emotion2vec, eGeMAPS distance. Decides by: rank correlation with his pairwise choices across S2/S6 outputs.",voice-design/experiments.md
ep11,"[Experiments / Written] W1: Random vs situation-matched vs topic-matched examples. Decides by: his pairwise ""which sounds like you?"" on 48 dev tasks.",voice-design/experiments.md
ep12,[Spoken design / Decisions] D10: Evaluation primary = his blind pairwise choice against his real held-out take; MUSHRA-style milestone test with a few listeners who know him; fixed wording; accent word list.,voice-design/spoken.md
```
