# Voice taxonomy: changelog

Every change as a named operation (spec G4), newest day first. The approving agent is
named on each line (G1); Jonathan can reverse any of them.


## 2026-12-24

- **redefine** (parent recorded) `requested-style` and `observed-style` under `style`, which their definitions already named as the parent (T4).
  `style` leaves their Related, since a pair is never both (T1). Non-breaking. Proposed by: Claude. Approved by: Claude (J8).
- **redefine** (corrected, non-breaking) `listening-test`: Kind is `happening`, not `thing`. Its children
  `milestone-test` and `identification-test` were already happenings, so the records contradicted each other;
  the widened T5 check and the reasoner (`tools/check_ontology.py`) both found it. The definition is unchanged.
  Proposed by: Claude. Approved by: Claude (J8).

## 2026-12-02

- **rename** `diarization` → `diarisation` (label and ID, before the term reached `main`;
  "diarization" kept as an alias), at Jonathan's ask for British spellings. Breaking:
  write "diarisation" for "diarization" in voice-research's own prose (product names such
  as DiariZen and Nemotron 3 Diarization, quotes, and the strata-models role `diarize`
  keep theirs). Decided by: Jonathan.

## 2026-12-01

- **add** `diarisation`, `speaker-identification`, `enrolment` and `active-speaker-detection`
  (new "who-is-speaking" group, `candidate`), answering requests `issue-58` to `issue-61`
  from voice-research's who-is-speaking pass (`6cb774a`). British spellings "diarisation" and
  "enrolment" (J8 item 12, Jonathan 2026-12-02); "diarization" and "enrollment" are aliases. Its two docs go on the
  `area` facet's Unsorted list: no value fits, pending Jonathan's call on scope and a round.
  `map.md` links to `visual:recognition`, `visual:embedding` and `visual:identity-record`.
  Proposed by: Claude, weekly intake.
- **redefine** (clarified, widened, non-breaking) `speaker-verifier`: scope names its use in
  diarisation and speaker identification; the item is sorted by its use, not the term.
  Answers `issue-62`. Proposed by: Claude, weekly intake.

## 2026-11-30

- **rename** `preference` (stage-3 method value) "preference" → "preference training"
  (ID kept, old label as an alias), after the J35 label audit and a paired name test
  (`design/label-audit-name-test/results.md`, 6 of 6 against 4 of 6). Breaking: write
  "preference training" for the method value; "preference data" is unchanged. Approved by:
  Claude (G1), on Jonathan's choice to apply the labels that win the test.

## 2026-11-29

- **add** `speaker-verifier` (stage 2 term), `parallel-set` and `intensity-ladder` (kernel, elicitation), all `candidate`, answering requests `issue-37`, `issue-38` and `issue-39` from the voice-research taxonomy pass. **Redefine** (clarified, non-breaking) `speaker-similarity`, `speaker-encoder` and `reward` to point to `speaker-verifier`; no edge moves. Proposed by: Claude.

- **merge** `coaching` into `style-instruction`, and **rename** `style-instruction` "style instruction" → "delivery direction" (ID kept): one term for a cue on how to say a line, whether shown to Jonathan or sent to a TTS model; the receiver is sorted by `area`. `coaching` is `deprecated`, Replaced by `style-instruction`. Decided by Jonathan on the interview card. Breaking: write "delivery direction" for "coaching" and "style instruction"; "coaching demo" and "coaching experiment" (S1) keep their names.
- **rename** `identification-test` "identification test" → "style identification test" (ID kept, old label an alias), with a near miss for telling his voice from a clone. Decided by Jonathan.
- **redefine** (clarified) `origin`: his choices or edits on generated outputs are `real-data` even when both sides are model-made; `gp03` leaves Unsorted. Decided by Jonathan.

- **record** judge pass 3 (`1fc6652`) and stage 2 round 5 (`23a071d`): 2 of 5 drafts shortlisted, both unanimous `jonathan`; the value now has 6 in-area test items, all unanimous (M9, indicative). Proposed by: Claude.

- **record** judge pass 2 (`a87e751`): 3 of 8 revised drafts pass both judges; stage 2 round 4 (`6a4cbb1`): all three shortlisted items unanimous on every facet; `jonathan` at 4 in-area test items. **add** a second probe batch (5 drafts, judge prompt 3, round-5 kit). Proposed by: Claude.

- **record** the first judge pass on the probe drafts (`7032103`): 1 of 9 passed both judges; 7 revised once on their notes, `d06` dropped. **add** judge pass 2 and the stage-2 round-4 rater kit on the 8 revised drafts (M9). Proposed by: Claude.

- **record** stage 3 round 4 (probes, `b0b5183`): 9 of 9 in the area, the 3 mixing items unanimous `mixed-data` (6 test items in all); `gp03` to Unsorted (his A/B choices on generated clips; proposed `real-data`). **record** stage 2 round 3 results. Proposed by: Claude.

- **record** stage 2 round 3 (quoted probes, `b334485`): 6 of 12 in the area (the experiment rows went to generation or elicitation by majority); `jonathan` unanimous on 5 of 12 items, 2 of them in the area. **add** 9 written probe drafts (`stage-2/probes/`) and a judge prompt (M9 steps 2-3). Proposed by: Claude.

- **add** stage 3 round 4: 9 probe items quoted from the design docs (`gp01`-`gp09`; 3 about mixing data, 6 near misses), because `mixed-data` had 3 test items (M9). Proposed by: Claude.

- **add** stage 2 round 3: 12 probe items quoted from voice-research's design docs (`ep01`-`ep12`), to test the `judge` value `jonathan` and the thin `use`, after Jonathan chose "Write probe items first" on the decision card. Picked by hand, so indicative. Proposed by: Claude.

## 2026-11-28

- **record** stage 3 round 3 (`f8a5c79`): 36 of 40 in the area; Fleiss' κ `method` 0.97, `origin` 0.77; openai-gemini 1.00, 0.73; pass (J23). `mixed-data` thin (3 items over three rounds). Proposed by: Claude.

- **record** stage 2 round 2 (`bb891c3`): 22 of 30 in the area; Fleiss' κ `component` 0.91, `judge` 0.82, `reference` 0.92; openai-gemini 0.93, 0.87, 0.88; pass (J23), 46 in-area test items over two rounds. Gap: no test item used `jonathan` (its 3 items are in the build set; the population is exhausted), `use` has 3; put to Jonathan. **record** stage 3 round 2: `method` 0.89 (pair 0.84), pass; `origin` 0.71, pair 0.59, **fail**. **redefine** (clarified) `origin` and the scope of `others-data` again: model and architecture papers take the data they would be given here; the speech decides, not its captions; rewards not about him are others' data. **add** a fresh set `gf01`-`gf40` (same seeded draw continued) and the round-3 kit. Proposed by: Claude.

- **record** stage 2 round 1 (run on omarchy, `509744e`): 24 of 40 items in the area; Fleiss' κ `component`, `judge` and `reference` 0.95, openai-gemini 0.93, 0.93, 1.00; pass (J23), but below M3's 30 items, so round 2 on the 30 held items. Name test 22 of 25 pass; `identification-test`, `test-case` and `use` stay `candidate`. **record** stage 3 round 1: 31 of 40 in the area; `method` 0.94 (pair 0.91), pass; `origin` 0.57 (pair 0.45), **fail**: one rater read the papers' test sets. Name test 20 of 20 pass. **redefine** (clarified) the `origin` principle and values in `facets.md`, and the scope of `others-data` and `mixed-data` (and the near miss of `others-data`): judge the method as used for Jonathan, not the paper's test set; own outputs used only as negatives leave it `real-data`. **add** the round-2 kits (`stage-2/rounds/round-2/`, 30 items; `stage-3/rounds/round-2/`, 40 items) with a `reference` rule for items that name no comparison. Proposed by: Claude.

- **add** 13 stage-2 terms (`primary-test`, `milestone-test`, `hidden-reference`, `mos-predictor`, `system-level-agreement`, `clip-level-agreement`, `judge-bias`, `position-bias`, `self-preference`, `diagnostic`, `test-case`, `identification-test`, `instruction-following`) and 11 stage-3 terms (`augmentation`, `voice-conversion`, `distillation`, `inference-time-search`, `refinement`, `model-collapse`, `real-to-synthetic-ratio`, `vocoder`, `codec`, `speaker-encoder`, `bake-off`), all `candidate`, from the stage harvests. **Redefine** (clarified) `llm-judge`: audio language models named in the scope; back to `candidate` for the stage-2 name test (M8). Proposed by: Claude.

- **decide** stage 2 facet set A (`component`, `judge`, `reference`), by Jonathan on the decision card (process step 4). **Add** the round-1 kits for stages 2 and 3 (`stage-N/rounds/round-1/`, 40 items each, prompts from `make_stage_prompts.py`, seeds 81-83 and 91-93); **decide** stage 3 facet set A (`method`, `origin`), by Jonathan on the decision card. Proposed by: Claude.

- **add** stages 2 (evaluation) and 3 (generation), after Jonathan said "yes to all" to starting both (process steps 1-5). Each has seeded samples drawn at voice-research `5af9937` by `sample_area.py` (seed 20261128): evaluation 122 items, generation 132. Each also has a harvest made with `count_area.py`, and facet options with a bare-facet test in `facets.md`. Recommended sets: evaluation `component`, `judge`, `reference`; generation `method`, `origin`. Competency questions 14-24. Proposed by: Claude; the facet sets are Jonathan's choice.

- **add** `assisted-message`, `preference-data`, `reward` and `style-instruction` as `candidate`, after
  the research update at voice-research `5af9937` (39 new sources). **Redefine** (clarified, non-breaking)
  the near miss of `fine-tuning` (now points to `preference-data`), and the definition, scope and near
  miss of `real-data` ("produced or sent": assisted messages are real data, tagged; a widening that keeps
  every earlier case, R4). **Map** `style-instruction` relatedMatch `prompts:model-prompt`; assistant
  memory uses `prompts:memory`. **Record** the update check in `harvest.md`: counts before and after,
  homonym 8 ("verifier"), no alias drift in the new prose, and every new source sorted by the three
  facets with none Unsorted. Approved by: Claude (G1), after Jonathan said "See updated research".

- **map** `retrieval` broadMatch `prompts:retrieval` and "model prompt" closeMatch
  `prompts:model-prompt`, after `prompts` answered requests #20 and #21. Voice docs keep
  "model prompt". Approved by: Claude (G1).
- **record** round 2 (run on omarchy, `9debcd7`): Fleiss' κ area 0.87, modality 0.96,
  trait 0.89; openai-gemini 0.91, 0.94, 0.87; pass (J23). `h07` and `h13` (LLM-judge
  biases) to Unsorted, answered by a new `whole-voice` near miss. Name test: 2 of 4 retested
  labels pass with both readers. **approve** `style`; `coaching` stays `candidate` (both
  readers read it as feedback on takes; first scored a pass, corrected after review on #31). **redefine**
  `whole-voice` (judge-bias near miss) and `demonstration` (near miss: not a walkthrough of
  the process); both stay `candidate`. **fix** `sample.py`: no sentence break after "e.g."
  (it had cut `h36`); the stored draw is unchanged. Approved by: Claude (G1).
- **add** the round-2 kit in `rounds/round-2/`: the 40 held items `h01`-`h40`, three shuffled
  prompts (seeds 71-73) with the `whole-voice` rule as redefined, and a name test of the 4 changed labels.
  Proposed by: Claude, after Jonathan said "yes please" to round 2 and the rename pass.

## 2026-11-27

- **adopt** stage 1 (process step 10): `scope.md` status `in use`; 58 entries `approved`,
  4 left `candidate` (changed below) for round 2. T10: all 13 competency questions are
  answered (`rounds/round-1/review.md`). Approved by: Claude (G1). Jonathan can veto.
- **rename** `demonstration` → "coaching demo" (ID kept, "demonstration" kept as an
  alias): both name-test readers read it as an example shown to a model. **Redefine**
  `coaching` (excludes feedback after a take), `style` (near miss for the habit sense) and
  `whole-voice` (a part named through a metric or model counts as named; stored features
  default to `expression`). Approved by: Claude (G1).
- **record** round 1 (run on omarchy, `f05f2e0`): Fleiss' κ area 0.96, modality 1.00,
  trait 0.81; openai-gemini 0.97, 1.00, 0.77; pass (J23). `r20` goes to Unsorted (three
  different values). Name test: 59 of 62 labels (95%), each reader 60 of 62.
- **decide** facet set A (`area`, `modality`, `trait`), by Jonathan on the decision card,
  process step 4.
- **add** the round-1 kit in `rounds/round-1/` (40 items `r01`-`r40`, three shuffled
  prompts, name test of 62 labels). Proposed by: Claude.
- **add** `map.md` (requests filed as issues #20, #21): `eval`, `benchmark` exactMatch `prompts`; `language-model` closeMatch;
  `llm-judge` broadMatch `prompts:second-model`; `recording-session` relatedMatch
  `prompts:session`; two requests to `prompts` (clarify "prompt", new `retrieval`).
  Proposed by: Claude, after Jonathan asked that voice align with `prompts`.
- **add** 15 `candidate` values of proposed facet set A (`area`, `modality`, `trait`)
  and 47 `candidate` kernel terms; T1-T6 clean apart from the listed `operations` flag.
  Approved by: Claude (G1); label choices listed in `glossary.md` for Jonathan's veto.
- **add** `facets.md`: sets A, B, C and a bare-facet test on `t01`-`t12` (four
  hesitations, four rule changes before the glossary). Facet choice is Jonathan's
  (process step 4).
- **add** the domain, `draft`: `scope.md` (staged under M1: 329 items, over 300),
  `sample.py`, `items-all.csv` and `samples.md` (152 items drawn at voice-research
  `d02cddc`, seed 20261127), `harvest.md`. Item excerpts are public here by Jonathan's
  choice (2026-11-27), though voice-research is private. Proposed by: Claude, at
  Jonathan's request "create a new taxonomy for the voice-research repo".
