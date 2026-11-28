# Rater prompt: voice taxonomy, stage 2 (evaluation area), round 2

You are classifying 30 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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
- **component**: Which part of an evaluation is it about? Values: `procedure`, `test-material`, `judge-quality`, `use`
- **judge**: Who or what gives the verdict? Values: `any-judge`, `llm-judge`, `jonathan`, `automatic-metric`, `listeners`
- **reference**: What is the output set against? Values: `request`, `real-reference`, `alone`, `other-output`

## Definitions of the values

### automatic metric (`automatic-metric`)

- **Definition**: An automatic metric is a score computed by a program or model from outputs, without a person judging.
- **Scope**: Includes WER and CER, speaker similarity, UTMOS, DNSMOS, LUAR, BLEU, BERTScore, MAUVE and AI-text detectors. Excludes LLM judges, which are asked a question in words (`llm-judge`).
- **Aliases**: metric, objective metric, automatic score
- **Near miss**: An LLM judge: also a model, but it answers a question in words.
- **Kind**: thing

### real reference (`real-reference`)

- **Definition**: Real reference is a reference value for a judgement of an output against real human speech or writing.
- **Scope**: Includes speaker similarity to his real take, the hidden reference in MUSHRA, authorship against his corpus, held-out real data, and another author's real text when a metric's method is the point. Excludes what was asked for (`request`).
- **Aliases**: reference-based
- **Near miss**: Request: a word list he chose is what was asked; his recording of it is the real reference.
- **Kind**: property

### request (`request`)

- **Definition**: Request is a reference value for a judgement of an output against what it was asked to be.
- **Scope**: Includes identifying the requested style, the accent word list, instruction following, and WER against the text it was asked to say. Excludes his real take of the same text (`real-reference`).
- **Aliases**: requested target
- **Near miss**: Alone: a classifier's label that only describes the output is alone; checked against the requested style, it is request.
- **Kind**: property

### use (`use`)

- **Definition**: A use is a part of an evaluation that is what a result is allowed to decide.
- **Scope**: Includes accepting a take, comparing checkpoints, choosing a teacher, a milestone, the primary outcome, and what may be reported as a claim. Excludes whether the judge is good enough (`judge-quality`).
- **Near miss**: Judge quality: "rank systems well, single clips badly" is judge quality; "never accept a take on it" is use.
- **Kind**: role

### alone (`alone`)

- **Definition**: Alone is a reference value for a judgement of an output on its own, against nothing.
- **Scope**: Includes MOS and ACR, naturalness predictors, AI-text detectors and a classifier describing the output. Excludes a classifier checked against what was asked (`request`).
- **Aliases**: absolute, no reference
- **Near miss**: Other output: CMOS and A/B compare two outputs; MOS rates one alone.
- **Kind**: property

### another output (`other-output`)

- **Definition**: Another output is a reference value for a judgement of an output against another system's or checkpoint's output.
- **Scope**: Includes A/B between systems, Elo, CMOS and pairwise LLM judging. Excludes A/B against his real take (`real-reference`).
- **Near miss**: Real reference: the primary test sets outputs against his own real take, which is a real reference even though it is pairwise.
- **Kind**: property

### listener (`listeners`)

- **Definition**: A listener is a judge who is a person other than Jonathan, rating or comparing outputs.
- **Scope**: Includes crowd and expert listeners and readers, MOS and MUSHRA panels, and people who know him. Excludes Jonathan himself (`jonathan`).
- **Aliases**: raters, readers, human raters, crowd
- **Near miss**: Jonathan: also a person judging, but the one whose voice it is.
- **Kind**: role

### LLM judge (`llm-judge`)

- **Definition**: An LLM judge is a role of a language model that is asked to rate or compare outputs.
- **Scope**: Includes pairwise and absolute judges, audio language models judging speech, judges given examples (TICL), and critics in refinement loops when their score is used. Excludes automatic metrics and the model that generated the output judging itself without a separate call.
- **Aliases**: LLM-as-a-judge, LLM rater, LLM evaluator, judge model
- **Near miss**: A critic in refinement: also an LLM rating output, but its job is to improve the draft, so it is part of `generation` unless its score is reported.
- **Kind**: role

### judge quality (`judge-quality`)

- **Definition**: Judge quality is a part of an evaluation that is whether a judge or metric can be trusted.
- **Scope**: Includes agreement with people at system and clip level, biases, blind spots, and calibration on his data. Excludes how a trusted judge is asked (`procedure`).
- **Near miss**: Use: whether a trusted judge may accept a take is `use`; whether it can be trusted is judge quality.
- **Kind**: property

### Jonathan (`jonathan`)

- **Definition**: Jonathan is a judge who is the person whose voice it is.
- **Scope**: Includes the primary test, his accent word list, "sounds like me", "would you rather send?" and his sense of ownership. Excludes other people who know him (`listeners`).
- **Aliases**: him, the speaker, the author
- **Near miss**: Listeners: also people, but not him; the coverage audit says no source compares the two.
- **Kind**: role

### procedure (`procedure`)

- **Definition**: A procedure is a part of an evaluation that is how a judgement is asked for and reported.
- **Scope**: Includes the question's wording, the scale, pairing and display order, ties, the number of raters and items, and the statistics reported. Excludes which items are judged (`test-material`).
- **Near miss**: Judge quality: a bias found in a judge is judge quality; a rule that corrects for it (both orders) is procedure.
- **Kind**: thing

### test material (`test-material`)

- **Definition**: Test material is a part of an evaluation that is what gets judged: the items, references and splits.
- **Scope**: Includes held-out sets, splits by session and text, leakage rules, test cases, sentence lists and the real takes used as references. Excludes who judges them (`judge-quality`).
- **Near miss**: Procedure: how many items each judge sees is `procedure`; which items they are is test material.
- **Kind**: thing

### any judge (`any-judge`)

- **Definition**: Any judge is a judge value for an item that holds whoever judges.
- **Scope**: Includes held-out set and leakage rules, statistics rules and test-case design that apply to every judge. Excludes an item about one judge's bias.
- **Near miss**: Whole voice: the trait value for an item that names no part; any judge is for an item that names no judge.
- **Kind**: role

## Items

```csv
id,item,from
eh01,"EXPRESSO: A Benchmark and Analysis of Discrete Expressive Speech Resynthesis: Besides parallel read prompts in 7 styles, Expresso had actor pairs improvise dialogues from situational prompts in 25 styles (including sarcastic, sympathetic, whisper, laughing, bored, confused): that yields more natural speech but is harder to classify ...",papers/expresso/
eh02,"[Evaluating a written voice / Humans, and which question to ask] For sociolinguistic reasons the right reference is matched context: style shifts with addressee and power (computational-sociolinguistics, mark-my-words, echoes-of-power), so a draft must be compared with what he wrote to the same kind of person in the same kind of situation.",written-evaluation.md
eh03,"DNSMOS: A Non-Intrusive Perceptual Objective Speech Quality Metric to Evaluate Noise Suppressors: DNSMOS ranks noise suppressors well when averaged over a whole test set (SRCC 0.94 with P.808 MOS), but per clip human ratings are so noisy that two P.808 runs of the same clips correlate only about 0.5, and on emotional speech its rank correlation falls to ...",papers/dnsmos/
eh04,"[Evaluating a written voice / 3. What we conclude] Calibrate every automatic metric on his corpus first: same-author ceiling (his held-out messages vs his other messages, same medium and recipient class), cross-author floor (his correspondents' messages in the same threads), split by medium and by time gap.",written-evaluation.md
eh05,"How Well Do LLMs Imitate Human Writing Style?: The headline ""99.9% style match"" is measured with a verifier whose ""same-author"" pairs are two halves of the same essay, and whose imitation tests compare the output to the very essay it was anchored on, so it measures same-document similarity more than authorship; treat the imitation numbers as not evidence for us.",papers/llms-imitate-style/
eh06,"PAN: shared tasks on digital text forensics and stylometry: PAN still runs authorship tasks every year, and its 2027 list includes Authorship Verification Efficiency, Impostor Generation, Digital Doppelganger Detection and Generative AI Authorship Detection, which are the tasks closest to evaluating a personal writing clone; none of their details are on this page.",specs/pan-shared-tasks/
eh07,[Evaluating a written voice / 2. Leakage and splits] A model prompt that contains the first sentence of the real message raises the same-author rate from 22% to 50% (personalbench); llms-imitate-style is not evidence because its model prompts reuse paragraphs of the reference.,written-evaluation.md
eh08,"LongLaMP: A Benchmark for Personalized Long-form Text Generation: For email completion, retrieving four of the sender's own past emails into a 7B model's prompt nearly doubles ROUGE-1 (0.177 → 0.349), by far the largest gain of the four long-form tasks; but the input already contains 20–30% of the target email and scoring ...",papers/longlamp/
eh09,[Evaluating a written voice / Content fidelity] BLEU (−0.13) and BERTScore (0.11) do not track human judgements of kept meaning on adversarial pairs; a 70B LLM judge does (0.78) (mind-the-style-gap). BLEU and perplexity rank fine-tuned style-transfer systems best while humans rank prompted GPT-4 best (tstbench).,written-evaluation.md
eh10,"When Personalization Tricks Detectors: The Feature-Inversion Trap in Machine-Generated Text Detection: Machine-text detectors that score 85%+ AUROC on general text fall to 32–48% (worse than chance) on text from small models fine-tuned on one author, because the cue they rely on (machine text is less diverse) flips under personalisation; a detector score is not an authenticity measure for a personal voice clone.",papers/stylobench-feature-inversion/
eh11,"Iterative Critique-Refine Framework for Enhancing LLM Personalization (PerFine): A critic model given the same retrieved user samples gives feedback on tone, vocabulary, sentence structure and topic, the generator revises, and the critic keeps the better of old and new draft (""knockout""); over 3–5 rounds this lifts an LLM-judge score by ...",papers/perfine/
eh12,"[Evaluating the spoken voice / What we conclude] Diagnostics beside it: WER (en-GB normaliser), calibrated similarity, F0/rate/pause distributions per style against his, real-time factor and size; and a watermark on every generated clip that leaves the machine.",spoken-evaluation.md
eh13,"Meta Audiobox Aesthetics: Unified Automatic Quality Assessment for Speech, Music, and Sound: A WavLM-style predictor gives four 1–10 scores (Production Quality, Production Complexity, Content Enjoyment, Content Usefulness) instead of one MOS; for speech its Content Enjoyment tracks MOS (utterance PCC 0.775 on VMC22, 0.767 out of domain vs UTMOSv2's ...",papers/audiobox-aesthetics/
eh14,[Evaluating a written voice / LLM judges] Length: GPT-4 judges prefer longer text (dpo); LLM rewrites run 17.75–23.1% longer than human text (tstbench).,written-evaluation.md
eh15,"Residual Adapters for Few-Shot Text-to-Speech Speaker Adaptation: With a frozen 89M backbone trained on 243 h from 31 professional speakers, tiny residual adapters (0.1M parameters, 0.1%) in the decoder gave the same naturalness from 1, 5 or 30 minutes of a new neutral US speaker (MOS 4.42–4.46 female, 4.46–4.51 male, Table ...",papers/residual-adapters-tts/
eh16,"A Survey on LLM-as-a-Judge: In the authors' own test, the common fixes did not all help: asking a judge for an explanation lowered GPT-3.5's agreement and its length-bias accuracy (68.78% to 48.97%), averaging or best-of-5 scores did not help, and only swapping positions plus majority ...",papers/llm-judge-survey/
eh17,[Evaluating the spoken voice / Evidence] Long-form and pairs: Kyutai rates the first and last 30 s of long passages and uses Elo over pairwise similarity votes (kyutai-dsm).,spoken-evaluation.md
eh18,"AudioJudge: Understanding What Works in Large Audio Model Based Speech Evaluation: GPT-4o-Audio and Gemini-2.5-Flash as pairwise speech judges reach 0.91–0.93 Spearman with human system preferences, but on low-level traits (pronunciation, speaking rate, same speaker or not) GPT-4o-Audio stays well below two human annotators (best 66.9% ...",papers/audiojudge/
eh19,"[Evaluating the spoken voice / 2025–2026 additions: audio LLM judges (read 2026-11-28 in full)] Pairwise judges rank systems, not clips. Gemini 2.5 Pro as a pairwise judge ranks systems in line with humans (Spearman 0.905; human agreement α 0.507) on LLM-grown hard cases, at about USD 50 per system (emergenttts-eval).",spoken-evaluation.md
eh20,"RLAIF-SPA: Structured AI Feedback for Semantic-Prosodic Alignment in Speech Synthesis: GRPO on only 1,000 LibriSpeech sentences, rewarded by Whisper WER (weight 0.3) plus an audio LLM's (Qwen2-Audio) check that the speech matches four labels GPT-4o inferred from the text (Structure, Emotion, Speed, Tone; weight 0.7), takes its ...",papers/rlaif-spa/
eh21,"Mitigating Self-Preference by Authorship Obfuscation: Swapping two words for synonyms makes a judge worse at recognising its own answer and less likely to back its own wrong answers; but rewriting the rival answer into the judge's own style makes self-preference worse, because once style is gone the judge favours the answer it agrees with.",papers/self-preference-obfuscation/
eh22,[Evaluating a written voice / 3. What we conclude] Aggregate authorship scores over five or more messages per condition.,written-evaluation.md
eh23,"Singlish, Can or Not? Fine-Tuning and Evaluating Zero-Shot TTS for Singapore English: Off-the-shelf zero-shot cloning keeps a Singaporean speaker's timbre but flattens the accent toward generic English; fine-tuning Chatterbox on 50 Singlish speakers raises accent-embedding similarity from 0.511 to 0.638 (and 0.470 to 0.562 for unseen ...",papers/singlish-zero-shot-tts/
eh24,"[Evaluating the spoken voice / Evidence] Standards: P.800 ACR, DCR and CCR, sessions of 20 minutes or less (itu-p800); P.808 asks at least 8 ratings per stimulus, about 96 votes per condition, gold and trap questions, and recommends CCR for close systems (itu-p808); MUSHRA uses a hidden reference and anchors, at most 12 stimuli per trial, ...",spoken-evaluation.md
eh25,"Effect of Acting Experience on Emotion Expression and Recognition in Voice: Non-Actors Provide Better Stimuli than Expected: When a non-actor re-enacts an emotional situation from a written context, listeners recognise the emotion as well as they do for trained actors (43% vs 45%, four categories) and judge it more often to be authentic, so a speaker like Jonathan does not need ...",papers/acting-experience-vocal-emotion/
eh26,"Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors: Five random examples get frontier models to pass a trained authorship verifier on email (about 96%) and news, but not on blogs (17–21%) or forums (50–66%); more examples (2 to 10) barely help, and picking topic-similar examples makes it worse.",papers/catch-me-if-you-can/
eh27,"[Evaluating the spoken voice / What we conclude] Expression test: forced-choice style identification plus ""real or generated?"" on matched text, scored with unbiased hit rates; intensity ordering within a style.",spoken-evaluation.md
eh28,"Cross-speaker style transfer for text-to-speech using data augmentation: With 10 hours of the target's neutral speech and zero real expressive speech, voice-converting as little as 1 to 3 hours of other people's conversational speech into the target's voice made a conversational voice whose style similarity rose from about 40 to ...",papers/cross-speaker-style-da/
eh29,"[Evaluating the spoken voice / 2025–2026 additions: audio LLM judges (read 2026-11-28 in full)] Reporting. A lone MOS is meaningless; listeners should be the intended users; loudness-normalise; prefer pairwise; call predictor output ""predicted MOS""; binomial test with Clopper–Pearson interval for A/B (synth-eval-good-practices).",spoken-evaluation.md
eh30,"TinyStyler: Efficient Few-Shot Text Style Transfer with Authorship Embeddings: An 800M T5 conditioned on the mean authorship embedding of 16 of a target author's texts rewrites a sentence into that author's style better than GPT-4 prompted with the same 16 examples (joint score 0.43 vs 0.33, judged by an authorship embedding) and over ...",papers/tinystyler/
```
