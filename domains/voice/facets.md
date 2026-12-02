# Voice taxonomy: facets

**In one line**: three sorting questions for every source and finding in
voice-research (which part of the work, which voice, which part of the voice), set A,
chosen by Jonathan 2026-11-27, with the two alternatives he did not take.

**In plain words**: a facet is a question you can ask of any item, with a short list of
answers. With these three you could find, for example, "every finding about evaluating
the expression of the spoken voice" without anyone having written that list. Stage 1 only
needs facets that work across the whole repo; each area gets its own finer questions in a
later stage (proposal M1 in [`design/method-v1.1.md`](../../design/method-v1.1.md)).

**Status**: set A chosen by Jonathan, 2026-11-27 (process step 4). In use from 2026-11-27,
after round 1 passed J23 on every facet ([results](./rounds/round-1/results.md)).

## How these were found

- **Compared unlike items** (step 4, constant comparison): the rule not to put Azure or
  teacher audio in the training pool (`b01`), ECAPA-TDNN as a speaker verifier (`b04`),
  LUAR similarity under prompting (`b26`) and "collect some unscripted speech" (`b11`).
  Each belongs to one part of the work (preparing data, evaluation, generation,
  elicitation); each is about the spoken or the written voice; and each is about one part
  of what makes a voice his: who it sounds like (`b04`, `b26`), how he says something
  (`b11`), or several at once (`b01`).
- **Reused the repo's own questions**: the agendas' areas A-K are the area question; the
  file names (`spoken-*`, `written-*`) are the modality question; the evaluation docs'
  split into identity, expression, accent and naturalness tests
  ([`spoken-evaluation.md`](https://github.com/jburnhams/voice-research/blob/d02cddc/spoken-evaluation.md)
  "What we conclude" 2-4; written: authenticity, style, content fidelity) is the trait
  question.
- **Checked against general categories** (OBO Foundry Table 1): `area` is a part of the
  work (a process, but sorted as the part that would change), `modality` is a thing (which
  voice), `trait` is a quality (dependent continuant). No role facet (who decides) held
  across all items: it applies to evaluation and data checks only, which is where a later
  stage can pick it up, reusing `prompts`' `decider` values (`person`, `second-model`,
  `rule`).
- **Structure (spec S2)**: three dimensions, so facets. In the build sample every `trait`
  value occurs in at least three areas, and both voices occur in five of the seven areas.

## Set A (chosen): area, modality, trait

### Area (`area`)

- **Question**: Which part of the work is it about?
- **Principle**: the step of building a personal voice that would have to change to change
  the item.
- **Kind**: thing
- **Values**: `elicitation`, `preparation`, `representation`, `generation`, `evaluation`, `operations`, `governance`
- **Value notes** (the one-line descriptions used in the bare test):
  - `elicitation`: what Jonathan is asked to record or write, and how: recording prompts,
    coverage, delivery directions, coaching demos, sessions, choosing what to record next.
  - `preparation`: turning raw takes and messages into training data: transcripts,
    alignment, checks on each take, labels, cleaning, what is kept out of the pool.
  - `representation`: how a voice or a style is written down or encoded: markup,
    vocabularies, style labels and tags, embeddings, reference clips as inputs, style
    profiles.
  - `generation`: the models and methods that produce the voice: teachers, students,
    voice cloning, fine-tuning, adapters, prompting with examples, retrieval, synthetic
    data.
  - `evaluation`: judging how close the output is: listening tests, automatic metrics,
    LLM judges, held-out sets, splits, leakage.
  - `operations`: running and rebuilding it: model size, speed, runtime, cost, manifests,
    reproducibility.
  - `governance`: rights and protection: privacy, memorisation, consent, licences,
    watermarks, provenance.
- **Order**: by sequence (the order the work happens), then the two cross-cutting areas.
- **Unsorted**: voice-research's who-is-speaking pass (`6cb774a`): [`spoken-speaker-recognition.md`](https://github.com/jburnhams/voice-research/blob/6cb774a/spoken-speaker-recognition.md) and [`voice-design/speaker-recognition.md`](https://github.com/jburnhams/voice-research/blob/6cb774a/voice-design/speaker-recognition.md) (diarisation, speaker identification, enrolments, active speaker detection for strata-reels and activity clips), 2026-12-01, from requests #58-#61. Recognising who is speaking is not a step of building a personal voice, so no value fits by the principle; only diarisation of found recordings for strata-voice's ingest reads as `preparation`. Needs Jonathan's call on scope (widen the purpose in `scope.md` and add a value such as `recognition`, mirroring the `visual` task value, or keep the work outside the facet) and then a round with items that include it.
- **Agreement**: Fleiss' κ 0.87, openai-gemini 0.91; 2026-11-28, 40 items (round 2), Claude Opus 5.5, GPT-6.2-Astra, Gemini 4 Carbon High. Round 1: 0.96, 0.97.

### Modality (`modality`)

- **Question**: Which voice is it about?
- **Principle**: the medium the voice is produced in.
- **Kind**: thing
- **Values**: `spoken`, `written`, `both`
- **Value notes**:
  - `spoken`: speech: recordings, TTS, voice cloning, listening tests.
  - `written`: text: messages, emails, writing style, text generation.
  - `both`: the item applies to both voices as written (a rule about held-out data, a
    privacy rule, a judge bias that holds for audio and text).
- **Order**: by size of the repo's share, then the shared value.
- **Unsorted**: none.
- **Agreement**: Fleiss' κ 0.96, openai-gemini 0.94; 2026-11-28, 40 items (round 2), same raters. Round 1: 1.00, 1.00 (only 2 items were `both`).

### Trait (`trait`)

- **Question**: Which part of the voice is it about?
- **Principle**: the quality of the output the item would change or measure.
- **Kind**: property
- **Values**: `identity`, `expression`, `content`, `naturalness`, `whole-voice`
- **Value notes**:
  - `identity`: who it sounds or reads like: timbre, accent, speaker similarity,
    authorship.
  - `expression`: how something is said or written in one situation: emotion, style,
    stance, prosody, register, tone to an audience.
  - `content`: what is said: the words, pronunciation, intelligibility, meaning kept.
  - `naturalness`: whether it sounds or reads as made by a person, apart from whose it is:
    artefacts, noise, fluency, AI-detectability.
  - `whole-voice`: the voice as a whole, with no one part named: a licence for a cloning
    model, a runtime size, a privacy rule about the archive.
- **Order**: from who, to how, to what, to how well; the whole last.
- **Unsorted**: [`r20`](./samples.md#round-1-test-40) (stored F0, energy and durations), 2026-11-27, answered by the `whole-voice` redefinition (`expression`). [`h07`](./samples.md#held-for-round-2-40) (judges prefer longer text) and [`h13`](./samples.md#held-for-round-2-40) (self and other labels bias judges), 2026-11-28, answered by the new `whole-voice` near miss (`whole-voice` and `identity`).
- **Agreement**: Fleiss' κ 0.89, openai-gemini 0.87; 2026-11-28, 40 items (round 2), same raters. Round 1: 0.81, 0.77, when 6 of 8 disagreements involved `whole-voice`; after its redefinition, 2 of 4.

## Set B (alternative): area, modality, origin

`origin`: whose data or evidence the item works from: `own` (Jonathan's real takes or
messages), `synthetic` (made by a model), `others` (other people's corpora, speakers or
raters). It names the repo's central worry (hypotheses H3, "separately labelled
synthetic"), but in the bare test 5 of 12 items (a markup standard, a verifier rule, a
vocabulary) work from no data at all, so it would need a fourth value that is a
catch-all. Better as a stage facet inside `preparation` and `generation`.

## Set C (alternative): area, trait

Drops `modality`, since the file name (`spoken-*`, `written-*`) gives it for findings. It
does not for the 133 sources (a judge-bias paper serves both voices), and the competency
question 2 ("which findings apply to both voices?") needs it, so set A keeps it.

## Bare-facet test (step 5)

The 12 items `t01`-`t12` ([`samples.md`](./samples.md#bare-facet-test-12)), classified by
Claude on 2026-11-27 with only the value notes above, before any glossary entry was
written.

| Item | area | modality | trait | origin (set B) | Hesitation |
|---|---|---|---|---|---|
| `t01` EmoKnob emotion direction | representation | spoken | expression | own | |
| `t02` name the verifier with every similarity number | evaluation | spoken | identity | — | origin: no data |
| `t03` reading context matters | elicitation | spoken | expression | others | |
| `t04` OpenVoice | generation | spoken | identity | others | |
| `t05` diagnostics beside the main test | evaluation | spoken | content | — | bundles WER, similarity, F0, size, watermark |
| `t06` TSTBench | evaluation | written | expression | others | |
| `t07` Arctic's flat-voice rules | elicitation | spoken | expression | others | |
| `t08` match his pitch in voice conversion | generation | spoken | expression | synthetic | trait: his pitch is identity, per style is expression |
| `t09` MaryTTS | generation | spoken | whole-voice | — | area: platform used for EmotionML synthesis |
| `t10` our emotion and stance vocabulary | representation | spoken | expression | — | origin: no data |
| `t11` DNSMOS | evaluation | spoken | naturalness | others | area: also a check on takes (`preparation`) |
| `t12` parallel text across styles | elicitation | spoken | expression | own | |

Changes made from it (all before the glossary was written):

1. **Bundles**: "if an item names several things, classify the first one named" (as in
   ux and prompts), for `t05`.
2. **Identity or expression**: a trait that stays when he changes style (timbre, overall
   pitch range, accent, idiolect) is `identity`; one that changes with the style or the
   audience (per-style pitch, register) is `expression`. Written into both scope notes,
   for `t08`.
3. **A tool, model or platform** takes the area of what the item says it is used for; a
   metric used to check takes before training is `preparation`, used to judge outputs is
   `evaluation`. For `t09`, `t11`.
4. **Set B's `origin`** failed on 4 of 12 items with no data; kept only as an alternative.
5. `both` and `operations`, `governance`, `preparation` did not occur in 12 items; the
   build sample has them (`b01` preparation, `b31` governance, `b45` operations, `b56`
   both), so they stay for round 1 to test.

## Stage 2: evaluation area

**Status**: set A chosen by Jonathan, 2026-11-28 (process step 4, decision card). Round 1 kit in [`stage-2/rounds/round-1/`](./stage-2/rounds/round-1/). Samples:
[`stage-2/samples.md`](./stage-2/samples.md). Terms:
[`stage-2/harvest.md`](./stage-2/harvest.md).

These facets sort items whose `area` is `evaluation`. Stage 1's `modality` and `trait`
still apply to them. The questions below are ones that only this area asks.

### How these were found

- **Compared unlike build items**:
  - `e07`: held-out real takes, chosen before training.
  - `e03`: swapping answer order flips a judge's verdict.
  - `e29`: wording and scale move MOS.
  - `e34`: Jonathan's blind A/B as the primary test.

  Each is about a different part of an evaluation: the material judged, the judge, how
  the judgement is asked for, and what the result decides. Each has a different judge:
  any, an LLM, listeners, or him. Each sets the output against something different: his
  real take, another output, or nothing.
- **Reused the repo's own questions**: the primary test against milestone tests and
  "compare checkpoints, never accept a take" (`use`), and what a score is set against
  (`reference`). See the harvest's "own classifications".
- **Checked against general categories** (OBO Foundry Table 1):
  - `component` is a part of the evaluation.
  - `judge` is a role.
  - `reference` is a relation (what the output is compared with).
- **Reused prompts**: `judge` is prompts' `decider` (person, second model, rule), split
  for voice. Here "person" is either Jonathan or other people, and the difference matters
  more than any other.

**Set A (chosen)**: component, judge, reference.

### Component (`component`)

- **Question**: Which part of an evaluation is it about?
- **Principle**: the part that would have to change to change the item.
- **Kind**: thing
- **Values**: `test-material`, `judge-quality`, `procedure`, `use`
  - `test-material`: what is judged. Held-out sets, splits, leakage, test cases, the
    sentences and the real takes used as references.
  - `judge-quality`: whether a judge or metric can be trusted. Its agreement with people,
    its biases, what it misses, and its calibration on his data.
  - `procedure`: how the judgement is asked for and reported. The question's wording,
    the scale, pairing and order, the number of raters and items, and statistics.
  - `use`: what a result decides. Accepting a take, comparing checkpoints, choosing a
    teacher, a milestone or a reported claim.
- **Order**: the life of an evaluation: what is judged, by what, how it is asked, what it decides.
- **Unsorted**: none yet.
- **Agreement**: Fleiss' κ 0.91, openai-gemini 0.93; 2026-11-28, round 2, 22 in-area items of 30, Claude Opus 5.5, GPT-6.2-Astra, Gemini 4 Carbon High. Round 1: 0.95, 0.93 (24 items); 46 in all. `use` is thin (3 items).

### Judge (`judge`)

- **Question**: Who or what gives the verdict?
- **Principle**: the judge whose verdict the item is about. When the item applies
  whoever judges (a held-out set rule, a statistics rule), the value is `any-judge`.
- **Kind**: role
- **Values**: `jonathan`, `listeners`, `llm-judge`, `automatic-metric`, `any-judge`
  - `jonathan`: he judges. The primary test, the accent list, "sounds like me",
    ownership.
  - `listeners`: other people. Crowd or expert listeners and readers, MOS, MUSHRA.
  - `llm-judge`: a language model or audio language model asked in words (the stage-1
    term).
  - `automatic-metric`: an automatic metric or MOS predictor, including verifiers and
    embeddings used as scores (the stage-1 term).
  - `any-judge`: the item holds for every judge.
- **Order**: the person first, then other people, then models; the general case last.
- **Unsorted**: none yet.
- **Agreement**: Fleiss' κ 0.82, openai-gemini 0.87; 2026-11-28, round 2, 22 in-area items, same raters. Round 1: 0.95, 0.93. `jonathan` was used by no random test item (its 3 items fell in the build set), so probe rounds 3-5 (M9, 2026-11-29, indicative) tested it on 6 in-area items, all unanimous ([results](stage-2/rounds/round-5/results.md)).

### Reference (`reference`)

- **Question**: What is the output set against?
- **Principle**: what the judgement compares the output with.
- **Kind**: property
- **Values**: `alone`, `other-output`, `real-reference`, `request`
  - `alone`: judged on its own. MOS, naturalness predictors, AI-text detectors.
  - `other-output`: another system's or checkpoint's output. A/B, Elo, CMOS between
    systems.
  - `real-reference`: his real take or real writing. Speaker similarity, the hidden
    reference, authorship against his corpus, held-out real data.
  - `request`: what was asked for. Identifying the requested style, the accent word
    list, instruction following, keeping the words (WER against the text).
- **Order**: from nothing, to another output, to his real data, to what was asked.
- **Unsorted**: none yet.
- **Agreement**: Fleiss' κ 0.92, openai-gemini 0.88; 2026-11-28, round 2, 22 in-area items, same raters, after a rule for items that name no comparison. Round 1: 0.95, 1.00.

### Set B: component and judge

Drops `reference`. Two facets make a grid (spec S2). It loses the repo's split between
judging against his real take and judging alone, which is the main reason a predictor
like UTMOS can prefer a flattened clone (Singlish: real speech 2.50, flattened clones
3.3).

### Set C: judge, reference, grain

Swaps `component` for **Grain** (`grain`): *What level does the result hold at?* Values:
`clip` (one take or message), `system` (a model ranked over a set), `both`. This is the
2026-11-28 sources' main finding: judges rank systems well and single clips badly. But in
the bare test, 7 of 12 items do not say which level they hold at. So `clip-level` and
`system-level` work better as glossary terms in the scope notes of `llm-judge` and
`mos-predictor`.

### Bare-facet test (step 5), Set A and Set C's grain

Claude classified the 12 items `et01`-`et12`
([`stage-2/samples.md`](./stage-2/samples.md)) on 2026-11-28, with only the value notes
above and before any stage-2 glossary entry was written. "Out" means the item is not in
the area, so the remaining facets are left blank (–).

| Item | in area | component | judge | reference | grain (C) | Hesitation |
|---|---|---|---|---|---|---|
| `et01` content-independent style embedding | yes | judge-quality | automatic-metric | real-reference | – | grain: not said |
| `et02` ownership only when he wrote it | yes | use | jonathan | alone | – | component: what "his" means; `use` or `judge-quality` |
| `et03` LLM judges for personal style | yes | judge-quality | llm-judge | other-output | – | |
| `et04` metrics on expressive speech | yes | judge-quality | automatic-metric | alone | system | |
| `et05` P.800 ACR | yes | procedure | listeners | alone | – | |
| `et06` self and other labels bias judges | yes | judge-quality | llm-judge | other-output | – | reference: the source compares pairs |
| `et07` Gemini on English pairs | yes | judge-quality | llm-judge | other-output | clip | |
| `et08` style-transfer metrics meta-evaluation | yes | judge-quality | automatic-metric | real-reference | – | reference: the source text, not his |
| `et09` LUAR not yet stored | no | – | – | – | – | a to-do note, no content |
| `et10` AudioSeal | no (governance) | – | – | – | – | |
| `et11` Llasa | no (generation) | – | – | – | – | its verifiers are a `reward` |
| `et12` accent: Vox-Profile's one English class | yes | judge-quality | automatic-metric | request | – | reference: an accent label from a classifier, so `request` or `alone` |

**Result**: 9 of 12 items are in the area, and all 9 take a value in every Set A facet.
`judge-quality` carries 7 of the 9, because the 2026-11-28 sources are mostly about
judges. The build sample spreads more evenly:

- `test-material`: `e07`, `e15`, `e39`
- `procedure`: `e10`, `e18`, `e29`
- `use`: `e02`, `e19`, `e34`

Grain is not stated in 7 of the 9 in-area items.

Changes made from the test, before any glossary entry:

1. **`real-reference` means a real human reference.** It covers a real text by another
   author when the item is about a metric's method (`et08`). His own real data is the
   usual case in the designs, not the rule.
2. **A classifier's label** (an accent class, an emotion class) is `request` when it is
   checked against what was asked, and `alone` when it only describes the output.
3. **Items that are not in the area**: raters answer `in_area` first, as in prompts stage
   2. The sample includes some on purpose, because the word filter lets them in.

## Stage 3: generation area

**Status**: set A chosen by Jonathan, 2026-11-28 (process step 4, decision card). Round 1 kit in [`stage-3/rounds/round-1/`](./stage-3/rounds/round-1/). Samples:
[`stage-3/samples.md`](./stage-3/samples.md). Terms:
[`stage-3/harvest.md`](./stage-3/harvest.md).

These facets sort items whose `area` is `generation`. Stage 1's `modality` and `trait`
still apply.

### How these were found

- **Compared unlike build items**:
  - `g16`: the reference clip carries its conditions.
  - `g21`: DPO.
  - `g08`: about 1:10 synthetic to real, tested at 0-20 h.
  - `g34`: HiFi-GAN.

  Each changes a different thing to make the output more his: the input, training on
  choices, the training data, or a part of the model. Each learns from a different source:
  his own data, others' corpora, synthetic audio, or a mix.
- **Reused the repo's own questions**: written-methods' "prompting, retrieval,
  refinement, training", and the bake-off's zero-shot against lightly fine-tuned
  (`method`). The synthetic-augmentation doc's real, synthetic and others' data
  (`origin`), which stage 1 set B proposed for this stage.
- **Checked against general categories**:
  - `method` is a process (sorted by what it changes).
  - `origin` is a quality of the data.
  - `model` is a role.

**Set A (chosen)**: method, origin.

### Method (`method`)

- **Question**: What does it change to make the output more his?
- **Principle**: the thing that would change. For a model paper, the method the item
  says the model is used with here.
- **Kind**: happening
- **Values**: `input`, `weights`, `preference`, `data`, `architecture`
  - `input`: what the model is given at run time, with no training. Reference clips,
    zero-shot cloning, style instructions, few-shot examples, retrieval, style profiles,
    refinement, inference-time search.
  - `weights`: training on targets. Fine-tuning, adapters, partial fine-tuning,
    training from scratch, distillation into a student.
  - `preference`: training on choices or scores. DPO, listwise optimisation, RL with a
    reward, learning from his edits.
  - `data`: what training data is made or mixed. Synthetic data, augmentation, voice
    conversion, ratios, model collapse, what is kept out of the pool.
  - `architecture`: the model's design. Vocoder, codec, tokens, speaker encoder, size,
    style inputs.
- **Order**: from run time to training to data to the model's design.
- **Unsorted**: none yet.
- **Agreement**: Fleiss' κ 0.97, openai-gemini 1.00; 2026-11-28, round 3, 36 in-area items of 40, Claude Opus 5.5, GPT-6.2-Astra, Gemini 4 Carbon High. Round 1: 0.94, 0.91; round 2: 0.89, 0.84.

### Origin (`origin`)

- **Question**: Whose data does it learn from or copy?
- **Principle**: the source of the speech or text the method uses to sound like
  Jonathan, when it is used as the item says. Judge the method, not the paper's test
  set: a model tested on other speakers but given his reference clip, his takes or his
  messages is `real-data` (revised after round 1, where one rater read the test sets).
- **Kind**: property
- **Values**: `real-data`, `synthetic-data`, `others-data`, `mixed-data`
  - `real-data`: his real takes or messages (the stage-1 term), including zero-shot
    cloning from his reference clip, few-shot prompts with his texts, fine-tuning on his
    takes, and his takes rearranged. A model's own outputs used only as the losing side
    of a pair or as a failed draft (DITTO, TICL) leave it `real-data`. So does a model
    or architecture paper whose test corpus (LJ Speech, VCTK) is not its point: it would
    be trained on or given his data here (added after round 2). So do his choices or edits
    on generated outputs, even when both sides are model-made: the choice is his (Jonathan,
    2026-11-29).
  - `synthetic-data`: made by a model: teacher audio, voice-converted audio, generated
    text (the stage-1 term).
  - `others-data`: the method itself learns from other people's corpora, speakers or
    raters: pretraining as the point, others' expressive or style data, one other
    speaker's corpus used to learn a style, others' speech with machine-written captions
    (the speech decides, not its labels), generic preference data or rewards.
  - `mixed-data`: the item is about combining them: ratios, real plus synthetic, collapse,
    how much of a fixed total comes from the target speaker.
- **Order**: his, a model's, other people's; the mix last.
- **Unsorted**: none. [`gp03`](./stage-3/rounds/round-4/items.csv) (his A/B choices on generated clips kept as preference data; real-data / synthetic-data / synthetic-data, 2026-11-29) was answered by Jonathan the same day: `real-data`, the choice is his. To retest in the next round on this facet.
- **Agreement**: Fleiss' κ 0.77, openai-gemini 0.73; 2026-11-28, round 3, 36 in-area items, same raters ([results](stage-3/rounds/round-3/results.md)). Failed rounds 1 (0.57, 0.45) and 2 (0.71, 0.59) before the rule "judge the method as used for Jonathan". `mixed-data` is thin (3 items, none in round 3).

### Set B: method, origin, model

Adds **Model** (`model`): *Which model is it about?* Values: `teacher`, `student`,
`writing-model` (the model that drafts his messages). In the bare test it was clear for
spoken items. For written items it was not: the cloud model is both the "teacher" of a
local model and the production writer (`g33`). It also mostly repeats `modality`.

### Set C: method only

One facet would need the stage-1 facets to carry everything else, and it loses the repo's
central worry (hypothesis H3, keep synthetic data separately labelled), which `origin`
names.

### Bare-facet test (step 5), Set A and Set B's model

Claude classified the 12 items `gt01`-`gt12` on 2026-11-28. "Out" means the item is not in
the area, so the remaining facets are left blank (–).

| Item | in area | method | origin | model (B) | Hesitation |
|---|---|---|---|---|---|
| `gt01` reproduce tiny-voca on his speech plus teacher data | yes | weights | mixed-data | student | |
| `gt02` splice real recordings at parse boundaries | yes | data | real-data | student | origin: rearranged real audio is `real-data`, not `synthetic-data` |
| `gt03` F0-conditioned augmentation with others' speech | yes | data | mixed-data | student | |
| `gt04` a codec round-trip strips watermarks | no (governance) | – | – | – | |
| `gt05` personalisation tricks detectors | no (evaluation) | – | – | – | |
| `gt06` cross-speaker style transfer by VC | yes | data | synthetic-data | student | origin: others' speech converted into his timbre; `synthetic-data` (model-made) |
| `gt07` model collapse; keep 10% real | yes | data | mixed-data | student | |
| `gt08` OpenVoice | yes | input | others-data | teacher | method: a tone-colour converter at run time |
| `gt09` F5-TTS | yes | input | others-data | teacher | method: model paper; used zero-shot |
| `gt10` never train on earlier rounds' outputs, never Azure | yes | data | synthetic-data | student | |
| `gt11` natural-language guidance with synthetic annotations | yes | input | others-data | teacher | method: the paper trains on machine labels (`data`), but the item is about describing a style in words |
| `gt12` reference clips of 8-12 s | yes | input | real-data | teacher | origin: his reference clip is `real-data` |

**Result**: 10 of 12 items are in the area, and all 10 take a value in both Set A facets.

- **`data`**: 5 items. It carries most of the bare test, because `synthetic-augmentation`
  is a large share of the population. The build sample has `weights` (`g07`, `g11`),
  `preference` (`g21`, `g26`) and `architecture` (`g34`, `g01`).
- **Set B's `model`**: clear on all 10, but only on spoken items. On the written build
  items, it is unclear on 4 of 6.

Changes made from the test:

1. **A model paper** takes the method the item says the model is used with here. It
   takes `input` for a zero-shot teacher and `weights` for a model the item fine-tunes.
2. **Rearranged real audio** (splicing, speed or pitch shifts of his takes) is `real-data`.
   Audio a model made, even from his takes, is `synthetic-data`. This follows stage 1's
   `real-data` near miss.
