# Voice taxonomy: glossary

**In one line**: one entry per concept in the voice-research repo, with the word to use,
the other words people use for it, a definition, an example and a near miss.

**In plain words**: when you write in voice-research, use the heading word of the entry.
If you reach for one of its aliases, it points you here. Everything here is `candidate`
until stage 1 passes its rounds (spec G3).

**Status**: stage 1 in use from 2026-11-27, after round 1 and the name test passed
([`scope.md`](./scope.md)). 15 values of facet set A (chosen by Jonathan 2026-11-27,
[`facets.md`](./facets.md)) and 51 kernel terms, plus 18 `candidate` values of the stage 2 and 3 facets (set A,
chosen 2026-11-28; `llm-judge`, `automatic-metric`, `real-data` and `synthetic-data` also serve as values), and 25 `candidate` stage 2 and 3 terms (`speaker-verifier` added 2026-11-29 from a request). 58 are `approved` (`style` after round 2; `llm-judge` went back to `candidate` in the stage-2 revision pass). The kernel's other `candidate` entries:
`demonstration` "coaching demo" and `whole-voice` failed or changed in round 2 (`coaching` was merged into `style-instruction` on 2026-11-29), and
`assisted-message`, `preference-data`, `reward` and `style-instruction` ("delivery direction") were added on 2026-11-28
from the research update at voice-research `5af9937`, and `parallel-set` and `intensity-ladder` on 2026-11-29 from requests; all wait for the next round. Four who-is-speaking terms (`diarisation`, `speaker-identification`, `enrolment`, `active-speaker-detection`) were added as `candidate` on 2026-12-01 from requests. Field rules:
[`design/spec.md` §4](../../design/spec.md#4-glossarymd). Counts:
[`harvest.md`](./harvest.md). Examples link to voice-research (private) at `d02cddc`, or `5af9937` for entries added 2026-11-28.
Links to `prompts` terms are in [`map.md`](./map.md).

## Label choices for Jonathan's veto (J8)

1. **"prompt" gets no entry**: it names three concepts here (harvest homonym 1). The text
   he reads is a **`recording-prompt`**, the audio a cloning model copies is a
   **`reference-clip`**, and the text sent to a language model uses the `prompts`
   context's word (see `map.md`; a clarify request is filed there, because `prompts` has
   "prompt" only as an alias of `context-window`, which is defined as a limit).
2. **`take`** for one of Jonathan's recordings (the repo's own word, 266 uses), rather
   than "recording" (also the act and the archive) or "utterance" (the corpora's word for
   anyone's speech).
3. **`style`** for a named way of delivering (cheerful, whispering); its "whole manner of
   one author" sense goes to the trait value `identity` when the question is who wrote it.
   `emotion` and `stance` are narrower in use but kept as separate entries, not broader
   links, because the W3C vocabularies name emotions and not stances.
4. **`language model`** rather than "model" or "LLM": here "model" alone could be a TTS
   model, a verifier or an LLM. `closeMatch` to `prompts:language-model` (labelled "model"
   there), whose definition ("that a harness calls") is narrower than the use here.
5. **`LLM judge`** rather than `prompts`' "second model": in voice-research only a language
   model in this role is ever meant, and the repo says "judge" 264 times. Mapped
   `broadMatch prompts:second-model`.
6. **`eval`** and **`benchmark`** reuse the `prompts` labels and definitions (`exactMatch`),
   with "agent or model" cut to "model".
7. **`recording session`**, not "session", so as not to collide with `prompts:session`;
   "transcript" (the words of a take) gets no entry in stage 1 and is mapped as a
   different concept to `prompts:transcript`.
8. **`identity embedding`** for speaker and authorship embeddings together (the repo has
   no word for both), so the trait split (identity vs expression) is visible in the
   names: `style embedding` beside it.
9. **`whole voice`** as the fifth trait value, for items that name no one part (a licence,
   a runtime size). It is not a catch-all of the "other" kind: it is used only when no
   part is named.
10. **`operations`** is flagged by T3 as a possible plural; a mass noun, as in `prompts`.
11. **`coaching`** was merged into `style-instruction`, relabelled "delivery direction",
   on 2026-11-29 (Jonathan): readers took "coaching" as feedback on a take, and the only
   difference from a style instruction was who receives it, which `area` already sorts.
12. **British spellings** (Jonathan, 2026-12-02): **"diarisation"** and **"enrolment"**,
   like the glossary's other spellings (memorisation). "diarization", the field's and
   voice-research's spelling so far (diariz- 280 against diaris- 7), and "enrollment" are
   aliases, so lookup on them finds the term; product names (DiariZen, Nemotron 3
   Diarization) and the strata-models role `diarize` keep their spelling.

## Area values (`area`)

### elicitation (`elicitation`)

- **Definition**: Elicitation is an area of the work that covers what Jonathan is asked to record or write, and how he is asked.
- **Scope**: Includes recording prompts and scripts, coverage of sounds and styles, delivery directions and coaching demos, recording sessions and their order, and choosing what to record next (active learning). Excludes what is done with a take once recorded (`preparation`).
- **Aliases**: recording design, script design, data collection
- **Example**: [spoken-elicitation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-elicitation.md), script design and emotion elicitation.
- **Near miss**: A held-out intelligibility list such as the Harvard sentences: he reads it, but it is chosen to test the output, so it is `evaluation` when the point is the test.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: elicit- 45 / 22; script 50; coverage 96; coach- 39; agenda areas B, C, E
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### preparation (`preparation`)

- **Definition**: Preparation is an area of the work that covers turning raw takes and messages into training data.
- **Scope**: Includes transcripts, forced alignment, checks on each take (noise, clipping, wrong words), observed-style labels, cleaning and deduplication of messages, and what is kept out of the training pool. Excludes splitting off a held-out set (`evaluation`) and how a style is encoded as model input (`representation`).
- **Aliases**: dataset QA, data processing, annotation
- **Example**: [spoken-dataset-qa.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-dataset-qa.md), checking each take.
- **Near miss**: A quality score such as DNSMOS: it is `preparation` when it filters takes before training, and `evaluation` when it scores a model's output.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: align- 191 / 55; transcript 75; dataset 183; agenda area H
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### representation (`representation`)

- **Definition**: Representation is an area of the work that covers how a voice or a style is written down or encoded.
- **Scope**: Includes markup (SSML, EmotionML), emotion and stance vocabularies, style labels and tags, pronunciation lexicons, style and speaker embeddings, reference clips used as model inputs, and written style profiles. Excludes the model that reads them (`generation`).
- **Aliases**: style representation, style control
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), markup, vocabularies, labels and model inputs.
- **Near miss**: A teacher that takes a separate emotion reference: the model is `generation`; the separate input is `representation` when the item is about the input.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: markup 123; EmotionML 97; embedding 204; label 216; agenda areas A, D
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### generation (`generation`)

- **Definition**: Generation is an area of the work that covers the models and methods that produce speech or text in the voice.
- **Scope**: Includes teachers and students, voice cloning, fine-tuning and adapters, synthetic data and voice conversion, vocoders, and for the written voice prompting with examples, retrieval, refinement and preference training. Excludes how inputs are encoded (`representation`) and judging the result (`evaluation`).
- **Aliases**: synthesis, training, modelling
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), choosing a teacher.
- **Near miss**: A rule never to put teacher audio in the held-out set: it is about synthetic data, but its job is to protect the test, so it is `evaluation`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: teacher 223; student 206; fine-tun- 329; synthetic 178; TTS 649; agenda areas F, G
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### evaluation (`evaluation`)

- **Definition**: Evaluation is an area of the work that covers judging how close the output is to the real voice.
- **Scope**: Includes listening tests, pairwise judgements, automatic metrics and their calibration, LLM judges, held-out sets, splits and leakage, baselines and benchmarks. Excludes checks on Jonathan's own takes before training (`preparation`).
- **Aliases**: assessment, testing
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-evaluation.md), evaluating the spoken voice.
- **Near miss**: A watermark on every generated clip: it is listed beside the diagnostics, but it protects against misuse, so it is `governance`.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: eval- 340 / 122; MOS 189; WER 247; metric 151; agenda area I
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### operations (`operations`)

- **Definition**: Operations is an area of the work that covers running, rebuilding and paying for the voice models.
- **Scope**: Includes model and package size, speed and real-time factor, the runtime (CPU, browser, ONNX), quantisation, GPU hours and cost, manifests, versions and reproducibility. Excludes the choice of architecture for quality (`generation`).
- **Aliases**: deployment, cost, reproducibility
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-student.md), what model runs locally.
- **Near miss**: A student's parameter count quoted to compare quality: it is `generation` when the point is what the model can learn, `operations` when the point is whether it fits.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: real-time 30 / 18; ONNX 25; quanti- 20; agenda areas G (deployment), K
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### governance (`governance`)

- **Definition**: Governance is an area of the work that covers the rights to the voice data and models and their protection from misuse.
- **Scope**: Includes privacy of the archive, memorisation and leakage of personal details by a trained model, consent, licences of teachers, corpora and providers, watermarks and provenance. Excludes leakage of test data into training (`evaluation`).
- **Aliases**: privacy, safety, data governance
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), §5, privacy when training on a private archive.
- **Near miss**: A licence that forbids training on a teacher's outputs: it decides which teacher is usable, but it is a right, so it is `governance` even inside a teacher comparison.
- **Kind**: thing
- **Facet**: `area`
- **Status**: approved
- **Warrant**: licence 265 / 140; privacy 87; watermark 42; consent 10; agenda area J
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

## Modality values (`modality`)

### spoken (`spoken`)

- **Definition**: Spoken is a modality value for items about Jonathan's voice as speech.
- **Scope**: Includes recordings, text-to-speech, voice cloning, markup for speech, listening tests and speech metrics.
- **Aliases**: speech, spoken voice, audio
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), teachers for the spoken voice.
- **Near miss**: An LLM writing the recording prompts: the LLM writes text, but the item is about what he reads aloud, so it is `spoken`.
- **Kind**: thing
- **Facet**: `modality`
- **Status**: approved
- **Warrant**: spoken-*.md (9 topic docs); speaker 822; TTS 649
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### written (`written`)

- **Definition**: Written is a modality value for items about Jonathan's voice as writing.
- **Scope**: Includes his messages and emails, writing style, authorship, text generation with language models and text metrics.
- **Aliases**: text, writing, written voice
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), generating text in one person's voice.
- **Near miss**: A paper on LLM judges of writing style: it is about text, so `written`, unless the item says the same bias holds for audio.
- **Kind**: thing
- **Facet**: `modality`
- **Status**: approved
- **Warrant**: written-*.md (3 topic docs); author 535; message 130
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### both (`both`)

- **Definition**: Both is a modality value for items that apply to the spoken and the written voice alike, as written.
- **Scope**: Includes rules on held-out data and leakage, privacy and consent rules, judge biases and preference methods that the item applies to both, and the agendas' shared protocol. An item from a spoken or written doc is that doc's voice unless it says it holds for both.
- **Aliases**: shared, cross-modal
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/data-collection.md), what to record and keep now.
- **Near miss**: A finding about LLM judges in a written-voice doc: judges exist for audio too, but the item is about text, so it is `written`.
- **Kind**: thing
- **Facet**: `modality`
- **Status**: approved
- **Warrant**: voice-design/ docs and the agendas' shared sections
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

## Trait values (`trait`)

### identity (`identity`)

- **Definition**: Identity is a trait of a voice that makes it sound or read as one particular person.
- **Scope**: Includes timbre, accent, overall pitch range, idiolect and habits that stay when he changes style, speaker similarity, speaker verification and authorship. Excludes what changes with the style or the audience (`expression`).
- **Aliases**: speaker identity, authorship, sounds like me, timbre
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-evaluation.md), "sounds like me" as the outcome.
- **Near miss**: His pitch when sarcastic: pitch is his, but the value that changes with the style is `expression`; his pitch range across all takes is `identity`.
- **Kind**: property
- **Facet**: `trait`
- **Status**: approved
- **Warrant**: identity 77; speaker similarity 190; authorship 117; accent 177; timbre 36
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### expression (`expression`)

- **Definition**: Expression is a trait of a voice that is how something is said or written in one situation.
- **Scope**: Includes emotion, style, stance, vocal events, prosody that varies by style, register and tone towards an audience, and style transfer. Excludes what stays the same across styles (`identity`).
- **Aliases**: delivery, register, tone, expressiveness
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), representing and controlling style.
- **Near miss**: A style embedding used to verify authorship: it is called "style", but the question it answers is who wrote it, so `identity`.
- **Kind**: property
- **Facet**: `trait`
- **Status**: approved
- **Warrant**: style 1,231; emotion 447; expressi- 228; prosod- 144; stance 110
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### content (`content`)

- **Definition**: Content is a trait of a voice that is what is said: the words and their meaning.
- **Scope**: Includes the words spoken or written, pronunciation and lexicons, intelligibility and WER, phonetic coverage, and whether a draft keeps the facts of its brief. Excludes accent, which is how he pronounces (`identity`).
- **Aliases**: content fidelity, intelligibility, pronunciation
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-evaluation.md), content fidelity.
- **Near miss**: A British word list (BATH/TRAP, T-glottalling): it tests words, but the point is how he says them, so `identity`.
- **Kind**: property
- **Facet**: `trait`
- **Status**: approved
- **Warrant**: WER 247; content fidelity / meaning 20; diphone 63; intelligib- 23
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### naturalness (`naturalness`)

- **Definition**: Naturalness is a trait of a voice that is whether it sounds or reads as made by a person, apart from which person.
- **Scope**: Includes artefacts, noise and clipping, over-smoothing, fluency, MOS for naturalness or quality, and AI-text detection. Excludes whether it is his (`identity`).
- **Aliases**: quality, audio quality, fluency
- **Example**: [spoken-dataset-qa.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-dataset-qa.md), quality checks.
- **Near miss**: A listening test asking "which sounds more like you?": a person judges, but the question is whose voice, so `identity`.
- **Kind**: property
- **Facet**: `trait`
- **Status**: approved
- **Warrant**: natural- 162 / 65; MOS 189
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### whole voice (`whole-voice`)

- **Definition**: Whole voice is a trait value for items about the voice as a whole, with no one part of it named.
- **Scope**: Includes licences and rights for a cloning model, runtime size and speed, privacy rules for the whole archive, and surveys that cover every part. Use it only when the item names no part and measures, changes or stores no quality of the output. An item that names a part only through a metric or a model still names it: WER and ROUGE are `content`, speaker similarity and a cloning model's voice input are `identity`, a judge recognising whose text it is is `identity`. Stored features (pitch, energy, durations) take the trait they are kept for, `expression` when the item does not say.
- **Aliases**: overall, all traits
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-student.md), tiny-voca's size and runtime.
- **Near miss**: A judge's length or position bias: it skews whatever the judge scores and names no part, so `whole-voice`; a judge recognising its own text is about whose text it is, so `identity`. A model release that clones from reference audio: it names no trait in words, but cloning a voice is `identity`. A small model's speed and size: `whole-voice`, since no quality of the output is named.
- **Kind**: property
- **Facet**: `trait`
- **Status**: candidate
- **Warrant**: voice 1,000+ (every doc); voice clon- 127
- **History**: 2026-11-27 added. 2026-11-27 redefine: scope says a part named through a metric or model counts as named; 6 of 8 round-1 `trait` disagreements involved this value. 2026-11-28 redefine: near miss for judge biases (round-2 splits `h07`, `h13`); both name-test readers read the label right, stays candidate for one more round.

## Evaluation facet values (stage 2, `candidate`)

Set A of [`facets.md`](./facets.md#stage-2-evaluation-area). `llm-judge` and `automatic-metric` are also `judge` values.

### test material (`test-material`)

- **Definition**: Test material is a part of an evaluation that is what gets judged: the items, references and splits.
- **Scope**: Includes held-out sets, splits by session and text, leakage rules, test cases, sentence lists and the real takes used as references. Excludes who judges them (`judge-quality`).
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude: held-out real takes chosen before training.
- **Near miss**: Procedure: how many items each judge sees is `procedure`; which items they are is test material.
- **Kind**: thing
- **Facet**: `component`
- **Status**: candidate
- **Warrant**: held-out 135 / 86; test cases or sets 61 / 35; split 121 / 57
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### judge quality (`judge-quality`)

- **Definition**: Judge quality is a part of an evaluation that is whether a judge or metric can be trusted.
- **Scope**: Includes agreement with people at system and clip level, biases, blind spots, and calibration on his data. Excludes how a trusted judge is asked (`procedure`).
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), audio LLM judges: rank systems well, single clips badly.
- **Near miss**: Use: whether a trusted judge may accept a take is `use`; whether it can be trusted is judge quality.
- **Kind**: property
- **Facet**: `component`
- **Status**: candidate
- **Warrant**: agreement or correlation 224 / 66; bias 83 / 31; calibrat- 67 / 35
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### procedure (`procedure`)

- **Definition**: A procedure is a part of an evaluation that is how a judgement is asked for and reported.
- **Scope**: Includes the question's wording, the scale, pairing and display order, ties, the number of raters and items, and the statistics reported. Excludes which items are judged (`test-material`).
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), Evidence: wording and scale move MOS.
- **Near miss**: Judge quality: a bias found in a judge is judge quality; a rule that corrects for it (both orders) is procedure.
- **Kind**: thing
- **Facet**: `component`
- **Status**: candidate
- **Warrant**: significance or statistics 113 / 61; both orders or display order 35 / 15
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### use (`use`)

- **Definition**: A use is a part of an evaluation that is what a result is allowed to decide.
- **Scope**: Includes accepting a take, comparing checkpoints, choosing a teacher, a milestone, the primary outcome, and what may be reported as a claim. Excludes whether the judge is good enough (`judge-quality`).
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude: the primary test and milestone tests.
- **Near miss**: Judge quality: "rank systems well, single clips badly" is judge quality; "never accept a take on it" is use.
- **Kind**: role
- **Facet**: `component`
- **Status**: candidate
- **Warrant**: primary outcome or test 3 / 3; milestone 2 / 2; checkpoint; accept
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### Jonathan (`jonathan`)

- **Definition**: Jonathan is a judge who is the person whose voice it is.
- **Scope**: Includes the primary test, his accent word list, "sounds like me", "would you rather send?" and his sense of ownership. Excludes other people who know him (`listeners`).
- **Aliases**: him, the speaker, the author
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/written-evaluation.md), What we conclude: his blind pairwise choice is the primary outcome.
- **Near miss**: Listeners: also people, but not him; the coverage audit says no source compares the two.
- **Kind**: role
- **Facet**: `judge`
- **Status**: candidate
- **Warrant**: sounds like me or you 29 / 15; ownership
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### listener (`listeners`)

- **Definition**: A listener is a judge who is a person other than Jonathan, rating or comparing outputs.
- **Scope**: Includes crowd and expert listeners and readers, MOS and MUSHRA panels, and people who know him. Excludes Jonathan himself (`jonathan`).
- **Aliases**: raters, readers, human raters, crowd
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), Evidence: wording and scale move MOS.
- **Near miss**: Jonathan: also a person judging, but the one whose voice it is.
- **Kind**: role
- **Facet**: `judge`
- **Status**: candidate
- **Warrant**: listener 240 / 80; rater 80 / 48
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### any judge (`any-judge`)

- **Definition**: Any judge is a judge value for an item that holds whoever judges.
- **Scope**: Includes held-out set and leakage rules, statistics rules and test-case design that apply to every judge. Excludes an item about one judge's bias.
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude: held-out real takes chosen by text and session.
- **Near miss**: Whole voice: the trait value for an item that names no part; any judge is for an item that names no judge.
- **Kind**: role
- **Facet**: `judge`
- **Status**: candidate
- **Warrant**: held-out 135 / 86 (rules that name no judge)
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### alone (`alone`)

- **Definition**: Alone is a reference value for a judgement of an output on its own, against nothing.
- **Scope**: Includes MOS and ACR, naturalness predictors, AI-text detectors and a classifier describing the output. Excludes a classifier checked against what was asked (`request`).
- **Aliases**: absolute, no reference
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), Evidence: UTMOS scored flattened clones above real accented speech.
- **Near miss**: Other output: CMOS and A/B compare two outputs; MOS rates one alone.
- **Kind**: property
- **Facet**: `reference`
- **Status**: candidate
- **Warrant**: MOS 270 / 62; UTMOS or DNSMOS 246 / 41
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### another output (`other-output`)

- **Definition**: Another output is a reference value for a judgement of an output against another system's or checkpoint's output.
- **Scope**: Includes A/B between systems, Elo, CMOS and pairwise LLM judging. Excludes A/B against his real take (`real-reference`).
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), audio LLM judges: pairwise judges rank systems.
- **Near miss**: Real reference: the primary test sets outputs against his own real take, which is a real reference even though it is pairwise.
- **Kind**: property
- **Facet**: `reference`
- **Status**: candidate
- **Warrant**: pairwise or A/B 196 / 73; Elo 29 / 10
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### real reference (`real-reference`)

- **Definition**: Real reference is a reference value for a judgement of an output against real human speech or writing.
- **Scope**: Includes speaker similarity to his real take, the hidden reference in MUSHRA, authorship against his corpus, held-out real data, and another author's real text when a metric's method is the point. Excludes what was asked for (`request`).
- **Aliases**: reference-based
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude: the primary test against his own real take.
- **Near miss**: Request: a word list he chose is what was asked; his recording of it is the real reference.
- **Kind**: property
- **Facet**: `reference`
- **Status**: candidate
- **Warrant**: real take 72 / 48; speaker similarity 249 / 67; authorship 220 / 42
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

### request (`request`)

- **Definition**: Request is a reference value for a judgement of an output against what it was asked to be.
- **Scope**: Includes identifying the requested style, the accent word list, instruction following, and WER against the text it was asked to say. Excludes his real take of the same text (`real-reference`).
- **Aliases**: requested target
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), Evidence: forced-choice emotion identification with unbiased hit rates.
- **Near miss**: Alone: a classifier's label that only describes the output is alone; checked against the requested style, it is request.
- **Kind**: property
- **Facet**: `reference`
- **Status**: candidate
- **Warrant**: identification or hit rate 20 / 9; instruction following 20 / 6; WER 592 / 127
- **History**: 2026-11-28 added (candidate), stage 2 set A value, before Jonathan chooses the set; redone if he picks another.

## Generation facet values (stage 3, `candidate`)

Set A of [`facets.md`](./facets.md#stage-3-generation-area). `real-data` and `synthetic-data` are also `origin` values.

### input (`input`)

- **Definition**: Input is a method value for making output more his by changing what the model is given at run time, with no training.
- **Scope**: Includes reference clips and zero-shot cloning, style instructions, few-shot examples, retrieval, style profiles, refinement and inference-time search. Excludes anything that changes weights (`weights`, `preference`).
- **Aliases**: prompting, conditioning, in-context
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-teachers.md), the bake-off: each teacher zero-shot and lightly fine-tuned.
- **Near miss**: Weights: the same teacher fine-tuned on 20-30 minutes is weights; given only a reference clip, it is input.
- **Kind**: happening
- **Facet**: `method`
- **Status**: candidate
- **Warrant**: zero-shot 185 / 57; few-shot or examples 346 / 98; retrieval 184 / 32
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.

### weight training (`weights`)

- **Definition**: Weight training is a method value for making output more his by training a model on target outputs.
- **Scope**: Includes fine-tuning, adapters and LoRA, partial fine-tuning, training from scratch and distillation into a student. Excludes training on choices or scores (`preference`, preference training).
- **Aliases**: training on targets
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-student.md), reproduce tiny-voca on his speech plus teacher data.
- **Near miss**: Preference: DPO also changes weights, but from pairs of choices, not targets.
- **Kind**: happening
- **Facet**: `method`
- **Status**: candidate
- **Warrant**: fine-tun- 458 / 105; LoRA or adapters 238 / 38
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.

### preference training (`preference`)

- **Definition**: Preference training is a method value for making output more his by training a model on choices or scores.
- **Scope**: Includes DPO and listwise optimisation on preference data, RL with a reward, RLAIF, and learning from his edits. Excludes choices used only to judge (`evaluation`).
- **Aliases**: preference, post-training
- **Example**: [papers/no-verifiable-reward-prosody/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/no-verifiable-reward-prosody/README.md), DPO on 200 pairs per round.
- **Near miss**: Weights: training on his takes as targets; preference training says which of two outputs is better.
- **Kind**: happening
- **Facet**: `method`
- **Status**: candidate
- **Warrant**: preference 232 / 52; DPO, GRPO, RL 167 / 33; reward 111 / 35
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another. 2026-11-30 rename from "preference" (J35 label audit; paired name test, `design/label-audit-name-test/results.md`: 6 of 6 against 4 of 6); old label kept as an alias.

### data (`data`)

- **Definition**: Data is a method value for making output more his by making or mixing what the model is trained on.
- **Scope**: Includes synthetic data, augmentation, voice conversion, the real-to-synthetic ratio, model collapse and what is kept out of the training pool. Excludes checks on each take (`preparation`).
- **Aliases**: training data
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), ratio and recipe.
- **Near miss**: Preparation: cleaning and labelling his takes is preparation; making new training audio from them is data.
- **Kind**: happening
- **Facet**: `method`
- **Status**: candidate
- **Warrant**: synthetic 197 / 73; augment- 75 / 30; ratio 60 / 37
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.

### architecture (`architecture`)

- **Definition**: Architecture is a method value for making output more his by changing the model's design.
- **Scope**: Includes vocoders, codecs and speech tokens, speaker encoders, style inputs, and model size. Excludes training the same design further (`weights`).
- **Aliases**: model design
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-student.md), Evidence: explicit prosody helps.
- **Near miss**: Operations: model size for speed or cost is operations; size or a style input chosen to sound more like him is architecture.
- **Kind**: thing
- **Facet**: `method`
- **Status**: candidate
- **Warrant**: vocoder or codec 121 / 46; speaker encoder or embedding 60 / 33
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.

### others' data (`others-data`)

- **Definition**: Others' data is an origin value for speech or text from people other than Jonathan.
- **Scope**: Includes pretraining corpora when they are the item's point, other speakers' expressive speech, other authors' style data, one other speaker's corpus used to learn a style, others' speech with machine-written captions, and generic preference data or rewards. Excludes their speech converted into his timbre (`synthetic-data`), and a model or architecture only tested on others' corpora that would be given or trained on his data here (`real-data`).
- **Aliases**: other speakers' data, corpora
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), cross-speaker style transfer.
- **Near miss**: Real data: a zero-shot model benchmarked on other speakers copies his reference clip when used here, so real data; others' data is what the method itself learns from.
- **Kind**: thing
- **Facet**: `origin`
- **Status**: candidate
- **Warrant**: corpus 164 / 65 (stage 1); dataset 183 / 80
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.

### mixed data (`mixed-data`)

- **Definition**: Mixed data is an origin value for an item about combining real, synthetic and others' data.
- **Scope**: Includes the real-to-synthetic ratio, mixed training, keeping some real data to stop model collapse, real plus teacher data for a student, and how much of a fixed total comes from the target speaker. Excludes an item that uses one kind only, and model outputs used only as the losing side of a preference pair (`real-data`).
- **Aliases**: mixed training
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), model collapse: keep 10% real.
- **Near miss**: Both: the modality value for an item that applies to both voices; mixed data is about data from several sources at once.
- **Kind**: thing
- **Facet**: `origin`
- **Status**: candidate
- **Warrant**: ratio 60 / 37; mixed 55 / 36; model collapse 20 / 11
- **History**: 2026-11-28 added (candidate), stage 3 set A value, before Jonathan chooses the set; redone if he picks another.


## Evaluation terms (stage 2, `candidate`)

### primary test (`primary-test`)

- **Definition**: A primary test is a pairwise judgement by Jonathan of system outputs against each other and against his own real take or real message, which is the outcome that counts.
- **Scope**: Includes "which sounds more like you saying this?" and "which would you rather send?", blind, both display orders, ties and "neither" allowed, run every round. Excludes listening tests with other people at milestones (`milestone-test`).
- **Aliases**: primary outcome, his blind A/B
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude 2: Jonathan's blind A/B.
- **Near miss**: A milestone test: also blind and paired, but by other listeners and only at milestones.
- **Kind**: happening
- **Broader**: `pairwise-judgement`
- **Related**: `jonathan`, `real-reference`, `milestone-test`
- **Status**: candidate
- **Warrant**: primary outcome or test 3 / 3; sounds like me or you 29 / 15
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### milestone test (`milestone-test`)

- **Definition**: A milestone test is a listening test with people other than Jonathan, run only when a model reaches a milestone.
- **Scope**: Includes CCR or MUSHRA with his real take as the hidden reference, and a few people who know his voice. Excludes the per-round primary test.
- **Aliases**: milestone listening test
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude 2: then, for milestones, a listening test.
- **Near miss**: A primary test: run every round, by Jonathan only.
- **Kind**: happening
- **Broader**: `listening-test`
- **Status**: candidate
- **Warrant**: milestone 2 / 2
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### hidden reference (`hidden-reference`)

- **Definition**: A hidden reference is a real take of Jonathan's, placed unlabelled among the outputs in a listening test, against which the outputs are rated.
- **Scope**: Includes the hidden reference in MUSHRA and a real take in a CCR or A/B set. Excludes the reference clip given to a cloning model (`reference-clip`).
- **Aliases**: MUSHRA reference
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), In one line: MUSHRA with his real take as the hidden reference.
- **Near miss**: A reference clip: also one of his real takes, but given to the model to copy, so it can never also be the hidden reference.
- **Kind**: role
- **Related**: `real-reference`, `held-out-set`
- **Status**: candidate
- **Warrant**: hidden reference 13 / 3
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### MOS predictor (`mos-predictor`)

- **Definition**: A MOS predictor is an automatic metric that is a model trained to predict the mean opinion score listeners would give.
- **Scope**: Includes UTMOS, UTMOSv2, DNSMOS, NISQA and Audiobox Aesthetics PQ. Excludes speaker similarity and WER, which are not trained on ratings.
- **Aliases**: naturalness predictor, quality predictor, UTMOS
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), audio LLM judges: Predictors.
- **Near miss**: A listening test: the predictor imitates one, and inherits its question and its listeners' preferences (UTMOS scored flattened accented clones above real speech).
- **Kind**: thing
- **Broader**: `automatic-metric`
- **Status**: candidate
- **Warrant**: predictor 68 / 30; UTMOS, DNSMOS, NISQA, Audiobox 246 / 41
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### system-level agreement (`system-level-agreement`)

- **Definition**: System-level agreement is a property of a judge or metric: how well it ranks whole systems or checkpoints in the order people do.
- **Scope**: Includes Spearman or Pearson over system means, and Elo rank agreement. Excludes agreement on single clips or messages (`clip-level-agreement`).
- **Aliases**: system-level correlation, system SRCC
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), audio LLM judges: rank systems well, single clips badly.
- **Near miss**: Clip-level agreement: the same judge can rank systems at ρ 0.77-0.94 and single clips at 0.20-0.26.
- **Kind**: property
- **Related**: `clip-level-agreement`, `judge-quality`
- **Status**: candidate
- **Warrant**: system-level 15 / 7
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### clip-level agreement (`clip-level-agreement`)

- **Definition**: Clip-level agreement is a property of a judge or metric: how well its verdict on one take or message matches people's.
- **Scope**: Includes utterance- and sentence-level correlation, and per-pair accuracy. Excludes ranking whole systems (`system-level-agreement`).
- **Aliases**: utterance-level, sentence-level, per-clip agreement
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), audio LLM judges: per-clip agreement stays low.
- **Near miss**: System-level agreement: high there does not license accepting a single take.
- **Kind**: property
- **Related**: `system-level-agreement`, `use`
- **Status**: candidate
- **Warrant**: clip, utterance or sentence level, per clip or take 82 / 48
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### judge bias (`judge-bias`)

- **Definition**: A judge bias is a property of an LLM judge or listener that moves its verdict for a reason other than the quality asked about.
- **Scope**: Includes position, length, loudness and self-preference biases, label bias, and a shared-extractor bias between method and judge. Excludes a judge that is simply noisy.
- **Aliases**: bias, judge shortcut
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/written-evaluation.md), LLM judges: position bias and self-preference.
- **Near miss**: Low clip-level agreement: a judge can be unbiased and still unreliable on single clips.
- **Kind**: property
- **Related**: `judge-quality`, `position-bias`, `self-preference`
- **Status**: candidate
- **Warrant**: bias 83 / 31; louder, longer, livelier
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### position bias (`position-bias`)

- **Definition**: A position bias is a judge bias toward whichever output is shown first or second.
- **Scope**: Includes order effects in pairwise LLM judging and in A/B listening. Excludes a preference for longer output.
- **Aliases**: order effect, order bias
- **Example**: [papers/not-fair-evaluators/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/not-fair-evaluators/README.md), swapping the order flipped verdicts.
- **Near miss**: Both orders: the procedure that corrects for it, not the bias.
- **Kind**: property
- **Broader**: `judge-bias`
- **Status**: candidate
- **Warrant**: position bias, both orders, display order 35 / 15
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### self-preference (`self-preference`)

- **Definition**: Self-preference is a judge bias of an LLM judge toward text it recognises as its own model's.
- **Scope**: Includes recognising its own generations and favouring them, and the effect of telling a judge which text is its own. Excludes a preference for one style shared by many models.
- **Aliases**: self-bias, self-recognition bias
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/written-evaluation.md), LLM judges: self-preference.
- **Near miss**: Position bias: about order, not authorship of the text.
- **Kind**: property
- **Broader**: `judge-bias`
- **Status**: candidate
- **Warrant**: self-preference 33 / 6
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### diagnostic (`diagnostic`)

- **Definition**: A diagnostic is an automatic metric reported beside the primary test to explain a result, not to decide it.
- **Scope**: Includes WER with the en-GB normaliser, calibrated similarity, F0, rate and pause distributions per style, real-time factor, size and the watermark check. Excludes the primary outcome.
- **Aliases**: diagnostics, secondary measure
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), What we conclude 6: diagnostics beside it.
- **Near miss**: A reward: the same score used to train or choose outputs.
- **Kind**: role
- **Broader**: `automatic-metric`
- **Status**: candidate
- **Warrant**: diagnostic 11 / 7
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### test case (`test-case`)

- **Definition**: A test case is a text or situation written to probe a model, not taken from Jonathan's real data.
- **Scope**: Includes EmergentTTS-Eval's LLM-grown hard sentences, accent word lists, emotion-congruent texts and instruction probes. Excludes his held-out real takes and messages (`held-out-set`).
- **Aliases**: test sentence, probe, hard case
- **Example**: [papers/emergenttts-eval/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/emergenttts-eval/README.md), 1,645 hard cases grown from seed sentences.
- **Near miss**: A held-out set: his real data, kept from training; a test case has no real version of him to compare with unless he records it.
- **Kind**: thing
- **Related**: `held-out-set`, `request`
- **Status**: candidate
- **Warrant**: test cases, sets or sentences 61 / 35
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### style identification test (`identification-test`)

- **Definition**: A style identification test is a listening test in which people choose which style or emotion they hear from a fixed list.
- **Scope**: Includes forced-choice emotion identification with unbiased hit rates, and "real or acted?". Excludes rating how strong a style is.
- **Aliases**: identification test, forced-choice identification, emotion identification
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-evaluation.md), Evidence: expression is tested by forced-choice identification.
- **Near miss**: A pairwise judgement: chooses between two outputs, not between labels. Telling his real voice from a clone ("real or generated?" against his take) is a pairwise judgement with a real reference, not this.
- **Kind**: happening
- **Broader**: `listening-test`
- **Status**: candidate
- **Warrant**: identification or hit rate 20 / 9
- **History**: 2026-11-28 added (candidate), stage 2 harvest. 2026-11-29 rename: "identification test" → "style identification test" (ID kept), by Jonathan's decision; both name-test readers read it as picking his voice out.

### instruction following (`instruction-following`)

- **Definition**: Instruction following is a property of a TTS model: how well its output matches a style instruction.
- **Scope**: Includes InstructTTSEval's APS, DSD and RP, I-MOS, and judging a cloned voice that is given an instruction. Excludes matching a style label from a fixed list (an `identification-test`).
- **Aliases**: instruction-following score
- **Example**: [papers/voxcpm2/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/voxcpm2/README.md), InstructTTSEval, and no result for clone plus instruction.
- **Near miss**: Coaching effect: how well Jonathan's take matches a requested style is his delivery, not a model's.
- **Kind**: property
- **Related**: `style-instruction`, `request`
- **Status**: candidate
- **Warrant**: instruction following, InstructTTSEval 20 / 6
- **History**: 2026-11-28 added (candidate), stage 2 harvest.

### speaker verifier (`speaker-verifier`)

- **Definition**: A speaker verifier is a model that scores whether two clips are of the same speaker.
- **Scope**: Includes WavLM-TDNN, ECAPA-TDNN, CAM++, w2v-BERT 2.0 and the other verification models behind SIM, SIM-o, SECS and SS, with their checkpoint and score normalisation, and the same model wherever it is used: filtering takes or generated clips in QA, giving the identity embeddings a diariser clusters, and scoring a speaker against each enrolment in speaker identification (strata-models `speaker-embedding`). It is one term in every use; the item that uses it is sorted by that use, so a diarisation item is not `evaluation` because a verifier is in it. Excludes the score it gives (`speaker-similarity`), the encoder inside a TTS model that conditions it (`speaker-encoder`), and an authorship check on writing (LUAR-based), which is a separate concept with no entry yet.
- **Aliases**: speaker verification model, SV model, speaker check, calibrated verifier
- **Example**: [voice-design/spoken.md](https://github.com/jburnhams/voice-research/blob/055c607/voice-design/spoken.md), §10.2: "name the verifier with every similarity number; never compare across verifiers".
- **Near miss**: Speaker similarity: the number; the verifier is the model that produces it, so two papers' SIM figures differ when their verifiers do. A reward: the same verifier is a reward only when its score trains a model or chooses among outputs.
- **Kind**: thing
- **Related**: `speaker-similarity`, `identity-embedding`, `calibration`, `reward`, `diarisation`, `speaker-identification`
- **Status**: candidate
- **Warrant**: verifier 74 hits (both senses); speaker-check sense in spoken-dataset-qa, spoken-teachers, spoken-synthetic-augmentation, voice-design/spoken.md, data-collection.md (`verifier` field); request [#37](https://github.com/jburnhams/taxonomies/issues/37)
- **History**: 2026-11-29 added (candidate) from request `issue-37`. 2026-12-01 redefined (clarified, widened): its use in diarisation and speaker identification named in scope, request `issue-62`.

## Generation terms (stage 3, `candidate`)

### augmentation (`augmentation`)

- **Definition**: Augmentation is a process that makes more training data by transforming existing speech or text.
- **Scope**: Includes splicing his real takes at parse boundaries, speed and pitch shifts, F0-conditioned augmentation, and distribution augmentation. Excludes new audio made by a model in his voice (`synthetic-data`, `voice-conversion`).
- **Aliases**: data augmentation
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), ratio and recipe.
- **Near miss**: Synthetic data: made by a model; augmented real takes stay `real-data`.
- **Kind**: happening
- **Related**: `data`, `synthetic-data`
- **Status**: candidate
- **Warrant**: augment- 75 / 30
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### voice conversion (`voice-conversion`)

- **Definition**: Voice conversion is a process that changes the speaker of a recording while keeping its words and delivery.
- **Scope**: Includes converting other people's expressive speech into his timbre, and his neutral takes into another style. Excludes cloning from text (`voice-cloning`).
- **Aliases**: VC, cross-speaker style transfer
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), cross-speaker style transfer by voice conversion.
- **Near miss**: Voice cloning: speaks new text in his voice; voice conversion changes the voice of an existing recording.
- **Kind**: happening
- **Related**: `synthetic-data`, `augmentation`
- **Status**: candidate
- **Warrant**: voice conversion 22 / 16
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### distillation (`distillation`)

- **Definition**: Distillation is a process that trains a smaller model on a larger model's outputs.
- **Scope**: Includes training the student on teacher audio, pseudo-labels, and distilling a local judge from a strong one. Excludes fine-tuning on his real data.
- **Aliases**: knowledge distillation
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-student.md), reproduce tiny-voca on teacher data.
- **Near miss**: Fine-tuning: trains on his real data as targets; distillation trains on a model's outputs.
- **Kind**: happening
- **Related**: `teacher`, `student`, `weights`
- **Status**: candidate
- **Warrant**: distill- 22 / 15
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### inference-time search (`inference-time-search`)

- **Definition**: Inference-time search is a process that generates several outputs and keeps the one a reward scores best.
- **Scope**: Includes best-of-N, reranking and Llasa's verifier-guided search. Excludes refining one draft with a critic (`refinement`).
- **Aliases**: best-of-N, reranking, test-time search
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-teachers.md), 2025-2026 additions: inference-time search.
- **Near miss**: A diagnostic: a score that only reports; when the same model also chooses outputs, gains are partly on it.
- **Kind**: happening
- **Related**: `reward`, `input`
- **Status**: candidate
- **Warrant**: best-of, rerank, inference-time 35 / 19
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### refinement (`refinement`)

- **Definition**: Refinement is a process that improves one draft over several passes using a critic's feedback.
- **Scope**: Includes LLM critique-and-revise loops for his messages and edit-based rewriting. Excludes choosing among independent outputs (`inference-time-search`).
- **Aliases**: critique and revise, self-refinement
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/5af9937/written-methods.md), refinement.
- **Near miss**: An LLM judge: refinement's critic is one only when its score is reported.
- **Kind**: happening
- **Related**: `llm-judge`, `input`
- **Status**: candidate
- **Warrant**: refine-, critic- 48 / 11
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### model collapse (`model-collapse`)

- **Definition**: Model collapse is a property of a model trained on generated data: it loses the rare and extreme parts of the real distribution over rounds.
- **Scope**: Includes the loss of tails and variance when a student trains on teacher output, and recursive style drift from training on accepted drafts. Excludes one bad teacher.
- **Aliases**: collapse, recursive drift
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), Evidence: model collapse; keep 10% real.
- **Near miss**: Flattened prosody from a reward: also loses variety, but from what is rewarded, not from generated data.
- **Kind**: property
- **Related**: `mixed-data`, `synthetic-data`
- **Status**: candidate
- **Warrant**: model collapse, collapse 20 / 11
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### real-to-synthetic ratio (`real-to-synthetic-ratio`)

- **Definition**: A real-to-synthetic ratio is a property of a training set: how much synthetic data it holds for each unit of his real data.
- **Scope**: Includes the planned about 1:10 and the 0, 1, 5, 10 and 20 hour tests. Excludes the share of other people's data in pretraining.
- **Aliases**: ratio, synthetic ratio
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-synthetic-augmentation.md), What we conclude: plan for about 1:10.
- **Near miss**: Model collapse: what too much synthetic data does over rounds; the ratio is the dial.
- **Kind**: property
- **Related**: `mixed-data`
- **Status**: candidate
- **Warrant**: ratio 60 / 37
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### vocoder (`vocoder`)

- **Definition**: A vocoder is a part of a speech model that turns acoustic features into a waveform.
- **Scope**: Includes HiFi-GAN, ISTFTNet heads and source-filter heads. Excludes codecs that also tokenise speech (`codec`).
- **Aliases**: waveform generator
- **Example**: [papers/hifigan/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/hifigan/README.md), near-human vocoder quality.
- **Near miss**: A codec: also produces waveforms, but from discrete tokens it also encodes.
- **Kind**: thing
- **Related**: `architecture`, `codec`
- **Status**: candidate
- **Warrant**: vocoder 71 / 34
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### codec (`codec`)

- **Definition**: A codec is a part of a speech model that encodes audio into discrete tokens and decodes tokens back into audio.
- **Scope**: Includes neural audio codecs and speech tokenizers used by LLM-based TTS. Excludes vocoders that take continuous features (`vocoder`).
- **Aliases**: speech tokenizer, audio codec
- **Example**: [papers/llasa/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/llasa/README.md), its codec caps resynthesis SIM.
- **Near miss**: A vocoder: decodes only, from continuous features.
- **Kind**: thing
- **Related**: `architecture`, `vocoder`
- **Status**: candidate
- **Warrant**: codec 44 / 19; speech tokens or tokenizer 36 / 16
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### speaker encoder (`speaker-encoder`)

- **Definition**: A speaker encoder is a part of a speech model that turns a reference clip into a speaker representation the model conditions on.
- **Scope**: Includes MiniMax-Speech's learnable encoder and pretrained speaker-embedding models used as conditioning. Excludes a speaker verifier used only to score (`speaker-verifier`).
- **Aliases**: speaker conditioner
- **Example**: [papers/minimax-speech/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/minimax-speech/README.md), a learnable speaker encoder.
- **Near miss**: An identity embedding: what the encoder produces; the encoder is the part that makes it.
- **Kind**: thing
- **Related**: `identity-embedding`, `reference-clip`
- **Status**: candidate
- **Warrant**: speaker encoder or embedding 60 / 33
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

### bake-off (`bake-off`)

- **Definition**: A bake-off is a happening in which candidate teachers are each run zero-shot and lightly fine-tuned on the same data and compared.
- **Scope**: Includes experiment S2's VoxCPM2, Qwen3-TTS, IndexTTS2 and CosyVoice runs on the same 20-30 minutes. Excludes comparing students.
- **Aliases**: teacher bake-off
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-teachers.md), Revised conclusion: the bake-off.
- **Near miss**: A benchmark: a published fixed suite; a bake-off is our own comparison on his data.
- **Kind**: happening
- **Related**: `teacher`, `primary-test`
- **Status**: candidate
- **Warrant**: bake-off 27 / 19
- **History**: 2026-11-28 added (candidate), stage 3 harvest.

## Who-is-speaking terms (requests, `candidate`)

Added 2026-12-01 from the voice-research pass on who is speaking in home and activity video
(requests [#58](https://github.com/jburnhams/taxonomies/issues/58) to
[#61](https://github.com/jburnhams/taxonomies/issues/61)). No `area` value fits this work yet:
see the area's Unsorted list in [`facets.md`](./facets.md). Face words follow the `visual`
glossary ([`map.md`](./map.md)).

### diarisation (`diarisation`)

- **Definition**: Diarisation is a task that splits a recording into stretches by who is speaking, labelling each speaker anonymously.
- **Scope**: Includes marking overlap, counting speakers, the clustering of identity embeddings most pipelines use, end-to-end diarisers (DiariZen, Sortformer, Nemotron 3 Diarization, pyannote), speech LLMs that write who, when and what, and its score, DER. Excludes saying who a speaker is (`speaker-identification`) and tying a voice to a face (`active-speaker-detection`).
- **Aliases**: diarization, speaker diarisation, speaker diarization, who spoke when, `diarize`
- **Example**: [spoken-speaker-recognition.md](https://github.com/jburnhams/voice-research/blob/6cb774a/spoken-speaker-recognition.md), Diarization (who spoke when, anonymous).
- **Near miss**: Speaker identification: names the enrolled person speaking; diarisation says only that speaker 1 and speaker 2 differ. Voice activity detection: marks where anyone speaks, not who.
- **Kind**: happening
- **Related**: `identity-embedding`, `speaker-verifier`, `speaker-identification`
- **Status**: candidate
- **Warrant**: diariz- 280 / 30 (voice-research `*.md` at `6cb774a`, stored READMEs included); request [#58](https://github.com/jburnhams/taxonomies/issues/58)
- **History**: 2026-12-01 added (candidate) from request `issue-58`. 2026-12-02 relabelled "diarisation" (British spelling, Jonathan) before reaching `main`.

### speaker identification (`speaker-identification`)

- **Definition**: Speaker identification is a task that decides which of a set of enrolled people is speaking in a stretch of audio, or that none of them is.
- **Scope**: Includes scoring an identity embedding against each enrolment with a speaker verifier, thresholds and the "none of them" answer, enrolment by name in speech LLMs (SpeakerLM), and matches kept as suggestions a person confirms. Excludes anonymous splitting by speaker (`diarisation`) and checking one claimed speaker, which is a speaker verifier's two-clip score (`speaker-verifier`).
- **Aliases**: speaker ID, voice identification, `speaker-id`
- **Example**: [spoken-speaker-recognition.md](https://github.com/jburnhams/voice-research/blob/6cb774a/spoken-speaker-recognition.md), Speaker identification (which known person).
- **Near miss**: A style identification test: listeners pick a style from a list, not a person. Diarisation: finds that the speakers differ without naming them.
- **Kind**: happening
- **Related**: `enrolment`, `speaker-verifier`, `diarisation`, `identity`
- **Status**: candidate
- **Warrant**: speaker identification 10 / 5, speaker ID or `speaker-id` 11 (voice-research `*.md` at `6cb774a`); request [#59](https://github.com/jburnhams/taxonomies/issues/59)
- **History**: 2026-12-01 added (candidate) from request `issue-59`.

### enrolment (`enrolment`)

- **Definition**: An enrolment is a set of clips known to be one person's voice, kept with the identity embeddings made from them, that speaker identification compares new speech against.
- **Scope**: Includes the model the embeddings came from and the dates the clips cover (one per person, model and date range; children per year), its sources (studio takes, confirmed active-speaker links, clips named by hand, recordings whose speaker is known from their source), and clips added when a person confirms a suggestion. Excludes one vector on its own (`identity-embedding`).
- **Aliases**: enrollment, speaker enrolment, voice enrolment
- **Example**: [voice-design/speaker-recognition.md](https://github.com/jburnhams/voice-research/blob/6cb774a/voice-design/speaker-recognition.md), R4 and R7.
- **Near miss**: A reference clip: also audio of a known speaker, but given to a text-to-speech model to copy the voice, not to recognise it.
- **Kind**: thing
- **Related**: `speaker-identification`, `identity-embedding`, `reference-clip`
- **Status**: candidate
- **Warrant**: enrol- 47 / 12 (voice-research `*.md` at `6cb774a`); request [#60](https://github.com/jburnhams/taxonomies/issues/60)
- **History**: 2026-12-01 added (candidate) from request `issue-60`.

### active speaker detection (`active-speaker-detection`)

- **Definition**: Active speaker detection is a task that decides, for each face track in a video, when that face is the one speaking.
- **Scope**: Includes audio-visual models (Light-ASD, TalkNet, ROAM-ASD and its -CR variant with enrolled voices), their mAP on AVA, WASD and Ego4D, and using the result to tie a speaker's voice to a named face. Excludes finding and tracking the faces (the `visual` domain's work) and naming a voice with no face on screen (`speaker-identification`).
- **Aliases**: ASD, `active-speaker`
- **Example**: [spoken-speaker-recognition.md](https://github.com/jburnhams/voice-research/blob/6cb774a/spoken-speaker-recognition.md), Faces and voices together.
- **Near miss**: Voice activity detection: marks when anyone in the audio is speaking, with no face involved.
- **Kind**: happening
- **Related**: `diarisation`, `speaker-identification`
- **Status**: candidate
- **Warrant**: active speaker detection 26 / 11, ASD 77 (voice-research `*.md` at `6cb774a`); request [#61](https://github.com/jburnhams/taxonomies/issues/61)
- **History**: 2026-12-01 added (candidate) from request `issue-61`.

## Kernel terms (stage 1)

### voice (`voice`)

- **Definition**: A voice is a way of speaking or writing that marks one person, taken as something a model can reproduce.
- **Scope**: Includes the spoken voice and the written voice, each with identity, expression, content and naturalness. Excludes a voice as a TTS product's preset speaker ("an Azure voice"), which is a vendor's word for a model setting.
- **Aliases**: personal voice
- **Example**: [README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/README.md), "cloning one person's voice, spoken and written".
- **Near miss**: An Azure voice such as Sonia: a vendor's preset speaker, used for demonstrations, not anyone's voice to clone.
- **Kind**: thing
- **Status**: approved
- **Warrant**: voice in every doc; Jonathan's words: "personal voice cloning"
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### take (`take`)

- **Definition**: A take is a recording of one recording prompt read once by Jonathan in one recording session.
- **Scope**: Includes retakes of the same prompt (each is a take), styled and neutral takes, and unscripted speech cut into units. Excludes other people's recordings in a corpus (utterances) and generated audio (`synthetic-data`).
- **Aliases**: recording, utterance, clip, sample
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/data-collection.md), what each take keeps.
- **Near miss**: An utterance in LibriTTS or ESD: one recorded unit of speech, but someone else's.
- **Kind**: thing
- **Related**: `recording-prompt`, `real-data`
- **Status**: approved
- **Warrant**: take (noun) 266 / 87; recording 175; utterance 152; clip 158
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### message (`message`)

- **Definition**: A message is a piece of Jonathan's real writing sent to someone: an email, a chat or a post.
- **Scope**: Includes sent messages with their thread, recipient and time, and his edits of a generated draft once sent. Excludes drafts a model generated (a draft, not a message) and other people's messages in the thread (kept as context).
- **Aliases**: email, sent message, post
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), "100 or more sent messages per register".
- **Near miss**: A draft: text a model wrote for him to send; it becomes evidence only through his choice or edit.
- **Kind**: thing
- **Status**: approved
- **Warrant**: message 130 / 41; email in written docs
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### real data (`real-data`)

- **Definition**: Real data is a body of recordings or writing that Jonathan himself produced or sent.
- **Scope**: Includes his takes, unscripted speech, found recordings and sent messages, assisted messages among them (tagged, `assisted-message`). Excludes anything a model made that he did not record or send, even in his voice (`synthetic-data`), and other speakers' corpora.
- **Aliases**: own data, genuine data, human data
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/data-collection.md), what to record and keep now.
- **Near miss**: Voice-converted audio in his timbre: it sounds like him, but a model made it, so it is synthetic data. An assisted message: real data, but tagged and kept out of the reference corpus (`assisted-message`).
- **Kind**: thing
- **Facet**: `origin` (stage 3 value, candidate)
- **Related**: `synthetic-data`
- **Status**: approved
- **Warrant**: real 393 / 97 ("real takes", "real data"); genuine
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed). 2026-11-28 redefine (clarified): "produced or sent", so assisted messages are real data, tagged.

### assisted message (`assisted-message`)

- **Definition**: An assisted message is a message Jonathan sent whose words an AI assistant drafted, suggested or rewrote in part.
- **Scope**: Includes drafts he edited or accepted, accepted suggestions and autocomplete, tagged "AI-assisted" or "AI-drafted" where known. Excludes messages he wrote unaided, which form the pre-assistant reference corpus, and text a model wrote that he never sent (`synthetic-data`).
- **Aliases**: AI-assisted message, AI-drafted message
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/5af9937/voice-design/data-collection.md), §2.4a Assisted or not.
- **Near miss**: Real data written unaided: also a message he sent, but all its words are his. An assisted message is still real data, kept and tagged, but not the reference for his voice, because AI suggestions pull writing towards the model's style.
- **Kind**: thing
- **Related**: `real-data`, `message`, `synthetic-data`
- **Status**: candidate
- **Warrant**: assisted, AI-assisted, pre-assistant 24 / 11
- **History**: 2026-11-28 added (candidate) after the research update at voice-research `5af9937` (39 new sources).

### synthetic data (`synthetic-data`)

- **Definition**: Synthetic data is a body of speech or text that a model generated for training or testing, kept labelled apart from real data.
- **Scope**: Includes teacher audio in his voice, voice-converted audio, pseudo-labels (transcripts made by a model) and generated text. Excludes demonstrations, which are played to coach him and never trained on.
- **Aliases**: teacher data, generated data, augmentation data, pseudo-labels
- **Example**: [spoken-synthetic-augmentation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-synthetic-augmentation.md), how much teacher audio.
- **Near miss**: A demonstration: generated audio too, but played to Jonathan as a cue, not used as data.
- **Kind**: thing
- **Facet**: `origin` (stage 3 value, candidate)
- **Related**: `real-data`, `teacher`
- **Status**: approved
- **Warrant**: synthetic 178 / 62; augment- 85 / 31; pseudo- 18
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### recording prompt (`recording-prompt`)

- **Definition**: A recording prompt is a text that Jonathan is shown to read aloud for a take.
- **Scope**: Includes a sentence from a script, a scenario he answers in his own words, and the style he is asked for with it. Excludes text sent to a language model (a model prompt, see `map.md`) and audio given to a cloning model (`reference-clip`).
- **Aliases**: script line, recording script, reading text
- **Example**: [spoken-elicitation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-elicitation.md), §1, sound coverage.
- **Near miss**: A reference clip: also called a "prompt" in the teacher papers, but it is audio a model copies, not text he reads.
- **Kind**: thing
- **Related**: `take`, `style-instruction`
- **Status**: approved
- **Warrant**: prompt 426 / 96 (all senses); script 50; "prompt set"
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### parallel set (`parallel-set`)

- **Definition**: A parallel set is a group of takes of one recording prompt with neutral content, read back to back in neutral and then in each style asked for.
- **Scope**: Includes the parallel block of a recording session, the `parallel_group` field that ties its takes together, and the neutral and styled pairs drawn from it for delivery directions, contrastive tests and large-margin training pairs (a pair kept when its `style_margin` rating is high). Excludes emotion-congruent sentences read in one style, and the same text read by different speakers (a parallel corpus in voice conversion).
- **Aliases**: parallel block, parallel style set, parallel group, `parallel_group`
- **Example**: [spoken-elicitation.md](https://github.com/jburnhams/voice-research/blob/055c607/spoken-elicitation.md), step 3: "the same neutral-content sentence in neutral and in each target style, back to back".
- **Near miss**: An intensity ladder: one style at several intensities; a parallel set is one text across styles. Preference data: pairs of outputs he chose between, not pairs of his own takes.
- **Kind**: thing
- **Related**: `take`, `recording-prompt`, `style`, `intensity-ladder`
- **Status**: candidate
- **Warrant**: parallel block, set or group 6; large-margin or style margin 10 (voice-research Markdown, 2026-11-29); request [#38](https://github.com/jburnhams/taxonomies/issues/38)
- **History**: 2026-11-29 added (candidate) from request `issue-38`.

### intensity ladder (`intensity-ladder`)

- **Definition**: An intensity ladder is a group of takes of one recording prompt in one style at two or three requested intensities, kept in order.
- **Scope**: Includes the `intensity_ladder` field and its use to learn intensity as a ranking (Emo-LiPO), with a check that the takes really follow the order (8.77% of human-checked takes there did not). Excludes the intensity asked for in one take (`requested-style`).
- **Aliases**: intensity series, `intensity_ladder`
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/055c607/spoken-style-representation.md), "record intensity ladders (the same sentence at 2–3 requested intensities)".
- **Near miss**: A parallel set: one text across several styles; a ladder stays in one style and changes only how strongly.
- **Kind**: thing
- **Related**: `take`, `requested-style`, `parallel-set`
- **Status**: candidate
- **Warrant**: 2 (voice-research Markdown, 2026-11-29; new from the 2026-11-28 research pass, papers/emo-lipo); request [#39](https://github.com/jburnhams/taxonomies/issues/39)
- **History**: 2026-11-29 added (candidate) from request `issue-39`.

### recording session (`recording-session`)

- **Definition**: A recording session is a single sitting in which Jonathan records a run of takes under one set of conditions.
- **Scope**: Includes the room tone, microphone and browser settings recorded with it, and the order of prompts within it. Excludes a harness session (`prompts:session`).
- **Aliases**: session, sitting
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/data-collection.md), §1.3 recording conditions.
- **Near miss**: A harness session in the prompts context: same word, a different thing.
- **Kind**: happening
- **Status**: approved
- **Warrant**: session 111 / 39
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### coaching (`coaching`)

- **Definition**: Coaching is a cue shown or played with a recording prompt to ask for a style.
- **Scope**: Includes a style label, an emoji, a colour, a scenario card, and a demonstration before or after the first take. Excludes the recording prompt's text itself, and feedback on a take after it is recorded ("try that warmer"), which is a retake request.
- **Aliases**: cue, emotional cue, coaching mode
- **Example**: [spoken-elicitation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-elicitation.md), §3, coaching.
- **Near miss**: A style label in the canonical record: the same word may be shown as coaching, but in the record it is the requested style.
- **Kind**: thing
- **Related**: `demonstration`, `requested-style`
- **Status**: deprecated
- **Replaced by**: `style-instruction`
- **Warrant**: coach- 39 / 16; cue
- **History**: 2026-11-27 added. 2026-11-27 redefine: scope excludes feedback after a take; a name-test reader read "coaching" as live direction. 2026-11-28 stays candidate: both round-2 name-test readers read it as feedback on takes; a relabel ("style cue") is for Jonathan. 2026-11-29 merged into `style-instruction` ("delivery direction") by Jonathan's decision; kept for lookup (G5).

### coaching demo (`demonstration`)

- **Definition**: A coaching demo is a generated clip played to Jonathan to show how a style might sound before or after he records it.
- **Scope**: Includes Azure and local TTS demos. Excludes any use as training data or as a speaker-similarity reference (data-collection §3).
- **Aliases**: demonstration, demo, demo audio
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/data-collection.md), §1.2, how each prompt is given.
- **Near miss**: Synthetic data: also generated audio, but trained on, not played to him. A few-shot example: shows a model what to write; a coaching demo is only ever played to Jonathan. A walkthrough of how coaching works: a coaching demo is one clip of a style, not a demonstration of the process.
- **Kind**: thing
- **Related**: `style-instruction`
- **Status**: candidate
- **Warrant**: demonstration, demo 71 / 34
- **History**: 2026-11-27 added. 2026-11-27 rename: "demonstration" → "coaching demo" (ID kept); both name-test readers read "demonstration" as an example shown to a model. 2026-11-28 redefine: near miss for "walkthrough of the process"; one of two round-2 name-test readers read it so. Stays candidate.

### coverage (`coverage`)

- **Definition**: Coverage is a property of a set of takes or messages: the share of the needed units it contains.
- **Scope**: Includes diphone and triphone coverage, coverage of stress and sentence types, of styles and intensities, and for writing of media and recipients. Excludes how many hours there are (amount).
- **Aliases**: phonetic coverage, style coverage
- **Example**: [spoken-acquisition.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-acquisition.md), coverage-only ranking.
- **Near miss**: Data amount: more minutes need not add coverage; CMU Arctic's first 593 prompts reach 78% of diphones.
- **Kind**: property
- **Status**: approved
- **Warrant**: coverage 96 / 36; diphone 63
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### teacher (`teacher`)

- **Definition**: A teacher is a role of a large model that generates synthetic data in Jonathan's voice to train a smaller model.
- **Scope**: Includes zero-shot cloning models and fine-tuned ones (Qwen3-TTS, IndexTTS2, CosyVoice) and, for writing, a large language model whose drafts train a smaller one. Excludes a TTS used only for demonstrations.
- **Aliases**: teacher model
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), choosing a teacher.
- **Near miss**: Azure TTS in a delivery direction (a coaching demo): it generates speech, but never his and never for training.
- **Kind**: role
- **Related**: `student`, `synthetic-data`
- **Status**: approved
- **Warrant**: teacher 223 / 74
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### student (`student`)

- **Definition**: A student is a role of a small model trained on real and synthetic data to run locally in Jonathan's voice.
- **Scope**: Includes tiny-voca and its style-conditioned variants, Pocket TTS as a baseline, and a small fine-tuned language model for writing. Excludes the teacher it learns from.
- **Aliases**: student model, small model, local model
- **Example**: [spoken-student.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-student.md), what model runs locally.
- **Near miss**: A small teacher: Pocket TTS can clone zero-shot, but here it is the baseline a student must beat.
- **Kind**: role
- **Related**: `teacher`
- **Status**: approved
- **Warrant**: student 206 / 80
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### text-to-speech model (`tts-model`)

- **Definition**: A text-to-speech model is a model that turns text, and optional inputs such as markup or a reference clip, into speech.
- **Scope**: Includes teachers, students, vocoder-based pipelines and vendor services such as Azure TTS. Excludes speech recognition (ASR) and speaker verification models, which take speech in.
- **Aliases**: TTS, TTS model, speech synthesiser, synthesis model
- **Example**: [papers/fastspeech2/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/fastspeech2/README.md), FastSpeech 2.
- **Near miss**: A speaker verifier: also a speech model, but it reads speech and outputs a score.
- **Kind**: thing
- **Status**: approved
- **Warrant**: TTS 649 / 92; TTS model 27
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### language model (`language-model`)

- **Definition**: A language model is a model that generates text from text, used here to write recording prompts, draft messages and judge output.
- **Scope**: Includes cloud and local LLMs, fine-tuned ones and their adapters. Excludes TTS models built on a language-model backbone (`tts-model`).
- **Aliases**: LLM, large language model
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), prompting a strong cloud model.
- **Near miss**: CosyVoice's LM stage: a language model inside a TTS model, so the whole is a `tts-model`.
- **Kind**: thing
- **Matches**: closeMatch `prompts:language-model`
- **Status**: approved
- **Warrant**: LLM 296 / 66; language model 85 / 33
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### voice cloning (`voice-cloning`)

- **Definition**: Voice cloning is a process that makes a model produce speech or text in a given person's voice.
- **Scope**: Includes zero-shot cloning from a reference clip, fine-tuning on the person's data, and voice conversion of other speech into the voice. For writing, imitation of one author ("written voice cloning").
- **Aliases**: cloning, voice clone, author imitation
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), no single teacher gives his voice, accent and style.
- **Near miss**: Style transfer: it changes how something is said, not whose voice it is.
- **Kind**: happening
- **Status**: approved
- **Warrant**: voice clon- 127 / 57; imitation (written)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### zero-shot cloning (`zero-shot-cloning`)

- **Definition**: Zero-shot cloning is voice cloning from a reference clip or examples given at inference, with no change to the model's weights.
- **Scope**: Includes a few seconds of reference audio for a teacher, and few-shot examples for a language model. Excludes fine-tuning.
- **Aliases**: zero-shot TTS, in-context cloning
- **Example**: [papers/seed-tts/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/seed-tts/README.md), Seed-TTS on accented speakers.
- **Near miss**: Fine-tuning on ten minutes of his speech: it also uses little data, but it changes the weights.
- **Kind**: happening
- **Broader**: `voice-cloning`
- **Related**: `reference-clip`
- **Status**: approved
- **Warrant**: zero-shot 137 / 45
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### fine-tuning (`fine-tuning`)

- **Definition**: Fine-tuning is a process that trains an existing model's weights further on a person's data so that it produces their voice.
- **Scope**: Includes full fine-tuning, speaker adaptation, SFT on one speaker, and training adapters. Excludes training a model from scratch and anything done only in the prompt (`zero-shot-cloning`).
- **Aliases**: SFT, speaker adaptation, adaptation
- **Example**: [papers/cosyvoice2/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/cosyvoice2/README.md), single-speaker fine-tuning from 400 recordings.
- **Near miss**: Preference training (DPO): it also changes weights, but from `preference-data` (pairs of choices) rather than his data as targets.
- **Kind**: happening
- **Related**: `adapter`, `voice-cloning`
- **Status**: approved
- **Warrant**: fine-tun- 329 / 78; adaptation 65 / 26
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### adapter (`adapter`)

- **Definition**: An adapter is a small set of added weights trained in place of a whole model's weights.
- **Scope**: Includes LoRA, QLoRA, RoSA and residual adapters in TTS. Excludes steering vectors added to activations without training.
- **Aliases**: LoRA, QLoRA, RoSA, PEFT
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), §4, adapter mechanics.
- **Near miss**: A steering vector: a direction added at inference, not trained weights.
- **Kind**: thing
- **Status**: approved
- **Warrant**: adapter 78 / 18; LoRA 124 / 21
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### preference data (`preference-data`)

- **Definition**: Preference data is a body of Jonathan's choices between outputs, or of his edits to drafts, kept to train a model towards what he prefers.
- **Scope**: Includes his blind A/B choices on generated clips (with the pair, display order, choice, time taken and round), (draft, sent text) pairs from his edits, and the preference sentences derived from them, when used to train or steer a model (DPO, listwise preference optimisation, preference sentences retrieved into the model prompt). Excludes choices made on a held-out set to judge a model (`pairwise-judgement`), and choices made by a model (AI feedback), which are a `reward`.
- **Aliases**: preference pairs, A/B choices (as training data), human feedback, edit-derived preferences
- **Example**: [voice-design/data-collection.md](https://github.com/jburnhams/voice-research/blob/5af9937/voice-design/data-collection.md), §1.7 his listening judgements as preference data.
- **Near miss**: A pairwise judgement: the same kind of choice, but made to judge outputs, on a held-out set; one choice is never both. Real data: his takes and messages are targets the model copies; preference data says which of two outputs he prefers.
- **Kind**: thing
- **Related**: `pairwise-judgement`, `fine-tuning`, `reward`
- **Status**: candidate
- **Warrant**: preference 247 / 53; DPO 108 / 23; preference data or pairs 12 / 10
- **History**: 2026-11-28 added (candidate) after the research update at voice-research `5af9937` (39 new sources).

### reference clip (`reference-clip`)

- **Definition**: A reference clip is a clip of speech given to a text-to-speech model at inference to set the voice or the style it copies.
- **Scope**: Includes speaker references, separate emotion references (IndexTTS2) and the choice among several candidate clips. Excludes a held-out take used as MUSHRA's hidden reference (evaluation), and other speakers' clips for style, which leak their voice.
- **Aliases**: speaker prompt, audio prompt, reference audio, voice prompt
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), "the reference carries its conditions".
- **Near miss**: A recording prompt: what he reads to make a take; a take becomes a reference clip only when it is given to a model.
- **Kind**: thing
- **Related**: `zero-shot-cloning`
- **Status**: approved
- **Warrant**: reference (clip, audio) 30 / 18; reference 293 (all senses)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### style (`style`)

- **Definition**: A style is a named way of delivering speech or text that Jonathan can be asked for, such as cheerful, whispering or formal.
- **Scope**: Includes emotions, stances and speaking modes (whisper, chat) when named as a target. Excludes a whole author's manner as in "style embedding" for authorship (`identity`).
- **Aliases**: speaking style, delivery style
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), the project vocabulary.
- **Near miss**: Writing style in authorship verification, or "his style" meaning his habits in every situation: the word is the same, but the question is who, not how, so that is `identity`.
- **Kind**: thing
- **Related**: `emotion`, `stance`
- **Status**: approved
- **Warrant**: style 1,231 / 137 (all senses)
- **History**: 2026-11-27 added. 2026-11-27 redefine: near miss names the habit sense; a name-test reader read "style" as his characteristic manner. Label kept (N6, 1,231 uses). 2026-11-28 approved (round 2 and name test passed).

### emotion (`emotion`)

- **Definition**: An emotion is a feeling named from an EmotionML vocabulary that a take or output is asked to express or is heard to express.
- **Scope**: Includes categories (the W3C "everyday" set, Ekman's six), dimensions (PAD) and intensity. Excludes stances such as sarcasm, which the W3C vocabularies do not name.
- **Aliases**: emotion category, emotional style
- **Example**: [specs/w3c-emotion-voc/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/specs/w3c-emotion-voc/README.md), W3C emotion vocabularies.
- **Near miss**: Sarcasm: an attitude to what is said, not a feeling, so a `stance`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: emotion 447 / 62; EmotionML 97
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### stance (`stance`)

- **Definition**: A stance is an attitude a speaker takes towards what they say or to whom, named in the project vocabulary.
- **Scope**: Includes sarcastic, sympathetic, reassuring, sincere and disbelieving. Excludes feelings in the W3C vocabularies (`emotion`).
- **Aliases**: attitude, pragmatic style
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), "What we conclude" 2.
- **Near miss**: Sadness: a feeling the W3C vocabulary names, so `emotion`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: stance 110 / 57
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### vocal event (`vocal-event`)

- **Definition**: A vocal event is a sound in speech that is not a word, such as a laugh, sigh, breath or filler.
- **Scope**: Includes events that are prompted and ones that occur unprompted in takes. Excludes pauses, which are prosody.
- **Aliases**: non-verbal sound, paralinguistic event
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), project vocabulary for vocal events.
- **Near miss**: A pause: timing of the words, so `prosody`.
- **Kind**: thing
- **Status**: approved
- **Warrant**: vocal event, laugh, filler, sigh 85 / 29
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### prosody (`prosody`)

- **Definition**: Prosody is a property of speech: its pitch, timing, loudness and pauses over the words.
- **Scope**: Includes F0, duration, rate, energy, emphasis and pause distributions, measured or controlled. Excludes timbre, which is the sound of the voice itself (`identity`).
- **Aliases**: intonation, F0, pitch contour
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), explicit prosody inputs.
- **Near miss**: Accent: also heard in the sounds of words, but a matter of pronunciation, not pitch and timing.
- **Kind**: property
- **Status**: approved
- **Warrant**: prosod- 144 / 55; F0, pitch 267 / 50
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### accent (`accent`)

- **Definition**: An accent is a property of a voice: the way its speaker pronounces words, shared with a region or group.
- **Scope**: Includes British vowel and consonant features (BATH/TRAP, non-rhotic r, T-glottalling) and his own pronunciations in the PLS lexicon. Excludes prosody.
- **Aliases**: pronunciation variety, British accent
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), "accent is where zero-shot fails".
- **Near miss**: A pronunciation error by a model: wrong words, which is `content`, unless the item is about drift towards another accent.
- **Kind**: property
- **Status**: approved
- **Warrant**: accent 177 / 56
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### requested style (`requested-style`)

- **Definition**: A requested style is a style that a recording prompt, a delivery direction or a model input asks for.
- **Scope**: Includes the EmotionML annotation of what was asked. Excludes what was actually heard (`observed-style`).
- **Aliases**: intended style, target style
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-style-representation.md), "requested vs observed".
- **Near miss**: An observed style: what a listener or Jonathan heard in the take, which may differ.
- **Kind**: role
- **Broader**: `style`
- **Related**: `observed-style`
- **Status**: approved
- **Warrant**: requested 30 / 13 (with observed)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed). 2026-12-24 redefined: Broader `style` recorded.

### observed style (`observed-style`)

- **Definition**: An observed style is a style that a listener, Jonathan or a classifier hears in a take or output.
- **Scope**: Includes labels added after recording, and the unverified state until a person confirms it. Excludes the style that was asked for (`requested-style`).
- **Aliases**: perceived style, heard style
- **Example**: [papers/expresso/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/expresso/README.md), a requested label is not the observed one.
- **Near miss**: A requested style: the label shown before the take.
- **Kind**: role
- **Broader**: `style`
- **Related**: `requested-style`
- **Status**: approved
- **Warrant**: observed 30 / 13 (with requested)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed). 2026-12-24 redefined: Broader `style` recorded.

### style label (`style-label`)

- **Definition**: A style label is a word or short phrase that names a style, attached to a take or given to a model.
- **Scope**: Includes emotion labels, free-text tags in his own words and machine-written captions. Excludes markup that carries the label in a standard format (`markup`).
- **Aliases**: tag, style tag, caption, emotion label
- **Example**: [papers/style-tag-tts/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/style-tag-tts/README.md), free-text tags regressed onto style embeddings.
- **Near miss**: A style embedding: a learned vector, not words.
- **Kind**: thing
- **Status**: approved
- **Warrant**: label 216 / 75; tag 118 / 23; caption 14
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### delivery direction (`style-instruction`)

- **Definition**: A delivery direction is a cue in words or images, given with a text to be spoken, that says how to say it: shown or played to Jonathan before a take, or sent to a text-to-speech model.
- **Scope**: Includes, for Jonathan, a style label, an emoji, a colour, a scenario card and a coaching demo before or after the first take; for a model, VoxCPM2's bracketed instruction, Fish Audio S2's inline instructions, Gemini TTS's style string, OpenAI's `instructions`, EmoVoice's freestyle text prompt, and an LLM-written delivery description when it is sent to the model. Who receives it is sorted by `area`: shown to Jonathan, `elicitation`; sent to a model, `generation`. Excludes the text itself, feedback on a take after it is recorded ("try that warmer", a retake request), markup (`markup`), a description of what was heard (an observed `style-label`, such as a caption), and the reference clip.
- **Aliases**: style instruction, instruction, delivery description, style string, style prompt, text prompt (TTS)
- **Example**: [spoken-style-representation.md](https://github.com/jburnhams/voice-research/blob/5af9937/spoken-style-representation.md), instructions in words now steer cloned voices; [spoken-elicitation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-elicitation.md), §3, coaching.
- **Near miss**: A style label: names a style from a list; a direction may use one, but in the canonical record the word is the requested style. A requested style: what is asked for; a delivery direction is one way of asking. A model prompt: the text sent to a language model; a delivery direction goes to Jonathan or to a TTS model, beside the text to be spoken. Instruction following and the coaching experiment (S1) test the same kind of direction on different receivers, so they stay separate terms.
- **Kind**: thing
- **Related**: `requested-style`, `style-label`, `markup`, `reference-clip`, `demonstration`, `instruction-following`
- **Matches**: relatedMatch `prompts:model-prompt`
- **Status**: candidate
- **Warrant**: instruction 216 / 54 (all senses); coach- 39 / 16; style string, style prompt, text prompt, freestyle 20 / 14; cue, delivery description
- **History**: 2026-11-28 added (candidate) after the research update at voice-research `5af9937` (39 new sources). 2026-11-29 merge: `coaching` merged in and the label renamed "style instruction" → "delivery direction" (ID kept), by Jonathan's decision; the receiver is told apart by `area`, not by two terms.

### markup (`markup`)

- **Definition**: Markup is a text annotation in a standard format that tells a TTS model how to speak the text it surrounds.
- **Scope**: Includes SSML 1.1, EmotionML 1.0 embedded in it, PLS lexicons and vendor extensions such as Azure's express-as. Excludes free-text style labels.
- **Aliases**: SSML, EmotionML annotation, speech markup
- **Example**: [specs/w3c-ssml-1.1/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/specs/w3c-ssml-1.1/README.md), SSML 1.1.
- **Near miss**: A free-text tag ("a bit wry"): words about a style, but in no standard.
- **Kind**: thing
- **Status**: approved
- **Warrant**: markup, SSML 123 / 28; EmotionML 97 / 29
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### style embedding (`style-embedding`)

- **Definition**: A style embedding is a learned vector that encodes how something is said, used to control or compare style.
- **Scope**: Includes global style tokens, reference-encoder outputs, style vectors and emotion directions. Excludes vectors that encode who is speaking or writing (`identity-embedding`).
- **Aliases**: style vector, style token, GST, emotion direction
- **Example**: [papers/global-style-tokens/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/global-style-tokens/README.md), global style tokens.
- **Near miss**: A LUAR authorship embedding: called a style representation, but trained to answer "same author?", so `identity-embedding`.
- **Kind**: thing
- **Related**: `identity-embedding`
- **Status**: approved
- **Warrant**: embedding 204 / 76; style vector 21; style token 26
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### identity embedding (`identity-embedding`)

- **Definition**: An identity embedding is a learned vector that encodes who is speaking or writing, used to compare a sample with a person.
- **Scope**: Includes speaker embeddings (ECAPA-TDNN, WavLM features) and authorship embeddings (LUAR). Excludes style embeddings.
- **Aliases**: speaker embedding, authorship embedding, speaker vector, LUAR
- **Example**: [papers/ecapa-tdnn/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/ecapa-tdnn/README.md), ECAPA-TDNN speaker embeddings.
- **Near miss**: A style embedding: encodes how, not who; a reference embedding that leaks the speaker is a style embedding with a fault.
- **Kind**: thing
- **Related**: `speaker-similarity`
- **Status**: approved
- **Warrant**: speaker embedding 40 / 26; authorship embedding (LUAR) in written-evaluation
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### style profile (`style-profile`)

- **Definition**: A style profile is a written description of a person's writing habits put in a language model's prompt.
- **Scope**: Includes LLM-extracted trait lists and evidence-anchored short profiles. Excludes real messages given as few-shot examples.
- **Aliases**: profile, persona description, style description
- **Example**: [papers/personalbench/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/personalbench/README.md), profiles barely repeat between runs.
- **Near miss**: Few-shot examples: his real messages, not a description of them.
- **Kind**: thing
- **Status**: approved
- **Warrant**: profile 111 / 32
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### few-shot example (`few-shot-example`)

- **Definition**: A few-shot example is a real message of the person placed in a language model's prompt to show their writing.
- **Scope**: Includes random, topic-matched and situation-matched examples, and negatives (his rejections with reasons). Excludes messages used to fine-tune.
- **Aliases**: in-context example, example message, shot
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), §1, prompting.
- **Near miss**: A retrieved item: also placed in the prompt, but chosen by a search over the archive; an example chosen that way is both.
- **Kind**: thing
- **Related**: `retrieval`
- **Status**: approved
- **Warrant**: few-shot, in-context 68 / 24; example 189 (all senses)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### retrieval (`retrieval`)

- **Definition**: Retrieval is a step that chooses items from a person's archive by a search and puts them in a language model's prompt.
- **Scope**: Includes BM25 and embedding search, RAG, and situation-matched retrieval (medium, relationship, intent). Excludes putting the whole archive in a long context.
- **Aliases**: RAG, retrieval-augmented generation
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), §2, retrieval and long context.
- **Near miss**: Long context: every message goes in, nothing is chosen.
- **Kind**: happening
- **Related**: `few-shot-example`
- **Status**: approved
- **Warrant**: retriev-, RAG 160 / 25
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### held-out set (`held-out-set`)

- **Definition**: A held-out set is a body of real data set aside before any training or selection, used only to test.
- **Scope**: Includes held-out takes chosen by text and session, held-out messages on a chronological, thread-grouped split, and intelligibility lists. Excludes data used as a reference clip, prompt or training data.
- **Aliases**: test set, eval set, held-out takes
- **Example**: [spoken-acquisition.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-acquisition.md), "freeze the held-out set first".
- **Near miss**: A benchmark: a published test set for comparing models, not his own data.
- **Kind**: thing
- **Related**: `leakage`
- **Status**: approved
- **Warrant**: held-out 105 / 70; split 96; test set 47
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### leakage (`leakage`)

- **Definition**: Leakage is a fault in which test data, or information from it, reaches training, references or prompts.
- **Scope**: Includes random splits that put the same thread in both halves, prompts that contain the real message's first sentence, and active learning that selects from the held-out set. Excludes a model leaking personal details (`memorisation`).
- **Aliases**: data leakage, contamination, test leakage
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-evaluation.md), §2, leakage and splits.
- **Near miss**: Memorisation: training text coming out of the model, a privacy fault, not a test fault.
- **Kind**: happening
- **Related**: `held-out-set`
- **Status**: approved
- **Warrant**: leak- 79 / 36
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### listening test (`listening-test`)

- **Definition**: A listening test is a test in which people listen to clips and rate or compare them.
- **Scope**: Includes MOS, CMOS, SMOS, MUSHRA, ACR, DCR and CCR tests, and Jonathan's own blind tests. Excludes text read and judged by people (a pairwise judgement can be either).
- **Aliases**: MOS test, subjective test, human evaluation, MUSHRA
- **Example**: [spoken-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-evaluation.md), wording and scale move MOS.
- **Near miss**: DNSMOS: predicts a listening-test score, but no one listens; it is an automatic metric.
- **Kind**: happening
- **Status**: approved
- **Warrant**: listener 178; MOS 189; CMOS 44; MUSHRA 39
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed). 2026-12-24 Kind corrected from thing to happening: it is held, and its two children are happenings (T5).

### pairwise judgement (`pairwise-judgement`)

- **Definition**: A pairwise judgement is a judgement in which a person or model chooses the better of two outputs rather than scoring one.
- **Scope**: Includes A/B tests with ties, forced choice, CCR, and Elo over pairwise votes, by Jonathan, listeners or an LLM judge. Excludes absolute ratings (ACR, MOS).
- **Aliases**: A/B test, forced choice, pairwise comparison
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-evaluation.md), pairwise beats independent scores.
- **Near miss**: A MUSHRA trial: all versions side by side, but each is rated on a scale.
- **Kind**: happening
- **Status**: approved
- **Warrant**: A/B, pairwise, forced-choice 124 / 54
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### automatic metric (`automatic-metric`)

- **Definition**: An automatic metric is a score computed by a program or model from outputs, without a person judging.
- **Scope**: Includes WER and CER, speaker similarity, UTMOS, DNSMOS, LUAR, BLEU, BERTScore, MAUVE and AI-text detectors. Excludes LLM judges, which are asked a question in words (`llm-judge`).
- **Aliases**: metric, objective metric, automatic score
- **Example**: [spoken-dataset-qa.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-dataset-qa.md), automatic checks and their limits.
- **Near miss**: An LLM judge: also a model, but it answers a question in words.
- **Kind**: thing
- **Facet**: `judge` (stage 2 value, candidate)
- **Status**: approved
- **Warrant**: metric 151 / 62; WER 247
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### reward (`reward`)

- **Definition**: A reward is an automatic score used to train a model or to choose among its outputs, rather than to report how good they are.
- **Scope**: Includes rewards in reinforcement learning (GRPO on CER and likelihood), verifiers in inference-time search (emotion2vec, Whisper, WavLM in Llasa), reward models trained on preferences, and scores from an LLM or audio LLM used as AI feedback (RLAIF). Excludes the same score reported as a result (`automatic-metric`, `llm-judge`), and Jonathan's own choices (`preference-data`).
- **Aliases**: reward model, reward signal, verifier (in search), AI feedback
- **Example**: [papers/no-verifiable-reward-prosody/README.md](https://github.com/jburnhams/voice-research/blob/5af9937/papers/no-verifiable-reward-prosody/README.md), GRPO on CER flattened prosody.
- **Near miss**: An automatic metric: the same program can be both, but a metric reports and a reward steers. When one model is both, gains are partly on that model (Llasa pushed SIM above real recordings), so a reward is never also the metric that judges it. A speaker verifier (`speaker-verifier`): a model that checks whether two clips share a speaker; it is a reward only when used to train or choose.
- **Kind**: role
- **Related**: `automatic-metric`, `preference-data`, `leakage`
- **Status**: candidate
- **Warrant**: reward 111 / 35; verifier 76 / 26 (both senses); reward model 10 / 6
- **History**: 2026-11-28 added (candidate) after the research update at voice-research `5af9937` (39 new sources).

### speaker similarity (`speaker-similarity`)

- **Definition**: Speaker similarity is an automatic metric that scores how close two clips' identity embeddings are.
- **Scope**: Includes SIM, SIM-o, SECS and SS, which differ by speaker verifier (`speaker-verifier`) and cannot be compared across papers. Excludes SMOS, a listening test of similarity.
- **Aliases**: SIM, SECS, SS, cosine similarity
- **Example**: [spoken-teachers.md](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-teachers.md), "similarity scores disagree with listeners".
- **Near miss**: SMOS: listeners rate similarity; a person judges.
- **Kind**: thing
- **Broader**: `automatic-metric`
- **Related**: `identity-embedding`, `speaker-verifier`
- **Status**: approved
- **Warrant**: speaker similarity, SIM, SECS, SS 190 / 45
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### LLM judge (`llm-judge`)

- **Definition**: An LLM judge is a role of a language model that is asked to rate or compare outputs.
- **Scope**: Includes pairwise and absolute judges, audio language models judging speech, judges given examples (TICL), and critics in refinement loops when their score is used. Excludes automatic metrics and the model that generated the output judging itself without a separate call.
- **Aliases**: LLM-as-a-judge, LLM rater, LLM evaluator, judge model
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-evaluation.md), LLM judges: position bias and self-preference.
- **Near miss**: A critic in refinement: also an LLM rating output, but its job is to improve the draft, so it is part of `generation` unless its score is reported.
- **Kind**: role
- **Facet**: `judge` (stage 2 value, candidate)
- **Matches**: broadMatch `prompts:second-model`
- **Status**: candidate
- **Warrant**: judge 264 / 34; LLM-as-a-judge
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed). 2026-11-28 redefine (clarified, stage 2 revision pass): audio language models judging speech named in the scope; back to candidate for the stage-2 name test (M8).

### calibration (`calibration`)

- **Definition**: Calibration is a check of an automatic metric on Jonathan's own data before it is trusted.
- **Scope**: Includes the same-author ceiling (his held-out data against his other data), the cross-author floor (his correspondents or other speakers) and positive and negative controls. Excludes the calibration of a confidence score inside a model.
- **Aliases**: metric calibration, ceiling and floor
- **Example**: [written-evaluation.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-evaluation.md), "What we conclude" 2.
- **Near miss**: A baseline: a system to beat, not a check that the measure works.
- **Kind**: happening
- **Related**: `automatic-metric`
- **Status**: approved
- **Warrant**: ceiling, floor 75 / 25; calibrat-
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### eval (`eval`)

- **Definition**: An eval is a set of tasks with scoring that measures how well a model does a kind of work.
- **Scope**: Includes the repo's own experiment protocols with a fixed test set and measures. Excludes one-off checks on takes (`preparation`).
- **Aliases**: evaluation suite, test protocol
- **Example**: [voice-design/experiments.md](https://github.com/jburnhams/voice-research/blob/d02cddc/voice-design/experiments.md), the experiment plan.
- **Near miss**: A benchmark: an eval published for comparing models.
- **Kind**: thing
- **Matches**: exactMatch `prompts:eval`
- **Status**: approved
- **Warrant**: eval- 340 / 122 (evaluation, eval set)
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### benchmark (`benchmark`)

- **Definition**: A benchmark is an eval published for comparing models across groups.
- **Scope**: Includes Seed-TTS-eval, CV3-eval, LaMP and TSTBench. Excludes the project's own held-out set.
- **Aliases**: benchmark suite
- **Example**: [papers/tstbench/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/tstbench/README.md), TSTBench.
- **Near miss**: A held-out set: his own data, never published.
- **Kind**: thing
- **Broader**: `eval`
- **Matches**: exactMatch `prompts:benchmark`
- **Status**: approved
- **Warrant**: benchmark 94 / 42
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### baseline (`baseline`)

- **Definition**: A baseline is a role of a system or method that a new one must beat in a comparison.
- **Scope**: Includes a fixed phonetic script, random few-shot prompting, Pocket TTS with his reference clip, and a neutral-only student. Excludes the real take or message used as a reference.
- **Aliases**: control condition, comparison system
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), "baselines that must be in the matrix".
- **Near miss**: His real take as MUSHRA's hidden reference: the target, not a competitor.
- **Kind**: role
- **Status**: approved
- **Warrant**: baseline 156 / 82
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### watermark (`watermark`)

- **Definition**: A watermark is a signal hidden in generated audio or text that a detector can later read to show it was generated.
- **Scope**: Includes AudioSeal and WavMark, and a codec round trip that strips them. Excludes provenance records kept outside the output (manifests).
- **Aliases**: audio watermark, provenance mark
- **Example**: [papers/audioseal/README.md](https://github.com/jburnhams/voice-research/blob/d02cddc/papers/audioseal/README.md), AudioSeal.
- **Near miss**: A dataset manifest: records where data came from, but outside the audio.
- **Kind**: thing
- **Status**: approved
- **Warrant**: watermark 42 / 9; provenance 15
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

### memorisation (`memorisation`)

- **Definition**: Memorisation is a fault in which a trained model stores parts of its training text and can reproduce them.
- **Scope**: Includes verbatim extraction, recovery of masked names and leakage of correspondents' personal details. Excludes test data reaching training (`leakage`).
- **Aliases**: memorization, training-data extraction, PII leakage
- **Example**: [written-methods.md](https://github.com/jburnhams/voice-research/blob/d02cddc/written-methods.md), §5, privacy when training on a private archive.
- **Near miss**: Leakage: a fault in the test design, not a privacy fault of the model.
- **Kind**: happening
- **Status**: approved
- **Warrant**: memori- 43 / 9; PII
- **History**: 2026-11-27 added. 2026-11-27 approved (stage 1 round 1 and name test passed).

