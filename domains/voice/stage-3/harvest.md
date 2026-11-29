# Voice taxonomy, stage 3 (generation area): term harvest

**In one line**: the words voice-research uses for the models and methods that produce
the voice, counted at `5af9937`. They fall into six synonym sets and five homonyms. The
repo has its own classifications, which became the facet options, and a list of terms
that stage 3 should define.

**In plain words**: stage 1 named the models (teacher, student, text-to-speech model,
language model) and the main ways of making them sound like Jonathan: zero-shot cloning,
fine-tuning, adapters, few-shot examples, retrieval and style profiles. The 2026-11-28
update added preference data, rewards and style instructions. Stage 3 asks what each item
changes to make the output more his, and whose data it learns from. It also names the
remaining methods: voice conversion, augmentation, distillation, inference-time search,
refinement, model collapse and the real-to-synthetic ratio.

## How counted

[`../count_area.py`](../count_area.py) `generation`, counted as in stage 2.

- **"area docs"**: `spoken-teachers.md`, `spoken-student.md`,
  `spoken-synthetic-augmentation.md` and `written-methods.md`.
- **"all"**: every topic doc, every design doc, and the 172 source READMEs.

## Counts

| Word | area docs | all | files |
|---|---|---|---|
| teachers? | 17 | 266 | 91 |
| students? | 6 | 222 | 93 |
| zero[- ]shot | 7 | 185 | 57 |
| voice clon\w*, clon\w* | 23 | 273 | 81 |
| fine[- ]tun\w* | 27 | 458 | 105 |
| LoRA, adapters?, PEFT | 21 | 238 | 38 |
| from scratch | 2 | 18 | 12 |
| distill\w* | 1 | 22 | 15 |
| synthetic | 12 | 197 | 73 |
| augment\w* | 9 | 75 | 30 |
| voice conversion, \bVC\b | 0 | 56 | 23 |
| pseudo[- ]labels? | 0 | 4 | 3 |
| vocoders?, codecs? | 6 | 115 | 46 |
| speech tokens?, tokeni[sz]er | 0 | 29 | 15 |
| speaker encoder, speaker embedding | 1 | 54 | 29 |
| reference clips? | 14 | 87 | 27 |
| style instructions?, instructions? | 20 | 195 | 53 |
| preference\w* | 10 | 232 | 52 |
| DPO, GRPO, RLAIF, \bRL\b, reinforcement | 7 | 166 | 33 |
| rewards? | 1 | 109 | 35 |
| inference[- ]time, search | 4 | 51 | 25 |
| retriev\w*, RAG | 20 | 178 | 27 |
| few[- ]shot, in[- ]context, examples? | 23 | 346 | 98 |
| style profiles?, profiles? | 8 | 118 | 34 |
| refine\w*, critic\w* | 5 | 48 | 11 |
| prompting, model prompts? | 13 | 107 | 42 |
| real[- ]to[- ]synthetic, ratio | 3 | 39 | 27 |
| model collapse, collapse | 3 | 12 | 5 |
| mix(ed)? training, mixed | 1 | 55 | 36 |
| local, on[- ]device | 4 | 43 | 31 |
| cloud | 2 | 28 | 22 |
| edits? | 7 | 111 | 26 |
| bake[- ]off | 4 | 27 | 19 |

## Synonym sets

1. **Changing the model's input, not its weights**: zero-shot cloning, in-context
   cloning, prompting, few-shot examples, retrieval, style profile, style instruction,
   reference clip. Stage 1 has entries for each kind. They share one idea: nothing is
   trained. Facet value `input` (Set A `method`).
2. **Training on his data as targets**: fine-tuning, SFT, speaker adaptation, LoRA,
   adapters, partial fine-tuning (CSP-FT, `et`), training from scratch (tiny-voca, `g11`).
   Stage 1 has `fine-tuning` and `adapter`. Facet value `weights`.
3. **Training on choices or scores**: DPO, listwise preference optimisation (Emo-LiPO),
   GRPO, RLAIF, DITTO's comparisons with its own samples, CIPHER's preference sentences.
   Stage 1 (2026-11-28) has `preference-data` and `reward`. Facet value `preference`.
4. **Making more training data**: synthetic data, teacher data, augmentation, voice
   conversion, splicing, pseudo-labels, distribution augmentation (`gt02`, `gt03`,
   `gt06`). Stage 1 has `synthetic-data`. Facet value `data`. The new terms are
   `augmentation` and `voice-conversion`.
5. **Model parts**: vocoder, codec, speech tokens, tokenizer, speaker encoder,
   speaker embedding, style vector (`g01`, `g34`). Stage 1 has `style-embedding` and
   `identity-embedding`. Facet value `architecture`.
6. **Choosing among outputs at run time**: inference-time search, best-of-N, reranking,
   refinement with a critic (`et11`). The proposed term is `inference-time-search`.
   Refinement is the near miss in stage 1's `llm-judge`.

## Homonyms

1. **teacher / student**: in stage 1, the large model that makes synthetic data and the
   small local model. Distillation papers use the same pair for any big-to-small
   training, and the elicitation papers have "acting students". Context settles it
   (stage 1 homonym 7).
2. **instruction**: a style instruction to a TTS model, and the instructions in a model
   prompt. Panza's "reverse instructions" (`g07`) are the latter.
3. **prompt**: stage 1 homonym 1. It occurs as "speaker prompt" (a reference clip) in the
   cloning papers.
4. **profile**: a style profile, and Vox-Profile's speaker profile, which is a set of
   classifier outputs used as a metric.
5. **local**: the student runs on his device (`operations`), and "local" fine-tuning
   (DITTO "local training").

## The repo's own classifications

- **Written methods** (`written-methods.md`, "prompting, retrieval, refinement,
  training"): four of the `method` values. Refinement sits under `input` because the
  weights do not change.
- **The bake-off** (`spoken-teachers.md`; experiment S2): each teacher tried zero-shot and
  lightly fine-tuned on the same 20-30 minutes. That is `input` against `weights` on the
  same model.
- **Real, synthetic and other people's data** (`spoken-synthetic-augmentation.md`, ratio
  and recipe; data-collection rules on what never enters the pool). This is Set A's
  `origin`. Stage 1 set B proposed it and found it better as a stage facet inside
  generation.
- **Teacher, student and the written model** (stage 1 kernel): Set B's `model`.

## Terms for the stage-3 glossary

These are drafted after Jonathan chooses the facet set.

- `augmentation`
- `voice-conversion`
- `distillation`
- `inference-time-search`
- `refinement`
- `model-collapse`
- `real-to-synthetic-ratio`
- `vocoder`
- `codec`
- `speaker-encoder`
- `bake-off`
- `mixed-training`
- `partial-fine-tuning` (perhaps a near miss of `fine-tuning` instead)

## Stage-1 entries this touches (revision pass, M8)

- **`fine-tuning`**: its scope includes adapters and SFT. Add partial fine-tuning, and
  check the near miss to `preference-data`.
- **`zero-shot-cloning`**: add a style instruction alongside the reference clip
  (VoxCPM2).
- **`synthetic-data`**: near miss to `augmentation`, which uses his real audio
  rearranged (`gt02`), so it is not synthetic in the model-made sense.
- **`teacher` and `student`**: check them against `distillation`.
- **`retrieval` and `few-shot-example`**: no change expected.
- **`style-instruction`**: this depends on the open card on merging it with `coaching`.
