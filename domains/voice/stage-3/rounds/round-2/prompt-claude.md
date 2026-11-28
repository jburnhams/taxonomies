# Rater prompt: voice taxonomy, stage 3 (generation area), round 2

You are classifying 40 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the generation area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
- in_area: `yes` if the item is about the models and methods that produce the voice (`generation`, defined below): teachers, students, voice cloning, fine-tuning, adapters, preference training, synthetic data and augmentation, prompting with examples, retrieval. `no` if another area fits better: a metric, judge or test is `evaluation`; watermarks, privacy and licences are `governance`; markup and style vocabularies are `representation`; checks and labels on his own takes are `preparation`; size, speed and cost for their own sake are `operations`. If `no`, still answer the other two with the closest values.
- method: what the item changes to make the output more his. What the model is given at run time with no training (a reference clip, zero-shot cloning, a style instruction, few-shot examples, retrieval, a style profile, refinement with a critic, search at inference): `input`. Training on target outputs (fine-tuning, adapters, LoRA, partial fine-tuning, training from scratch, distillation): `weights`. Training on choices or scores (DPO, preference optimisation, RL with a reward, learning from edits): `preference`. Making or mixing training data (synthetic data, augmentation, voice conversion, ratios, model collapse, what is kept out of the pool): `data`. The model's design (vocoder, codec, speech tokens, speaker encoder, style inputs, size): `architecture`. A model paper takes the method the item says the model is used with: a zero-shot teacher is `input`; a model the item fine-tunes is `weights`.
- origin: whose speech or text the method uses to sound like Jonathan, when used as the item says. Judge the method, not the paper's test set: a model tested on other speakers or authors but given his reference clip, his takes or his messages is `real-data` (zero-shot cloning, a benchmark of cloning from a reference clip, few-shot prompts with his texts, fine-tuning on his takes, his takes rearranged). A model's own outputs used only as the losing side of a pair or as failed drafts leave it `real-data`. Made by a model, including others' speech converted into his timbre: `synthetic-data`. The method itself learns from other people's corpora, speakers, authors or raters (pretraining as the point, others' expressive speech, one other speaker's corpus used to learn a style, generic preference data): `others-data`. The item is about combining them (ratios, real plus synthetic, keeping some real data, how much of a fixed total is the target speaker's): `mixed-data`.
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
- **Scope**: Includes pretraining corpora when they are the item's point, other speakers' expressive speech, other authors' style data, one other speaker's corpus used to learn a style, and generic preference data. Excludes their speech converted into his timbre (`synthetic-data`) and a model only tested on others that is given his reference clip or texts (`real-data`).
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
gh01,"Towards Controllable Speech Synthesis in the Era of Large Language Models: A Systematic Survey: A map of about 100 controllable TTS systems sorted by control strategy (style tags → reference speech → natural-language descriptions → LLM instructions), whose one original experiment shows that UTMOS and NISQA do not track human ratings of expressive, ...",papers/controllable-tts-survey/
gh02,"[Choosing a teacher: which voice-cloning model makes the synthetic data / What we conclude] Inputs to the bake-off: the same 5–10 minutes of his real audio for every teacher; several candidate reference clips per style; a held-out text set never used as reference; numbers, names and British-specific words.",spoken-teachers.md
gh03,"Chatterbox (GitHub README, resemble-ai/chatterbox): Retired since August 2026 and kept only as an MIT archive with no support or updates, Chatterbox is a family of open cloning models (0.5B English with one continuous ""exaggeration"" knob for emotional intensity and a CFG weight that trades adherence for ...",repos/chatterbox/
gh04,"The curse of recursion: training on generated data makes models forget: When each generation of a generative model is trained on the previous generation's output, the rare parts (tails) of the real distribution vanish first and the model then drifts towards a narrow, low-variance version of reality; keeping a share of real data ...",papers/model-collapse/
gh05,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / 2025–2026 additions (read 2026-11-28 in full)] Found-data pipeline. Emilia's separation → diarisation → VAD → WhisperX → DNSMOS ≥ 3 keeps 38.75%, and in-the-wild data beat audiobooks on spontaneous speech (WER 6.6 vs 7.7) (emilia); Emilia is CC BY-NC 4.0, which carries into teachers trained on it.",spoken-synthetic-augmentation.md
gh06,"Towards End-to-End Prosody Transfer for Expressive Speech Synthesis with Tacotron: A 128-D reference embedding of the target audio makes Tacotron copy a reference's rhythm and pitch closely (""say it like this""), but it transfers pitch in absolute terms and leaks speaker identity: a speaker classifier heard the reference speaker in 61% of outputs and the intended target in only 21%.",papers/prosody-transfer-tacotron/
gh07,"Low-resource expressive text-to-speech using data augmentation: Voice-converting 4 to 7 hours of another speaker's expressive speech into the target's voice, training on it together with 15 to 30 minutes of the target's real expressive takes, and then fine-tuning on the real takes alone, beats training on the real takes ...",papers/low-resource-expressive-da/
gh08,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / Evidence] Splicing real speech is augmentation too. Joining real utterances at constituent boundaries, with a join tag, cut WER from 1.00 to 0.19 at 5 h; without the tag there was no gain (distribution-augmentation). This needs word and phone alignments.",spoken-synthetic-augmentation.md
gh09,"Pearl: Personalizing Large Language Model Writing Assistants with Generation-Calibrated Retrievers: Train the retriever that picks which of a user's past documents go into the prompt by how much each one actually raises the likelihood of the user's real text, not by topical relevance; the trained cross-encoder's score also predicts when personalisation will ...",papers/pearl/
gh10,"Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech (VITS): One end-to-end model (VAE + normalising flow + HiFi-GAN decoder + stochastic duration predictor) reaches MOS 4.43 against 4.46 for recordings on LJ Speech and equals recordings on VCTK (4.38 vs 4.38), with speaker identity as a single global embedding, and it is the architecture under Piper.",papers/vits/
gh11,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2. Retrieval and long context] Long context beats RAG by 7.6–13.1 points on QA, and RAG is weakest on implicit queries that need the whole text (rag-vs-long-context). A style query is implicit, so ""put many real messages in a long context"" is a baseline worth running alongside retrieval.",written-methods.md
gh12,"Analyzing Leakage of Personally Identifiable Information in Language Models: Fine-tuning GPT-2 on a corporate email corpus (Enron) let an attacker who knows a scrubbed email's context pick the right person's name from 100 candidates 50% of the time; NER scrubbing removed extraction in their measure but not membership inference, and ...",papers/pii-leakage/
gh13,"Qwen3-TTS Technical Report: An Apache-2.0 family (0.6B and 1.7B) that clones from about 3 seconds and reports the best English zero-shot WER on Seed-TTS test-en (1.24) and English SIM 0.83 on its multilingual set, but in the released checkpoints cloning and instruction control live in ...",papers/qwen3-tts/
gh14,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / 2025–2026 additions (read 2026-11-28 in full)] Vendor steerable TTS as a data factory is common: EmoVoice trained on about 240 h of GPT-4o-audio emotional speech (EmoVoice-DB 40 h plus LAION's Got Talent about 200 h) on top of CosyVoice-synthesised pretraining, and landed near gpt-4o-mini-tts but well below its own source (MOS 3.51 vs 4.35); ...",spoken-synthetic-augmentation.md
gh15,"Evaluating Style-Personalized Text Generation: Challenges and Directions: With under 1,500 words of an author's reference text, no metric reliably tells a style-personalised LLM output from a non-personalised one (best gpt-4.1 at 67.8%, BLEU 63.1% within noise of it), and agreement with human style judgments was near zero for every metric (Krippendorff's alpha at most 0.10).",papers/style-personalized-eval/
gh16,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2024–2026 additions (read 2026-11-28 in full)] Choosing examples by what they help reproduce.",written-methods.md
gh17,"Know It, Act on It: Investigating Memory Utilization in LLM Personalization (KnowAct): Across 16 systems in five memory designs (long context, BM25 and embedding retrieval, Mem0-style structured memory, agentic memory), models that can recall a user's stated preference still fail to act on it: the best, Claude 4.6 Sonnet, acts on only about ...",papers/knowact/
gh18,"FastSpeech 2: Fast and High-Quality End-to-End Text to Speech: Feeding the model explicit phoneme duration (from Montreal Forced Aligner), frame pitch (as a wavelet spectrogram) and energy during training, and predicting them at inference, beats distillation-based FastSpeech and autoregressive models on LJ Speech with a ...",papers/fastspeech2/
gh19,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 4. Training] Adapters vs steering: LoRA reaches the highest style accuracy (49.8%) but is preferred only 38.1% of the time; a hypernetwork 36.5% style at 91.3% preference (steering-vs-adapters). Style and quality trade off.",written-methods.md
gh20,"RLAIF-SPA: Structured AI Feedback for Semantic-Prosodic Alignment in Speech Synthesis: GRPO on only 1,000 LibriSpeech sentences, rewarded by Whisper WER (weight 0.3) plus an audio LLM's (Qwen2-Audio) check that the speech matches four labels GPT-4o inferred from the text (Structure, Emotion, Speed, Tone; weight 0.7), takes its ...",papers/rlaif-spa/
gh21,"Expressive speech synthesis in MARY TTS using audiobook data and EmotionML: The one working implementation of EmotionML-driven synthesis we have found maps EmotionML categories onto a single arousal value (e.g. ""worried"" → 0.2) and renders it as one of five acoustically derived ""style"" levels; the mapping works only for extremes ...",papers/mary-emotionml-audiobooks/
gh22,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 4. Training] Adapter mechanics: LoRA rank 1–4 suffices (lora); QLoRA matches 16-bit, needs adapters on all linear layers, loss on the response only, and data quality beats quantity (qlora); RoSA beats LoRA on maths and data-to-text but not instruction tuning, 1.9x slower (rosa).",written-methods.md
gh23,"EmergentTTS-Eval: Evaluating TTS Models on Complex Prosodic, Expressiveness, and Linguistic Challenges Using Model-as-a-Judge: LLMs grow 100 of BASE-TTS's human seed sentences (plus 60 new ones) into 1,645 hard TTS test cases in six categories, and Gemini 2.5 Pro judges each system pairwise against gpt-4o-mini-tts; the judge's ranking of 8 systems matches 8 human raters at Spearman ...",papers/emergenttts-eval/
gh24,"Efficient Emotion and Speaker Adaptation in LLM-Based TTS via Characteristic-Specific Partial Fine-Tuning (CSP-FT): Fine-tuning only two Transformer layers of a codec-LM TTS (the layers that carry most and least speaker/emotion information, about 8% of weights) matches full fine-tuning on speaker and emotion similarity while keeping WER near the original (Fun-CosyVoice3 ...",papers/csp-ft/
gh25,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 6. What we conclude] Preference learning only after about 50 real A/B choices per context exist; until then, negatives in the model prompt.",written-methods.md
gh26,"Adapting TTS Models For New Speakers using Transfer Learning: The clearest minutes-vs-quality curve in this batch: fine-tuning a clean single-speaker FastPitch + HiFi-GAN on a new speaker gives MOS 2.8–2.9 at 1 min, 3.1–3.3 at 5 min and 3.2–3.4 at 30 min, against 3.3–3.4 for a model trained from scratch on 27+ h and 3.9 for real speech (Table 1).",papers/arxiv-2110.05798/
gh27,"When Fine-Tuning Fails and when it Generalises: Role of Data Diversity and Mixed Training in LLM-based TTS: LoRA fine-tuning of a 0.5B LLM-based TTS (NeuTTS on Qwen2.5-0.5B) on one speaker raises speaker similarity (0.732 → 0.818) but lowers DNS-MOS for some speakers, which the authors tie to low energy variability in the training data, while the training loss keeps falling: loss does not tell you the clone is getting worse.",papers/neutts-finetune-diversity/
gh28,"[Generating text in one person's voice: prompting, retrieval, refinement, training / 2024–2026 additions (read 2026-11-28 in full)] Preferences from samples.",written-methods.md
gh29,"VoxCPM2 Technical Report: An Apache-2.0, 2B-parameter open model that clones a voice and takes a style instruction in the same call (reference clip plus ""(style description) text""), runs in about 8 GB on an RTX 4090, and tops InstructTTSEval-EN among the open systems compared; the report itself gives no fine-tuning results.",papers/voxcpm2/
gh30,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / What we conclude] Filters: WER with an en-GB normaliser (looser for expressive), forced-alignment plausibility, duration and rate outliers, speaker similarity to held-out real takes on a calibrated verifier, pitch distribution per style against his, and too-high similarity to one reference (copying).",spoken-synthetic-augmentation.md
gh31,"EmoVoice: LLM-based Emotional Text-To-Speech Model with Freestyle Text Prompting: A Qwen2.5-0.5B/1.5B TTS trained only on synthetic English speech (pretrained on CosyVoice-made speech, then fine-tuned on about 240 h of GPT-4o-audio emotional speech: EmoVoice-DB's 40 h, whose sentences and one-line emotion descriptions GPT-4o wrote, plus ...",papers/emovoice/
gh32,"Spark-TTS: An Efficient LLM-Based Text-to-Speech Model with Single-Stream Decoupled Speech Tokens: A 0.5B Qwen2.5 TTS whose codec splits speech into 32 fixed global tokens (the voice) and 50 Hz semantic tokens (the content), so the voice can come from a reference clip or be generated from attribute labels (gender, five pitch levels, five speed levels) ...",papers/spark-tts/
gh33,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / Evidence] Teacher text. Fresh text helps more than re-synthesising the same text (cosyvoice), and emotion follows the words (cosyvoice3).",spoken-synthetic-augmentation.md
gh34,"LibriTTS: A Corpus Derived from LibriSpeech for Text-to-Speech: Splitting audiobooks at sentence boundaries, keeping punctuation, case and neighbouring sentences, and dropping any sentence whose ASR transcript is not an exact match or whose SNR is below 20 dB loses about 40% of LibriSpeech but gives better TTS (MOS 4.39 ...",papers/libritts/
gh35,"CapSpeech: Enabling Downstream Applications in Style-Captioned Text-to-Speech: Over 10M machine-captioned pairs (Emilia's ParaSpeechCaps tags, plus signal-processing estimates for MLS, GigaSpeech and CommonVoice binned into keywords and written as captions by Mistral-7B) pretrain a caption-prompted TTS that then fine-tunes on ~0.36M ...",papers/capspeech/
gh36,"[Synthetic augmentation: how much teacher audio, and how to keep it honest / Evidence] Volume per style does not keep helping. 1 h of converted data was as good as 8 h, and 1, 4 or 8 supporting speakers gave the same result; speaker similarity fell 3–7 points (84–93% kept) while about 58% of the style carried over (16–83%) (cross-speaker-style-da).",spoken-synthetic-augmentation.md
gh37,"Large Language Models Can Be Strong Differentially Private Learners: With large pretrained models, big batches, a small clipping norm and a training objective that matches pretraining, differentially private fine-tuning at ε = 3 to 8 comes close to non-private quality on datasets of 40k–400k examples, and LoRA does about as ...",papers/dp-llm-learners/
gh38,"Llasa: Scaling Train-Time and Inference-Time Compute for Llama-based Speech Synthesis: A plain Llama with speech tokens added to its vocabulary, plus search at inference time with speech-understanding models as verifiers, lifts emotion similarity on ESD from 0.778 to 0.951 (English) and speaker similarity on Seed-TTS test-en from 0.574 to ...",papers/llasa/
gh39,"[The small student: what model runs locally / Evidence] Variation: VITS's stochastic duration gives varied rhythm (MOS 4.43 vs 4.46 real) (vits); StyleTTS 2 samples a style vector by diffusion, with no labels, and gains least on context-free reading (styletts2); without variation inputs, models over-smooth (neural-tts-survey).",spoken-student.md
gh40,"Singlish, Can or Not? Fine-Tuning and Evaluating Zero-Shot TTS for Singapore English: Off-the-shelf zero-shot cloning keeps a Singaporean speaker's timbre but flattens the accent toward generic English; fine-tuning Chatterbox on 50 Singlish speakers raises accent-embedding similarity from 0.511 to 0.638 (and 0.470 to 0.562 for unseen ...",papers/singlish-zero-shot-tts/
```
