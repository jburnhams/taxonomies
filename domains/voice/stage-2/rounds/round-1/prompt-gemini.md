# Rater prompt: voice taxonomy, stage 2 (evaluation area), round 1

You are classifying 40 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the evaluation area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- in_area: `yes` if the item is about judging how close the output is (`evaluation`, defined below): listening tests, LLM judges, automatic metrics, held-out sets, splits, leakage, how a test is run and what a result may decide. `no` if another area fits better: a model or method that produces the voice is `generation` (even when its paper reports scores, unless the item's point is the scores' method); watermarks, privacy and licences are `governance`; a quality check on Jonathan's own takes before training is `preparation`. If `no`, still answer the other three with the closest values.
- component: the part of an evaluation that would have to change to change the item. What is judged (the items, held-out sets, splits, leakage, test cases, the real takes used as references): `test-material`. Whether a judge or metric can be trusted (agreement with people, biases, blind spots, calibration): `judge-quality`. How the judgement is asked for and reported (question wording, scale, pairing and order, ties, numbers of raters and items, statistics): `procedure`. What a result is allowed to decide (accept a take, compare checkpoints, choose a teacher, a milestone, the primary outcome, a reported claim): `use`. A bias found in a judge is `judge-quality`; a rule that corrects for it (show both orders) is `procedure`.
- judge: the judge whose verdict the item is about. Jonathan himself: `jonathan`. Other people: `listeners`. A language model or audio language model asked in words: `llm-judge`. A program or model that computes a score (including MOS predictors such as UTMOS, speaker verifiers, authorship embeddings used as scores): `automatic-metric`. Only if the item holds whoever judges (a held-out set or leakage rule, a statistics rule): `any-judge`.
- reference: what the output is compared with. Nothing, judged on its own (MOS, naturalness predictors, AI-text detectors, a classifier that only describes the output): `alone`. Another system's or checkpoint's output (A/B between systems, Elo, CMOS): `other-output`. Real human speech or writing, usually Jonathan's (speaker similarity to his take, the hidden reference, authorship against his messages, A/B against his real take, held-out real data): `real-reference`. What the output was asked to be (the requested style, an accent word list, an instruction, the words of the text): `request`.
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
- **Scope**: Includes pairwise and absolute judges, judges given examples (TICL), and critics in refinement loops when their score is used. Excludes automatic metrics and the model that generated the output judging itself without a separate call.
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
er01,"LoRP-TTS: Low-Rank Personalized Text-To-Speech: A per-prompt LoRA (r = α = 16, 100 optimiser steps on the one ~3 s prompt clip) raised speaker similarity of a Voicebox-style zero-shot model by ""up to 30pp"" on noisy, expressive or spontaneous prompts, and fine-tuning on all of a speaker's 2 h of mixed-quality found audio was worse than on one sample (§4, Fig.",papers/lorp-tts/
er02,"[Evaluating a written voice / Authorship embeddings (LUAR and relatives)] They drift with time: F1 0.90 within a year falls to 0.69 after nine to ten years (avshift); function-word and POS bigrams and punctuation habits are the most stable features, length and character 4-grams the least.",written-evaluation.md
er03,"HiFi-GAN: Generative Adversarial Networks for Efficient and High Fidelity Speech Synthesis: Multi-period discriminators make GAN vocoders near-human (V1 MOS 4.36 vs 4.45 for recordings), and the same discriminators train a 0.92M-parameter generator (V2, MOS 4.23, 9.7x real time on a laptop CPU); fine-tuning the vocoder on the acoustic model's own predicted mels lifts end-to-end MOS from 3.91 to 4.18.",papers/hifigan/
er04,"Beyond Naturalness: Probing Automated Text-To-Speech Evaluators on Linguistically Grounded Dimensions: On 860 synthetic utterances with injected errors in 10 linguist-labelled dimensions, MOS predictors (UTMOSv2, DNSMOS-Pro, NISQA, Audiobox Aesthetics) catch glitches and speech-rate changes but are blind to wrong phonemes and wrong lexical stress (AUROC ...",papers/beyond-naturalness/
er05,"[Evaluating a written voice / 3. What we conclude] Content fidelity gated by an LLM judge checked on a fact-perturbation set (one fact substituted, deleted or added in his real mail); never BLEU.",written-evaluation.md
er06,"Theory-Grounded Evaluation Exposes the Authorship Gap in LLM Personalization: This is the same experiment as PersonalBench (same author, corpus, 50 authors, 1,000 generations, identical numbers), reframed as an argument that only a theory-grounded metric with a calibrated floor and ceiling (LUAR) can be trusted; count it once.",papers/authorship-gap-theory/
er07,[Evaluating a written voice / 2. Leakage and splits] Topic-matched examples hurt imitation (Enron top-5 attribution 69.3 → 36.0) (catch-me-if-you-can).,written-evaluation.md
er08,"ITU-T Recommendation P.808: Subjective evaluation of speech quality with a crowdsourcing approach: P.808 moves P.800's ACR, DCR and CCR tests online: workers pass a qualification job (hearing, language, device), a training job that expires, and short rating jobs of 5–15 stimuli with a headphone check, a fixed volume, and gold and trapping questions; it ...",specs/itu-p808/
er09,"LibriTTS: A Corpus Derived from LibriSpeech for Text-to-Speech: Splitting audiobooks at sentence boundaries, keeping punctuation, case and neighbouring sentences, and dropping any sentence whose ASR transcript is not an exact match or whose SNR is below 20 dB loses about 40% of LibriSpeech but gives better TTS (MOS 4.39 ...",papers/libritts/
er10,[Evaluating a written voice / 2. Leakage and splits] Random splits overstate: LaMP's best ROUGE-1 falls from 0.586 to 0.547 under a time split (lamp); Panza used a random 80/20 split (panza-arxiv).,written-evaluation.md
er11,"tiny-voca (Hugging Face model card): A 4.5M-parameter FastSpeech-2-style model with a 25,862-parameter source-filter waveform head, trained from scratch on 17.6 h of Qwen3-TTS audio for two designed voices, reaches Whisper WER equal to its teacher's recordings and ranks 5th and 7th on the Open ...",repos/tiny-voca-model-card/
er12,"[Evaluating the spoken voice / What we conclude] Fixed protocol: question wording, scale, number of clips and listeners written in the experiment before it runs; report confidence intervals per condition.",spoken-evaluation.md
er13,"Recommendation ITU-R BS.1534-3: Method for the subjective assessment of intermediate quality level of audio systems (MUSHRA): MUSHRA shows every version of a 10 s excerpt side by side: the open reference, a hidden copy of it, a 3.5 kHz and a 7 kHz low-pass anchor, and up to 9 systems.",specs/itu-bs1534/
er14,[Evaluating the spoken voice / 2025–2026 additions: audio LLM judges (read 2026-11-28 in full)] What they miss. MOS predictors do not detect phoneme or stress errors (AUROC 0.41–0.61); audio LLM judges miss most prosodic and paralinguistic errors unless given a schema and the transcript; Audiobox CE and PQ correlate negatively with speaker consistency (beyond-naturalness).,spoken-evaluation.md
er15,"Qwen3-TTS Technical Report: An Apache-2.0 family (0.6B and 1.7B) that clones from about 3 seconds and reports the best English zero-shot WER on Seed-TTS test-en (1.24) and English SIM 0.83 on its multilingual set, but in the released checkpoints cloning and instruction control live in ...",papers/qwen3-tts/
er16,"QLoRA: Efficient Finetuning of Quantized LLMs: Storing the frozen base model in a 4-bit ""NormalFloat"" format and training LoRA adapters on every linear layer in 16-bit matches 16-bit LoRA and full fine-tuning on the benchmarks tested, so a 7B model trains in about 5–7 GB and a 33B model on a 24 GB card; ...",papers/qlora/
er17,"[Evaluating a written voice / AI-text detectors] They invert on personalised text: AUROC falls from above 85% to 32–48%, Fast-DetectGPT from 98.8 to 8.7 (stylobench-feature-inversion). Not an authenticity score.",written-evaluation.md
er18,"Expressive Prompting: Improving Emotion Intensity and Speaker Consistency in Zero-Shot TTS: For a zero-shot cloning teacher, which of the speaker's own emotional clips is used as the reference prompt changes emotion strength and speaker similarity a lot, and the best prompts differ by teacher model: a training-free filter (pitch mean/variance ...",papers/arxiv-2409.18512/
er19,"[Evaluating the spoken voice / Evidence] Per-clip ratings are noisy: about 0.5 correlation between two P.808 runs per clip, above 0.9 per condition (dnsmos).",spoken-evaluation.md
er20,"When Writing Style Drifts: Benchmarking Authorship Verification under Distribution Shifts in Genre, Time and the AI-Era (AVShift): Verifying that two texts share an author gets steadily worse as the time between them grows (reviews: F1 0.90 within a year to 0.69 after 9–10 years, with a visible drop after the first year), and cross-genre verification needs training data that mixes genres; there was no measurable ""AI-era"" shift.",papers/avshift/
er21,"EmoKnob: Enhance Voice Cloning with Fine-Grained Emotion Control: In a cloning model's speaker-embedding space, the normalised difference between one speaker's emotional and neutral clip is a reusable ""emotion direction""; adding α (0.4) times it to any speaker's embedding conveys the emotion while keeping ECAPA similarity ...",papers/emoknob/
er22,[Evaluating a written voice / LLM judges] Position bias: verdicts flip on swapping order for 46.3% (GPT-4) to 82.5% (ChatGPT) of items (not-fair-evaluators); order consistency 42% on writing (mt-bench-judge). Explanation-first plus both orders lifts accuracy 52.7% to 62.5%; adding human review of the 20% most uncertain reaches 73.8%.,written-evaluation.md
er23,"No Verifiable Reward for Prosody: Toward Preference-Guided Prosody Learning in TTS: On a single-speaker LLM TTS (Llasa-1B fine-tuned on 18 h of one woman's speech), GRPO with CER and likelihood rewards gives the lowest CER (2.20%) but the worst listener ELO (753.7, monotone prosody), while two rounds of iterative DPO on only 200 human ...",papers/no-verifiable-reward-prosody/
er24,"[Evaluating a written voice / 2024–2026 additions (read 2026-11-28 in full)] Edit distance is a free online measure, with the share of drafts sent unedited (prelude-cipher).",written-evaluation.md
er25,"Robust Speech Recognition via Large-Scale Weak Supervision: Whisper is a strong zero-shot English transcriber (close to professional humans on varied audio), but the paper never measures how accurate its timestamps are, and its WER only means something after its text normaliser, which deletes fillers and turns British spellings into American ones.",papers/whisper/
er26,"RVCBench: Benchmarking Robustness of Voice Cloning Across Modern Audio Generation Models: Across 18 open voice-cloning systems and 14,370 items, speaker similarity rises and spectral distortion falls as the reference clip grows from a few seconds to about 8–12 s and then levels off; long text, noisy or multi-speaker reference clips, odd text ...",papers/rvcbench/
er27,"[Evaluating a written voice / Humans, and which question to ask] Pairwise judgements beat independent scores, for humans and LLMs: a TICL judge given five examples picked the real author 89.5% of the time against 55% for a 1–5 rating (ticl); Apple's study reached the same conclusion for LLM judges (evaluating-evaluators, abstract only).",written-evaluation.md
er28,"Streaming sequence-to-sequence learning with delayed streams modeling: For synthetic data, the useful evidence here is that a student trained on 2.5 million hours of Whisper pseudo-labels beat its teacher (WER 7.1 vs 8.1 before any real-label fine-tune, 6.4 after), and that 22k hours of TTS-generated dialogue were mixed into ASR ...",papers/kyutai-dsm/
er29,"[Evaluating the spoken voice / Evidence] Templates: Matcha-TTS used 80 Prolific listeners and 800 ratings per condition for about £240 (matcha-tts); StyleTTS 2 used at least 20 raters, over 50 samples and attention checks (styletts2).",spoken-evaluation.md
er30,"The T05 System for the VoiceMOS Challenge 2024: Transfer Learning from Deep Image Classifier to Naturalness MOS Prediction of High-Quality Synthetic Speech (UTMOSv2): UTMOSv2 fuses an ImageNet EfficientNetV2 on mel-spectrograms with wav2vec 2.0 features and was first or second on every metric of VoiceMOS 2024's ""zoomed-in"" track (only the best-rated systems of the BVCC set, which are mostly 2008–2020 challenge systems), ...",papers/utmosv2/
er31,"IndexTTS (repository README, IndexTTS-2.5 era): IndexTTS-2.5 (0.8B) keeps IndexTTS2's separate speaker and emotion prompts, adds CMU-phoneme pronunciation control and speed control, and on CV3-Eval English scores WER 3.89 / SS 67.79 (RL variant) against Qwen3-TTS 1.7B at 5.06 / 67.17; all under the bilibili Model Use License, not an open licence.",repos/index-tts/
er32,"[Evaluating a written voice / Stylometric features] Function-word cosine barely separates authors (ceiling 0.742 vs floor 0.695) (authorship-gap-theory); character n-grams, punctuation, LIWC and POS are near chance on single sentences in a content-controlled test (stel). Useful as descriptive diagnostics over many messages, not as a gate.",written-evaluation.md
er33,"WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing: WavLM Large features under an ECAPA-TDNN head cut VoxCeleb1 EER to 0.38% (from ECAPA's own 1.01%), and speaker information sits in its lower and middle layers; this ""WavLM + ECAPA"" verifier is the kind of model behind the speaker-similarity numbers TTS papers ...",papers/wavlm/
er34,"[Evaluating a written voice / Authorship embeddings (LUAR and relatives)] They need several messages: one post AUC 0.76, five posts 0.96 on blogs (personalbench); single Reddit comments ""fail to coalesce"", 16 posts reach EER about 0.13 (account-linking).",written-evaluation.md
er35,"Matcha-TTS: A Fast TTS Architecture with Conditional Flow Matching: An 18.2M-parameter acoustic model trained with optimal-transport flow matching speaks well in 2 to 4 ODE steps (MOS 3.77 at 4 steps vs VITS 3.71 and FastSpeech 2 3.29, WER 2.15%) and needs only 4.8 GiB to train, the least of all systems compared; a ...",papers/matcha-tts/
er36,"AdaSpeech: Adaptive Text to Speech for Custom Voice: With 20 sentences (about 1 minute) of a new speaker, adapting only the speaker embedding plus speaker-conditioned layer-norm scale/bias in the decoder (1.2M trainable, 4.9K stored per voice) matched fine-tuning the whole 14.1M-parameter decoder (MOS 3.39 vs ...",papers/adaspeech/
er37,"[Evaluating a written voice / Authorship embeddings (LUAR and relatives)] Prompting moves LUAR similarity only from 0.484 to 0.508, below the cross-author human floor of 0.626 (ceiling 0.756) (personalbench; authorship-gap-theory is the same experiment, counted once).",written-evaluation.md
er38,"When Fine-Tuning Fails and when it Generalises: Role of Data Diversity and Mixed Training in LLM-based TTS: LoRA fine-tuning of a 0.5B LLM-based TTS (NeuTTS on Qwen2.5-0.5B) on one speaker raises speaker similarity (0.732 → 0.818) but lowers DNS-MOS for some speakers, which the authors tie to low energy variability in the training data, while the training loss keeps falling: loss does not tell you the clone is getting worse.",papers/neutts-finetune-diversity/
er39,"[Evaluating a written voice / 3. What we conclude] Splits grouped by thread and chronological, frozen before any profile or index is built (the existing design, written design spec §6, is consistent with all of this).",written-evaluation.md
er40,"Vocos: Closing the Gap between Time-Domain and Fourier-Based Neural Vocoders for High Quality Audio Synthesis: Predicting STFT magnitude and phase at frame rate and upsampling with an inverse FFT, instead of transposed convolutions, gives HiFi-GAN-level or better quality (MOS 3.62 vs 3.54, ground truth 3.81) at about 29 times HiFi-GAN's CPU throughput (169.6x vs 5.8x real time) at the same 13.5M size.",papers/vocos/
```
