# Rater prompt: voice taxonomy, stage 3 (generation area), round 4

You are classifying 9 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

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
- **Aliases**: training data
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
- **Scope**: Includes pretraining corpora when they are the item's point, other speakers' expressive speech, other authors' style data, one other speaker's corpus used to learn a style, others' speech with machine-written captions, and generic preference data or rewards. Excludes their speech converted into his timbre (`synthetic-data`), and a model or architecture only tested on others' corpora that would be given or trained on his data here (`real-data`).
- **Aliases**: other speakers' data, corpora
- **Near miss**: Real data: a zero-shot model benchmarked on other speakers copies his reference clip when used here, so real data; others' data is what the method itself learns from.
- **Kind**: thing

### architecture (`architecture`)

- **Definition**: Architecture is a method value for making output more his by changing the model's design.
- **Scope**: Includes vocoders, codecs and speech tokens, speaker encoders, style inputs, and model size. Excludes training the same design further (`weights`).
- **Aliases**: model design
- **Near miss**: Operations: model size for speed or cost is operations; size or a style input chosen to sound more like him is architecture.
- **Kind**: thing

### mixed data (`mixed-data`)

- **Definition**: Mixed data is an origin value for an item about combining real, synthetic and others' data.
- **Scope**: Includes the real-to-synthetic ratio, mixed training, keeping some real data to stop model collapse, real plus teacher data for a student, and how much of a fixed total comes from the target speaker. Excludes an item that uses one kind only, and model outputs used only as the losing side of a preference pair (`real-data`).
- **Aliases**: mixed training
- **Near miss**: Both: the modality value for an item that applies to both voices; mixed data is about data from several sources at once.
- **Kind**: thing

## Items

```csv
id,item,from
gp01,"[Personal expressive voice spec / 8.3 Automatic filtering] Check clipping, silence, ASR consistency, forced-alignment plausibility, duration outliers, speaker-embedding similarity to held-out human references, pitch/rate distribution and perceptual audio quality. Reject synthetic clips with suspiciously high similarity to a single reference plus poor text diversity (possible memorisation). Validate accent and expressiveness using a small human-reviewed subset. Never infer authenticity solely from speaker embeddings.",voice-design/inputs/personal_expressive_voice_spec.md
gp02,"[Written design / Decisions] W-D12: Learn from his edits from the first draft: each (draft, sent) pair becomes one preference sentence keyed by medium and relationship, retrieved beside the examples; never one global preference.",voice-design/written.md
gp03,"[Spoken design / Decisions] D12: His blind A/B choices on generated clips are kept as preference data; after fine-tuning, iterative DPO on them is tried before any automatic reward (S10).",voice-design/spoken.md
gp04,"[Experiments / Spoken] S10: Is a minute of his listening worth more than a minute of recording? Arms: iterative DPO on his A/B choices (200 pairs/round, stop on held-out preference) vs the same minutes spent recording. Decides by: held-out pairwise vs real take.",voice-design/experiments.md
gp05,"[Experiments / Spoken] S5 (agenda 4): How much synthetic data, and does it wash out his style? Arms: 0, 1, 5, 10, 20 h synthetic; with/without final real-only fine-tune. Decides by: pairwise vs real take; style identification; pitch/rate variance vs real.",voice-design/experiments.md
gp06,"[Personal expressive voice spec / 8.4 Dataset weighting] Keep human and synthetic data separable. Compare (A) real only, (B) synthetic only, (C) mixed, and (D) mixed with real-data oversampling or final fine-tuning. Test whether synthetic emotion increases style control at the expense of natural voice identity. Synthetic samples with unsupported or ambiguous style labels should not become hard supervised targets.",voice-design/inputs/personal_expressive_voice_spec.md
gp07,"[Spoken design / Decisions] D7: Teacher chosen by bake-off S2 (VoxCPM2, Qwen3-TTS Base and fine-tuned, IndexTTS2, CosyVoice fine-tuned; Step-Audio-EditX as an editor; Chatterbox as a frozen baseline; OpenVoice control). Revised 2026-11-28: teachers that accept an instruction with a cloned voice now exist, though none reports that combination measured.",voice-design/spoken.md
gp08,[Written design / Decisions] W-D11: Preference learning only after about 50 real A/B choices per context.,voice-design/written.md
gp09,"[Spoken design / Decisions] D8: Synthetic data about 1:10, fresh text, flagged, filtered (incl. pitch distribution per style), never from an earlier round, real-only final fine-tune.",voice-design/spoken.md
```
