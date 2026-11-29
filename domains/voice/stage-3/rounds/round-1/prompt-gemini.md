# Rater prompt: voice taxonomy, stage 3 (generation area), round 1

You are classifying 40 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the generation area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- in_area: `yes` if the item is about the models and methods that produce the voice (`generation`, defined below): teachers, students, voice cloning, fine-tuning, adapters, preference training, synthetic data and augmentation, prompting with examples, retrieval. `no` if another area fits better: a metric, judge or test is `evaluation`; watermarks, privacy and licences are `governance`; markup and style vocabularies are `representation`; checks and labels on his own takes are `preparation`; size, speed and cost for their own sake are `operations`. If `no`, still answer the other two with the closest values.
- method: what the item changes to make the output more his. What the model is given at run time with no training (a reference clip, zero-shot cloning, a style instruction, few-shot examples, retrieval, a style profile, refinement with a critic, search at inference): `input`. Training on target outputs (fine-tuning, adapters, LoRA, partial fine-tuning, training from scratch, distillation): `weights`. Training on choices or scores (DPO, preference optimisation, RL with a reward, learning from edits): `preference`. Making or mixing training data (synthetic data, augmentation, voice conversion, ratios, model collapse, what is kept out of the pool): `data`. The model's design (vocoder, codec, speech tokens, speaker encoder, style inputs, size): `architecture`. A model paper takes the method the item says the model is used with: a zero-shot teacher is `input`; a model the item fine-tunes is `weights`.
- origin: whose speech or text the method uses to sound like a person. Jonathan's real takes or messages, including his takes rearranged (spliced, sped up): `real-data`. Made by a model, including others' speech converted into his timbre: `synthetic-data`. Other people's corpora, speakers, authors or raters: `others-data`. The item is about combining them (ratios, real plus synthetic, keeping some real data): `mixed-data`.
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,in_area,method,origin,note
```

## The area

### generation (`generation`)

- **Definition**: Generation is an area of the work that covers the models and methods that produce speech or text in the voice.
- **Scope**: Includes teachers and students, voice cloning, fine-tuning and adapters, synthetic data and voice conversion, vocoders, and for the written voice prompting with examples, retrieval, refinement and preference training. Excludes how inputs are encoded (`representation`) and judging the result (`evaluation`).
- **Aliases**: synthesis, training, modelling
- **Near miss**: A rule never to put teacher audio in the held-out set: it is about synthetic data, but its job is to protect the test, so it is `evaluation`.
- **Kind**: thing

## The questions and their values

- **in_area**: Is the item about the generation area? Values: `yes`, `no`
- **method**: What does it change to make the output more his? Values: `weights`, `architecture`, `input`, `preference`, `data`
- **origin**: Whose data does it learn from or copy? Values: `synthetic-data`, `mixed-data`, `real-data`, `others-data`

## Definitions of the values

### synthetic data (`synthetic-data`)

- **Definition**: Synthetic data is a body of speech or text that a model generated for training or testing, kept labelled apart from real data.
- **Scope**: Includes teacher audio in his voice, voice-converted audio, pseudo-labels (transcripts made by a model) and generated text. Excludes demonstrations, which are played to coach him and never trained on.
- **Aliases**: teacher data, generated data, augmentation data, pseudo-labels
- **Near miss**: A demonstration: generated audio too, but played to Jonathan as a cue, not used as data.
- **Kind**: thing
- **Related**: `real-data`, `teacher`

### preference (`preference`)

- **Definition**: Preference is a method value for making output more his by training a model on choices or scores.
- **Scope**: Includes DPO and listwise optimisation on preference data, RL with a reward, RLAIF, and learning from his edits. Excludes choices used only to judge (`evaluation`).
- **Aliases**: preference training, post-training
- **Near miss**: Weights: training on his takes as targets; preference training says which of two outputs is better.
- **Kind**: happening

### input (`input`)

- **Definition**: Input is a method value for making output more his by changing what the model is given at run time, with no training.
- **Scope**: Includes reference clips and zero-shot cloning, style instructions, few-shot examples, retrieval, style profiles, refinement and inference-time search. Excludes anything that changes weights (`weights`, `preference`).
- **Aliases**: prompting, conditioning, in-context
- **Near miss**: Weights: the same teacher fine-tuned on 20-30 minutes is weights; given only a reference clip, it is input.
- **Kind**: happening

### weight training (`weights`)

- **Definition**: Weight training is a method value for making output more his by training a model on target outputs.
- **Scope**: Includes fine-tuning, adapters and LoRA, partial fine-tuning, training from scratch and distillation into a student. Excludes training on choices or scores (`preference`).
- **Aliases**: training on targets
- **Near miss**: Preference: DPO also changes weights, but from pairs of choices, not targets.
- **Kind**: happening

### data (`data`)

- **Definition**: Data is a method value for making output more his by making or mixing what the model is trained on.
- **Scope**: Includes synthetic data, augmentation, voice conversion, the real-to-synthetic ratio, model collapse and what is kept out of the training pool. Excludes checks on each take (`preparation`).
- **Aliases**: training data, augmentation
- **Near miss**: Preparation: cleaning and labelling his takes is preparation; making new training audio from them is data.
- **Kind**: happening

### real data (`real-data`)

- **Definition**: Real data is a body of recordings or writing that Jonathan himself produced or sent.
- **Scope**: Includes his takes, unscripted speech, found recordings and sent messages, assisted messages among them (tagged, `assisted-message`). Excludes anything a model made that he did not record or send, even in his voice (`synthetic-data`), and other speakers' corpora.
- **Aliases**: own data, genuine data, human data
- **Near miss**: Voice-converted audio in his timbre: it sounds like him, but a model made it, so it is synthetic data. An assisted message: real data, but tagged and kept out of the reference corpus (`assisted-message`).
- **Kind**: thing
- **Related**: `synthetic-data`

### others' data (`others-data`)

- **Definition**: Others' data is an origin value for speech or text from people other than Jonathan.
- **Scope**: Includes pretraining corpora, other speakers' expressive speech, other authors' style data and generic preference data. Excludes their speech converted into his timbre (`synthetic-data`).
- **Aliases**: other speakers' data, corpora
- **Near miss**: Synthetic data: others' speech voice-converted into his timbre is model-made, so synthetic.
- **Kind**: thing

### architecture (`architecture`)

- **Definition**: Architecture is a method value for making output more his by changing the model's design.
- **Scope**: Includes vocoders, codecs and speech tokens, speaker encoders, style inputs, and model size. Excludes training the same design further (`weights`).
- **Aliases**: model design
- **Near miss**: Operations: model size for speed or cost is operations; size or a style input chosen to sound more like him is architecture.
- **Kind**: thing

### mixed data (`mixed-data`)

- **Definition**: Mixed data is an origin value for an item about combining real, synthetic and others' data.
- **Scope**: Includes the real-to-synthetic ratio, mixed training, keeping some real data to stop model collapse, and real plus teacher data for a student. Excludes an item that uses one kind only.
- **Aliases**: mixed training
- **Near miss**: Both: the modality value for an item that applies to both voices; mixed data is about data from several sources at once.
- **Kind**: thing

## Items

```csv
id,item,from
gr01,"IndexTTS (repository README, IndexTTS-2.5 era): IndexTTS-2.5 (0.8B) keeps IndexTTS2's separate speaker and emotion prompts, adds CMU-phoneme pronunciation control and speed control, and on CV3-Eval English scores WER 3.89 / SS 67.79 (RL variant) against Qwen3-TTS 1.7B at 5.06 / 67.17; all under the bilibili Model Use License, not an open licence.",repos/index-tts/
gr02,"No Verifiable Reward for Prosody: Toward Preference-Guided Prosody Learning in TTS: On a single-speaker LLM TTS (Llasa-1B fine-tuned on 18 h of one woman's speech), GRPO with CER and likelihood rewards gives the lowest CER (2.20%) but the worst listener ELO (753.7, monotone prosody), while two rounds of iterative DPO on only 200 human ...",papers/no-verifiable-reward-prosody/
gr03,[Choosing a teacher: which voice-cloning model makes the synthetic data / Findings that cut across teachers] Similarity scores disagree with listeners.,spoken-teachers.md
gr04,"The AI Ghostwriter Effect: When Users Do Not Perceive Ownership of AI-Generated Text But Self-Declare as Authors: People who published text written by a language model did not feel they owned it, yet when declaring authorship in a free-text field most did not name the AI; personalising the model to them changed neither; editing the AI's text raised their sense of control ...",papers/ai-ghostwriter-effect/
gr05,"Beyond Naturalness: Probing Automated Text-To-Speech Evaluators on Linguistically Grounded Dimensions: On 860 synthetic utterances with injected errors in 10 linguist-labelled dimensions, MOS predictors (UTMOSv2, DNSMOS-Pro, NISQA, Audiobox Aesthetics) catch glitches and speech-rate changes but are blind to wrong phonemes and wrong lexical stress (AUROC ...",papers/beyond-naturalness/
gr06,"[Choosing a teacher: which voice-cloning model makes the synthetic data / What we conclude] Bake-off candidates (revised 2026-11-28, see below): VoxCPM2 (accepts an instruction with a reference clip, Apache-2.0; untested in its report for that combination), Step-Audio-EditX as an editor over the best clone, Chatterbox only as a frozen baseline (retired August 2026), Qwen3-TTS 1.7B Base ...",spoken-teachers.md
gr07,"Show, Don't Tell: Aligning Language Models with Demonstrated Feedback (DITTO): Fewer than 10 of a person's own texts can align a 7B model to them: fine-tune on the texts, then repeatedly sample the model's own outputs and train with DPO that every real text beats every model output; on author benchmarks this beats SFT by 11 points, ...",papers/ditto/
gr08,"Scaling Rich Style-Prompted Text-to-Speech Datasets (ParaSpeechCaps): A 59-tag style vocabulary split into speaker-level ""intrinsic"" tags (deep, husky, nasal, British...) and utterance-level ""situational"" tags (happy, sarcastic, sympathetic, whispered, sleepy...), with written definitions for each, and evidence that even human ...",papers/rich-style-prompted-datasets/
gr09,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / 2025–2026 additions (read 2026-11-28 in full)] Large-margin pairs. Step-Audio-EditX trains on the same text and instruction cloned neutrally and in a style, kept only when a scorer rates the difference ≥6/10 (step-audio-editx). His own parallel blocks are this data, so each styled take gets a margin rating.",spoken-synthetic-augmentation.md
gr10,"Style Tokens: Unsupervised Style Modeling, Control and Transfer in End-to-End Speech Synthesis: A small bank of learned ""style tokens"" (10 by default), trained with no labels from a reference encoder, picks up speed, pitch level, animation and even noise or speaker as separate soft factors; tokens can be selected, scaled (including negative values) and ...",papers/global-style-tokens/
gr11,"SpeechJudge: Towards Human-Level Judgment for Speech Naturalness: On 1,000 held-out pairs of zero-shot TTS output on which every annotator agreed, the best off-the-shelf audio LLM (Gemini-2.5-Flash) picks the more natural clip 69% of the time and UTMOS/DNSMOS 54–58%, while a Qwen2.5-Omni-7B judge trained with Gemini-written ...",papers/speechjudge/
gr12,"[Choosing a teacher: which voice-cloning model makes the synthetic data / What we conclude] Measures: his blind pairwise choice per style against his real take, a British-accent listening check (targeted words: BATH/TRAP, LOT, T-glottalling, non-rhotic r), speaker similarity on a calibrated verifier, WER with an en-GB normaliser read alongside rate, and per-style F0/rate distributions against his own (spoken-evaluation.md).",spoken-teachers.md
gr13,"What are neural text to speech HD voices? (Azure Speech): Azure's LLM-based HD voices come in three families (Dragon HD, Dragon HD Omni with 700+ voices and sampling knobs, and HD Flash), infer style from the text and take explicit style markers on English text, but drop most SSML control (no prosody, emphasis or break on Omni) and name no en-GB voice on this page.",specs/azure-hd-voices/
gr14,"[Choosing a teacher: which voice-cloning model makes the synthetic data / Findings that cut across teachers] Accent is where zero-shot fails. Seed-TTS lost to a conventional trained model for strong accents and unusual styles, and lower WER meant more standardised, less accented speech (seed-tts); VALL-E was worse on VCTK's accents (vall-e).",spoken-teachers.md
gr15,"Vocos: Closing the Gap between Time-Domain and Fourier-Based Neural Vocoders for High Quality Audio Synthesis: Predicting STFT magnitude and phase at frame rate and upsampling with an inverse FFT, instead of transposed convolutions, gives HiFi-GAN-level or better quality (MOS 3.62 vs 3.54, ground truth 3.81) at about 29 times HiFi-GAN's CPU throughput (169.6x vs 5.8x real time) at the same 13.5M size.",papers/vocos/
gr16,"RVCBench: Benchmarking Robustness of Voice Cloning Across Modern Audio Generation Models: Across 18 open voice-cloning systems and 14,370 items, speaker similarity rises and spectral distortion falls as the reference clip grows from a few seconds to about 8–12 s and then levels off; long text, noisy or multi-speaker reference clips, odd text ...",papers/rvcbench/
gr17,"[The small student: what model runs locally / What we conclude] Store what this family needs: forced-alignment durations, F0 with voicing, and energy for every take, from audio kept lossless at 24 kHz or above, without heavy denoising, with its gain recorded.",spoken-student.md
gr18,"Voice and sound with Speech Synthesis Markup Language (SSML), Azure Speech: Azure's SSML extends W3C SSML with mstts:express-as (one style, an optional styledegree from 0.01 to 2 and an optional role, at sentence level, for a subset of voices) and, for HD voices, with inline [style] markers from a list of 62 styles that includes ...",specs/azure-ssml-voice/
gr19,"Emo-LiPO: Listwise Preference Optimization for Fine-Grained Emotion Intensity Control in LLM-based Text-to-Speech: Treating emotion intensity as a ranking over several takes of the same sentence (target, other intensities, neutral, one other emotion) beats pairwise DPO on CosyVoice-300M-Instruct: emotion2vec recall (fine-tuned) 39.54 vs 37.21 for the best of the authors' ...",papers/emo-lipo/
gr20,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / What we conclude] Every synthetic clip carries: teacher, version, reference clip ids, seed, decoding settings, requested style, generation round, and a source: synthetic flag; the student is conditioned on or fine-tuned last against the flag.",spoken-synthetic-augmentation.md
gr21,"Active Learning for Text-to-Speech Synthesis with Informative Sample Collection: ""Skip what the current model already synthesises well, keep what it fails on"" (train, try zero-shot on the candidate's speaker, drop it if the output already passes a quality bar) beat a same-sized quality-only selection: 71.0% vs 66.6% of speakers above the bar (Table I).",papers/active-learning-tts/
gr22,"OpenAI text to speech (gpt-4o-mini-tts instructions), custom voices and terms: gpt-4o-mini-tts takes a free-text instructions field that controls accent, emotional range, intonation, impressions, speed, tone and whispering with 13 English-optimised voices, but it and tts-1/tts-1-hd shut down on 2027-01-06 in favour of ...",specs/openai-tts-instructions/
gr23,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2024–2026 additions (read 2026-11-28 in full)] Learning from his edits. CIPHER (NeurIPS 2024) turns each (draft, sent text) pair into one short preference sentence, stores it by context and retrieves the five nearest: email edit distance 31,103 → 8,391–10,058 with simulated users, at a fraction of the tokens of putting edits in the model prompt.",written-methods.md
gr24,"RoSA: Accurate Parameter-Efficient Fine-Tuning via Robust Adaptation: Training a low-rank adapter and a very sparse adapter (about 0.6% of weights, chosen from gradients) together on frozen LLaMA2-7B gets within a fraction of a point of full fine-tuning on maths and data-to-text tasks where LoRA alone falls 3–8 points short, ...",papers/rosa/
gr25,"IndexTTS2: A Breakthrough in Emotionally Expressive and Duration-Controlled Auto-Regressive Zero-Shot Text-to-Speech: The only candidate teacher that takes a timbre reference and a separate emotion reference (or an emotion vector, or text) and keeps them apart by training: on a 252-clip emotional test set it scores emotion similarity 0.887 and EMOS 4.22 against 2.74–3.37 for the baselines, with SS 0.836.",papers/indextts2/
gr26,"[Choosing a teacher: which voice-cloning model makes the synthetic data / Findings that cut across teachers] Licences: Apache-2.0 for Qwen3-TTS (read) and CosyVoice (unchecked); the bilibili Model Use License for IndexTTS does not say whether outputs may train another model; F5-TTS and XTTS are non-commercial (unchecked). For a personal, local model this may not matter, but it decides what can be published.",spoken-teachers.md
gr27,"Lina-Speech: Gated Linear Attention and Initial-State Tuning for Multi-Sample Prompting Text-To-Speech Synthesis: Instead of a few seconds of prompt audio, a recurrent (gated linear attention) TTS can absorb 45 s to 20 min of one speaker's or one style's recordings by tuning only a rank-1 initial state in under 20 s on an RTX 4090, and that raised listener-rated speaker ...",papers/arxiv-2410.23320/
gr28,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 6. What we conclude] Baselines that must be in the matrix: random few-shot (strong on email), long-context dump of many real messages, P0 generic.",written-methods.md
gr29,"PersonalBench: Measuring the Authorship Gap in LLM Personalization: Prompting a 32B model with five posts, a style profile or contrastive examples moves LUAR similarity to the real author only from 0.484 to 0.508, all below the human cross-author floor of 0.626, and an LLM judge's trait score is uncorrelated with LUAR (r = 0.013).",papers/personalbench/
gr30,"Qwen3-TTS (repository README): Only the five 12 Hz models are released (1.7B Base, CustomVoice, VoiceDesign; 0.6B Base, CustomVoice): Base clones from reference audio plus its transcript but takes no instruction, CustomVoice takes instructions but only for 9 preset voices, and fine-tuning instructions are in finetuning/.",repos/qwen3-tts/
gr31,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / Evidence] Match the target's pitch. Converting with his F0 per style brought the pitch distribution close (KL 0.10 vs 0.27/0.64) and naturalness better on 5 of 9 voices (f0-conditioned-da); comparing pitch distributions per style is therefore a filter.",spoken-synthetic-augmentation.md
gr32,"An Initial Investigation of Language Adaptation for TTS Systems under Low-resource Scenarios: Mostly about adapting to a new language with ≤100 utterances, so of limited relevance; the one transferable finding is that, at a fixed total of 100 utterances, more utterances from the target speaker improved that speaker's similarity more than spreading the ...",papers/arxiv-2406.08911/
gr33,"Tuning-Free Personalized Alignment via Trial-Error-Explain In-Context Learning (TICL): With only 7 training texts per author, adding the model's own failed attempts plus a short critique of how each differs from the real text to the few-shot prompt beats plain few-shot, chain-of-thought style analysis, OPRO and a DPO-fine-tuned 7B model (DITTO); the explanations carry most of the gain.",papers/ticl/
gr34,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2024–2026 additions (read 2026-11-28 in full)] Local training from few texts.",written-methods.md
gr35,"tiny-voca: a 4.5M-parameter two-voice English text-to-speech model (GitHub README): A from-scratch 4.5M-parameter TTS trained on synthetic speech for $9.56 of GPU time, about 70x real time on four CPU threads, runs in ONNX Runtime Web and plain JS; dozens of community forks reuse the recipe with 5 to 55 hours of (often synthetic) speech per ...",repos/tiny-voca/
gr36,"XTTS: a Massively Multilingual Zero-Shot Text-to-Speech Model: A Tortoise-derived GPT-2 TTS (443M encoder plus 13M VQ-VAE and 26M HiFi-GAN decoder) on 27k hours in 16 languages (14.5k English, mostly audiobooks), whose most useful result for us is that fine-tuning on about 10 minutes of one speaker raised cross-lingual ...",papers/xtts/
gr37,"[Choosing a teacher: which voice-cloning model makes the synthetic data / 2025–2026 additions (read 2026-11-28 in full; see each README)] Fine-tuning parts of a model. Tuning two probed layers kept WER 3.8 against 12.1 for full fine-tuning, but on 244 h from 2,060 speakers with test speakers inside, so it says little about one person's 30 minutes (csp-ft).",spoken-teachers.md
gr38,"Expressive Text-to-Speech using Style Tag: A free-text style tag (""with affection"", ""bitter"", ""in a hurry"") embedded by a frozen sentence encoder and trained to match a reference-audio style embedding lets one speaker's 26 h, 327-tag corpus be steered by words, including tags never seen in training; ...",papers/style-tag-tts/
gr39,"Seed-TTS: A Family of High-Quality Versatile Speech Generation Models: A closed model, so not a teacher, but it gives the clearest evidence on reference length versus fine-tuning: a 15-second prompt was preferred over a 5-hour fine-tuned conventional TTS for ordinary speakers (47.9%) but lost for speakers with strong accents or ...",papers/seed-tts/
gr40,"[The small student: what model runs locally / Evidence] tiny-voca: 4.54M parameters (vocoder head 25.9k), trained on 17.6 h of synthetic Qwen3-TTS speech for two voices, about 70× real time on 4 threads, ONNX / ORT Web, Apache-2.0, 7.7 h on an RTX 4090; prosody is deterministic (""the same text is always read the same way""); controls are pitch shift, ...",spoken-student.md
```
