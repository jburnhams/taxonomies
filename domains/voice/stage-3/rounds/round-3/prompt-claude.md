# Rater prompt: voice taxonomy, stage 3 (generation area), round 3

You are classifying 40 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the generation area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- in_area: `yes` if the item is about the models and methods that produce the voice (`generation`, defined below): teachers, students, voice cloning, fine-tuning, adapters, preference training, synthetic data and augmentation, prompting with examples, retrieval. `no` if another area fits better: a metric, judge or test is `evaluation`; watermarks, privacy and licences are `governance`; markup and style vocabularies are `representation`; checks and labels on his own takes are `preparation`; size, speed and cost for their own sake are `operations`. If `no`, still answer the other two with the closest values.
- method: what the item changes to make the output more his. What the model is given at run time with no training (a reference clip, zero-shot cloning, a style instruction, few-shot examples, retrieval, a style profile, refinement with a critic, search at inference): `input`. Training on target outputs (fine-tuning, adapters, LoRA, partial fine-tuning, training from scratch, distillation): `weights`. Training on choices or scores (DPO, preference optimisation, RL with a reward, learning from edits): `preference`. Making or mixing training data (synthetic data, augmentation, voice conversion, ratios, model collapse, what is kept out of the pool): `data`. The model's design (vocoder, codec, speech tokens, speaker encoder, style inputs, size): `architecture`. A model paper takes the method the item says the model is used with: a zero-shot teacher is `input`; a model the item fine-tunes is `weights`.
- origin: whose speech or text the method uses to sound like Jonathan, when used as the item says. Judge the method, not the paper's test set: a model tested on other speakers or authors but given his reference clip, his takes or his messages is `real-data` (zero-shot cloning, a benchmark of cloning from a reference clip, few-shot prompts with his texts, fine-tuning on his takes, his takes rearranged). A model's own outputs used only as the losing side of a pair or as failed drafts leave it `real-data`. A model or architecture paper whose test corpus (LJ Speech, LibriTTS, VCTK) is not its point takes the data it would be trained on or given here, his: `real-data`. Judge the speech or text the method copies, not labels or captions added to it. Made by a model, including others' speech converted into his timbre: `synthetic-data`. The method itself learns from other people's corpora, speakers, authors or raters (pretraining as the point, others' expressive speech, one other speaker's corpus used to learn a style, others' speech with machine-written captions, generic preference data or rewards that are not about him): `others-data`. The item is about combining them (ratios, real plus synthetic, keeping some real data, how much of a fixed total is the target speaker's): `mixed-data`.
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
- **method**: What does it change to make the output more his? Values: `data`, `architecture`, `preference`, `weights`, `input`
- **origin**: Whose data does it learn from or copy? Values: `real-data`, `others-data`, `synthetic-data`, `mixed-data`

## Definitions of the values

### data (`data`)

- **Definition**: Data is a method value for making output more his by making or mixing what the model is trained on.
- **Scope**: Includes synthetic data, augmentation, voice conversion, the real-to-synthetic ratio, model collapse and what is kept out of the training pool. Excludes checks on each take (`preparation`).
- **Aliases**: training data
- **Near miss**: Preparation: cleaning and labelling his takes is preparation; making new training audio from them is data.
- **Kind**: happening

### weight training (`weights`)

- **Definition**: Weight training is a method value for making output more his by training a model on target outputs.
- **Scope**: Includes fine-tuning, adapters and LoRA, partial fine-tuning, training from scratch and distillation into a student. Excludes training on choices or scores (`preference`).
- **Aliases**: training on targets
- **Near miss**: Preference: DPO also changes weights, but from pairs of choices, not targets.
- **Kind**: happening

### real data (`real-data`)

- **Definition**: Real data is a body of recordings or writing that Jonathan himself produced or sent.
- **Scope**: Includes his takes, unscripted speech, found recordings and sent messages, assisted messages among them (tagged, `assisted-message`). Excludes anything a model made that he did not record or send, even in his voice (`synthetic-data`), and other speakers' corpora.
- **Aliases**: own data, genuine data, human data
- **Near miss**: Voice-converted audio in his timbre: it sounds like him, but a model made it, so it is synthetic data. An assisted message: real data, but tagged and kept out of the reference corpus (`assisted-message`).
- **Kind**: thing
- **Related**: `synthetic-data`

### input (`input`)

- **Definition**: Input is a method value for making output more his by changing what the model is given at run time, with no training.
- **Scope**: Includes reference clips and zero-shot cloning, style instructions, few-shot examples, retrieval, style profiles, refinement and inference-time search. Excludes anything that changes weights (`weights`, `preference`).
- **Aliases**: prompting, conditioning, in-context
- **Near miss**: Weights: the same teacher fine-tuned on 20-30 minutes is weights; given only a reference clip, it is input.
- **Kind**: happening

### architecture (`architecture`)

- **Definition**: Architecture is a method value for making output more his by changing the model's design.
- **Scope**: Includes vocoders, codecs and speech tokens, speaker encoders, style inputs, and model size. Excludes training the same design further (`weights`).
- **Aliases**: model design
- **Near miss**: Operations: model size for speed or cost is operations; size or a style input chosen to sound more like him is architecture.
- **Kind**: thing

### preference (`preference`)

- **Definition**: Preference is a method value for making output more his by training a model on choices or scores.
- **Scope**: Includes DPO and listwise optimisation on preference data, RL with a reward, RLAIF, and learning from his edits. Excludes choices used only to judge (`evaluation`).
- **Aliases**: preference training, post-training
- **Near miss**: Weights: training on his takes as targets; preference training says which of two outputs is better.
- **Kind**: happening

### others' data (`others-data`)

- **Definition**: Others' data is an origin value for speech or text from people other than Jonathan.
- **Scope**: Includes pretraining corpora when they are the item's point, other speakers' expressive speech, other authors' style data, one other speaker's corpus used to learn a style, others' speech with machine-written captions, and generic preference data or rewards. Excludes their speech converted into his timbre (`synthetic-data`), and a model or architecture only tested on others' corpora that would be given or trained on his data here (`real-data`).
- **Aliases**: other speakers' data, corpora
- **Near miss**: Real data: a zero-shot model benchmarked on other speakers copies his reference clip when used here, so real data; others' data is what the method itself learns from.
- **Kind**: thing

### mixed data (`mixed-data`)

- **Definition**: Mixed data is an origin value for an item about combining real, synthetic and others' data.
- **Scope**: Includes the real-to-synthetic ratio, mixed training, keeping some real data to stop model collapse, real plus teacher data for a student, and how much of a fixed total comes from the target speaker. Excludes an item that uses one kind only, and model outputs used only as the losing side of a preference pair (`real-data`).
- **Aliases**: mixed training
- **Near miss**: Both: the modality value for an item that applies to both voices; mixed data is about data from several sources at once.
- **Kind**: thing

### synthetic data (`synthetic-data`)

- **Definition**: Synthetic data is a body of speech or text that a model generated for training or testing, kept labelled apart from real data.
- **Scope**: Includes teacher audio in his voice, voice-converted audio, pseudo-labels (transcripts made by a model) and generated text. Excludes demonstrations, which are played to coach him and never trained on.
- **Aliases**: teacher data, generated data, augmentation data, pseudo-labels
- **Near miss**: A demonstration: generated audio too, but played to Jonathan as a cue, not used as data.
- **Kind**: thing
- **Related**: `real-data`, `teacher`

## Items

```csv
id,item,from
gf01,"Style Vectors for Steering Generative Large Language Models: Averaging a 7B model's hidden activations over many texts of one style class and subtracting the average over the other classes gives a vector that, added to middle layers (18–20) at generation time, shifts output towards that sentiment, emotion or ...",papers/style-vectors/
gf02,"[The small student: what model runs locally / Evidence] Pocket TTS: 100M and smaller 18.2M / 6.9M / 1.9M English variants, about 6× real time on 2 CPU cores, clones from a WAV reference clip and reproduces its recording quality; no quality numbers; licence not stated (pocket-tts).",spoken-student.md
gf03,"A survey on neural speech synthesis: As of mid-2021, few-data voice adaptation improves quickly up to about 20 sentences and slowly after that (citing AdaSpeech and Arık et al.), expressive TTS fails mainly through over-smoothing (averaging the one-to-many mapping from text to speech) unless ...",papers/neural-tts-survey/
gf04,"[The small student: what model runs locally / Evidence] Where adapters go: adapters in the variance predictors hurt in the residual-adapter study (residual-adapters-tts), but that was for neutral identity; style lives exactly in those predictors, so this is a conflict to test, not a rule.",spoken-student.md
gf05,"Stuck in the MOS pit: A critical analysis of MOS test methodology in TTS evaluation: Whether listeners are asked to rate ""naturalness"" or ""overall quality"" changes MOS (3.21 vs 3.52 on the same stimuli), the scale's step size moves the weakest system, and absolute MOS is not comparable across tests; only the ranking within one test held, so ...",papers/mos-pit/
gf06,"Step-Audio-EditX Technical Report: A 3B audio LLM that edits the emotion, style or non-verbal sounds of an existing clip by instruction, trained not on disentangled features but on large-margin synthetic pairs (the same text spoken neutrally and in a style by voice cloning from one ~10 s actor ...",papers/step-audio-editx/
gf07,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / 2025–2026 additions (read 2026-11-28 in full)] Small expressive sets need pretraining.",spoken-synthetic-augmentation.md
gf08,"Gemini API speech generation (Gemini 3.8 Flash TTS) and Gemini API terms: Gemini 3.8 Flash TTS (130+ languages) and Flash-Lite TTS (100+) take the text as a verbatim transcript, a per-turn style string (""whispered urgently"", ""sarcastic"") and inline angle-bracket vocal tags (<sigh>, <chuckle>, <breath>, <long pause>); voices come ...",specs/gemini-tts/
gf09,"CosyVoice 2: Scalable Streaming Speech Synthesis with Large Language Models: CosyVoice 2 (Qwen2.5-0.5B LM plus a chunk-aware flow-matching decoder) merges zero-shot cloning and instructions (emotion, rate, dialect, role, [laughter], [breath], emphasis) in one model and shows speaker fine-tuning works from ""as few as 400 audio ...",papers/cosyvoice2/
gf10,[Choosing a teacher: which voice-cloning model makes the synthetic data / Findings that cut across teachers] Fresh text beats more takes of the same text (CosyVoice ASR augmentation: 4.53 vs 5.26) (cosyvoice).,spoken-teachers.md
gf11,"QLoRA: Efficient Finetuning of Quantized LLMs: Storing the frozen base model in a 4-bit ""NormalFloat"" format and training LoRA adapters on every linear layer in 16-bit matches 16-bit LoRA and full fine-tuning on the benchmarks tested, so a 7B model trains in about 5–7 GB and a 33B model on a 24 GB card; ...",papers/qlora/
gf12,"Expressive Prompting: Improving Emotion Intensity and Speaker Consistency in Zero-Shot TTS: For a zero-shot cloning teacher, which of the speaker's own emotional clips is used as the reference prompt changes emotion strength and speaker similarity a lot, and the best prompts differ by teacher model: a training-free filter (pitch mean/variance ...",papers/arxiv-2409.18512/
gf13,"[The small student: what model runs locally / What we conclude] Add a variation source (stochastic duration or a sampled style vector), so the same text can be read more than one way.",spoken-student.md
gf14,"Toward Data-Efficient Speech Synthesis: Active Learning-Based Corpus Construction for Multi-Speaker Text-to-Speech Synthesis: Model-aware acquisition (add data only for speakers the current model synthesises badly) beat both quality-filtered random sampling and diversity-maximising core-set selection at the same data budget, on two architectures.",papers/seki-data-efficient-tts/
gf15,"T-POP: Test-Time Personalization with Online Preference Feedback: A small reward head learned from about 20 pairwise ""which is better"" clicks can steer a frozen 7–8B model's decoding towards a target trait, but every ""user"" in the paper is GPT-4o told to prefer one of four coarse traits (creative, verbose, concise, ...",papers/t-pop/
gf16,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 3. Refinement] A critic that sees four retrieved user samples, critiques and revises, raises an LLM-judge score 9–12%, plateauing after 3–5 rounds; on CMCC email (27 items) only 0.450 → 0.470; judged by LLMs whose criteria overlap the critic's (perfine).",written-methods.md
gf17,"llms-implicit-writing-styles-imitation (code and data for ""Catch Me If You Can? Not Yet""): A small, reproducible harness: one script generates few-shot, zero-shot, topic-matched, length-matched, snippet and n-shot variants through litellm, and others train and apply AA (ModernBERT) and AV (Longformer) models and LIWC/WritePrints style features; this is the paper ../../papers/catch-me-if-you-can/.",repos/catch-me-if-you-can/
gf18,"[The small student: what model runs locally / Evidence] Vocoders: HiFi-GAN V2 0.92M, MOS 4.23, 9.7× CPU; fine-tuning on predicted mels 3.91 → 4.18 (hifigan); Vocos 13.5M, 169.6× CPU at 24 kHz (vocos).",spoken-student.md
gf19,"Fish Audio S2 Technical Report: Free-form natural-language instructions written inline at the word they apply to (""[whisper]"", ""[in a hurry]"", ""[prolonged laugh]"") with a cloned voice, learned from transcripts made by an audio LLM and then reinforced with GRPO on ASR, quality and ...",papers/fish-audio-s2/
gf20,"Iterative Critique-Refine Framework for Enhancing LLM Personalization (PerFine): A critic model given the same retrieved user samples gives feedback on tone, vocabulary, sentence structure and topic, the generator revises, and the critic keeps the better of old and new draft (""knockout""); over 3–5 rounds this lifts an LLM-judge score by ...",papers/perfine/
gf21,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2024–2026 additions (read 2026-11-28 in full)] Memory is not application. The best system (Claude 4.6 Sonnet) acted on about two thirds of the preferences it recalled; a memory layer tripled GPT-4o-mini's use of preferences (16.3 → 54.6%); no benchmark tests writing style (knowact). Check style rules on the output, not by trusting memory.",written-methods.md
gf22,"Emilia: A Large-Scale, Extensive, Multilingual, and Diverse Dataset for Speech Generation (Emilia-Large): The Emilia-Pipe recipe (standardise to 24 kHz at −20 dBFS, separate vocals with UVR-MDX-Net, diarise with pyannote 3.1, cut 3–30 s with Silero VAD, transcribe with Whisper medium through WhisperX, keep DNSMOS OVRL ≥3.0) turns in-the-wild video and podcast ...",papers/emilia/
gf23,"PersonaMail: Learning and Adapting Personal Communication Preferences for Context-Aware Email Writing: Recipient and situation are best captured as an explicit, editable set of factors (relationship type, familiarity, power, purpose, emotional intent, ...) saved per recipient type and reused, plus a library of the user's own edits with their stated reason; ...",papers/personamail/
gf24,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 6. What we conclude] Challenger (E08): Panza recipe locally (QLoRA or RoSA on 7–8B, reverse instructions from train-split messages only, loss on the reply), with and without the same retrieval, compared on a chronological, thread-grouped split.",written-methods.md
gf25,"Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer: With only three examples per author on a 4B model, there is a consistent trade-off: a LoRA trained on few-shot prompts buys most of the style signal but its outputs lose to the human abstract almost always (38% preference rate vs 98% zero-shot); steering ...",papers/steering-vs-adapters/
gf26,"Pocket TTS (GitHub README): A CPU-first TTS with zero-shot voice cloning from a WAV prompt: 100M parameters at about 6x real time on two cores of a MacBook Air M4, plus English variants of 18.2M, 6.9M and 1.9M parameters (decoder included) released in October 2026, which put a cloning model inside our student budget.",repos/pocket-tts/
gf27,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2. Retrieval and long context] Retrieving the user's own past items helps short outputs: LaMP email subjects, ROUGE-1 0.379 → 0.586 with BM25 k = 1 (0.547 under a time split) (lamp); LongLaMP email completion 0.177 → 0.349 with four retrieved emails, while a random own item gives nothing (longlamp).",written-methods.md
gf28,"LoRA: Low-Rank Adaptation of Large Language Models: Freezing the model and training a pair of small low-rank matrices beside each attention projection matches or beats full fine-tuning on understanding, data-to-text and summarisation tasks up to GPT-3 175B, with a checkpoint thousands of times smaller that can ...",papers/lora/
gf29,"Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers (VALL-E): The founding codec-LM TTS (60k hours of English audiobooks, 3-second prompts) is not a usable teacher (no released weights), but its VCTK results are the earliest measurement here that accented speakers are harder and that longer prompts help: SIM 0.382 / ...",papers/vall-e/
gf30,"[Choosing a teacher: which voice-cloning model makes the synthetic data / What we conclude] Expect to fine-tune: zero-shot cloning is weakest exactly where he differs from the training data; a 1–10 h-class fine-tune is not possible from real data alone, so the realistic target is a teacher fine-tuned on his 20–30 minutes of neutral plus style references.",spoken-teachers.md
gf31,"Emotional voice conversion: Theory, databases and ESD: ESD has 350 short parallel sentences (about 6 words, 2.8 s) per emotion from each of 10 North American English and 10 Mandarin speakers, five acted emotions, laughter and sighs forbidden: about 13.4 hours of English, and a speech emotion recogniser trained on it reaches 89% on English.",papers/esd-emotional-vc/
gf32,"[The small student: what model runs locally / Evidence] Kokoro: 82M StyleTTS 2 decoder plus iSTFTNet, Apache-2.0, no encoder released, so no cloning (kokoro). Piper: VITS plus espeak-ng, ONNX (README thin) (piper).",spoken-student.md
gf33,"Proactive Detection of Voice Cloning with Localized Watermarking (AudioSeal): AudioSeal adds an imperceptible watermark to generated speech, and a single-pass detector reads it at every 16 kHz sample.",papers/audioseal/
gf34,"Good practices for evaluation of synthesized speech: Short reviewer-facing guidance: report listeners, samples per system, ratings per sample, the exact question and the statistical test; a lone MOS means nothing and must not be compared across papers; normalise loudness; pairwise tests find finer differences ...",papers/synth-eval-good-practices/
gf35,"[Choosing a teacher: which voice-cloning model makes the synthetic data / 2025–2026 additions (read 2026-11-28 in full; see each README)] Inference-time search. Llasa's search raised emotion similarity 0.778 → 0.951 and SIM 0.574 → 0.783, but its verifiers (emotion2vec, Whisper, WavLM) are the same models as its metrics, and search pushed SIM above real recordings: gains on the verifier, not necessarily on listeners.",spoken-teachers.md
gf36,"Residual Adapters for Few-Shot Text-to-Speech Speaker Adaptation: With a frozen 89M backbone trained on 243 h from 31 professional speakers, tiny residual adapters (0.1M parameters, 0.1%) in the decoder gave the same naturalness from 1, 5 or 30 minutes of a new neutral US speaker (MOS 4.42–4.46 female, 4.46–4.51 male, Table ...",papers/residual-adapters-tts/
gf37,"LoRP-TTS: Low-Rank Personalized Text-To-Speech: A per-prompt LoRA (r = α = 16, 100 optimiser steps on the one ~3 s prompt clip) raised speaker similarity of a Voicebox-style zero-shot model by ""up to 30pp"" on noisy, expressive or spontaneous prompts, and fine-tuning on all of a speaker's 2 h of mixed-quality found audio was worse than on one sample (§4, Fig.",papers/lorp-tts/
gf38,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2. Retrieval and long context] That sits awkwardly with catch-me-if-you-can, where topic-matched examples hurt style. The written design's hybrid retrieval (situation-matched, not topic-matched: medium, relationship, intent) is the reconciliation, and it is untested.",written-methods.md
gf39,"Matcha-TTS: A Fast TTS Architecture with Conditional Flow Matching: An 18.2M-parameter acoustic model trained with optimal-transport flow matching speaks well in 2 to 4 ODE steps (MOS 3.77 at 4 steps vs VITS 3.71 and FastSpeech 2 3.29, WER 2.15%) and needs only 4.8 GiB to train, the least of all systems compared; a ...",papers/matcha-tts/
gf40,"MiniMax-Speech: Intrinsic Zero-Shot Text-to-Speech with a Learnable Speaker Encoder: A speaker encoder trained jointly with the TTS model, taking an untranscribed reference clip, gives better WER than a pretrained speaker embedding at about the same similarity (Table 4); and for a ""professional"" clone it freezes the model and optimises only ...",papers/minimax-speech/
```
