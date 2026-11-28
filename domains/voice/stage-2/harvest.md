# Voice taxonomy, stage 2 (evaluation area): term harvest

**In one line**: the words voice-research uses for judging how close the output is, counted
at `5af9937`. They fall into six synonym sets and five homonyms. The repo has its own
classifications, which became the facet options, and a list of terms that stage 2 should
define.

**In plain words**: stage 1 already named the main tools: listening test, LLM judge,
automatic metric, held-out set, pairwise judgement and calibration. Stage 2 asks how one
evaluation differs from another. The differences are who judges, what the output is set
against, and which part of the evaluation an item is about. Stage 2 also names the ideas
the 2026-11-28 sources added: whether a judge's agreement holds for one clip or only for
ranking systems, judge biases, and Jonathan's own test as the primary outcome.

## How counted

[`../count_area.py`](../count_area.py) `evaluation`, case-insensitive, whole words.

- **"area docs"**: `spoken-evaluation.md` and `written-evaluation.md`.
- **"all"**: every topic doc, every design doc, and the 172 source READMEs.
- **"files"**: the number of files in "all" that contain the word.

Process step 3 ([`design/process.md`](../../../design/process.md)).

## Counts

| Word | area docs | all | files |
|---|---|---|---|
| MOS | 8 | 270 | 62 |
| CMOS | 0 | 50 | 20 |
| SMOS | 1 | 31 | 12 |
| MUSHRA | 3 | 40 | 13 |
| ACR | 1 | 21 | 4 |
| listening tests? | 0 | 58 | 44 |
| listeners? | 9 | 240 | 80 |
| raters? | 3 | 80 | 48 |
| pairwise, A/B, forced[- ]choice | 19 | 196 | 73 |
| judg\w* | 34 | 516 | 83 |
| metrics? | 6 | 171 | 77 |
| WER, CER | 1 | 456 | 82 |
| speaker similarity, SIM-?o?\b, SECS | 1 | 249 | 67 |
| UTMOS\w*, DNSMOS, NISQA, Audiobox | 13 | 245 | 41 |
| held[- ]out | 4 | 135 | 86 |
| leak\w* | 1 | 80 | 41 |
| splits? | 6 | 113 | 54 |
| hidden reference | 4 | 13 | 3 |
| baselines? | 0 | 182 | 99 |
| system[- ]level | 1 | 15 | 7 |
| (utterance, sentence, clip, per[- ]clip)[- ]?level, per[- ]clip, per[- ]take | 4 | 82 | 48 |
| bias\w* | 3 | 83 | 31 |
| position bias, both orders, display order | 6 | 33 | 15 |
| self[- ]preference | 5 | 33 | 6 |
| calibrat\w* | 5 | 67 | 35 |
| agreement, kappa, κ, correlat\w*, SRCC, Spearman, Pearson | 10 | 223 | 65 |
| primary (outcome, test) | 2 | 3 | 3 |
| milestones? | 1 | 2 | 2 |
| significan\w*, confidence intervals?, statistic\w* | 1 | 113 | 61 |
| real takes? | 4 | 72 | 48 |
| Elo, ELO | 1 | 28 | 9 |
| authorship, LUAR, stylometr\w* | 17 | 220 | 42 |
| detect\w* | 5 | 132 | 35 |
| instruction[- ]following, InstructTTSEval | 0 | 20 | 6 |
| identification, hit rates? | 4 | 20 | 9 |
| rationales? | 2 | 17 | 7 |
| test cases?, test sets?, test sentences? | 0 | 61 | 35 |
| benchmarks? | 0 | 104 | 54 |
| accent (test, similarity, list) | 1 | 9 | 7 |
| ownership, sounds like (me, you, him) | 2 | 29 | 15 |

## Synonym sets

1. **Jonathan's own test**: primary test, primary outcome, "which sounds like you?", "which
   would you rather send?", blind A/B by him (`e02`, `e34`). This is a pairwise
   judgement by Jonathan against his own real take or real reply. Both topic docs make it
   the main outcome, and the coverage audit says no source studies it. Proposed term:
   `primary-test`.
2. **Scores predicted by a model trained on listening tests**: MOS predictor, UTMOS,
   UTMOSv2, DNSMOS, NISQA, Audiobox PQ (`e24`, `e40`). They are automatic metrics, but
   trained to imitate MOS, which is why they inherit its question. Proposed term:
   `mos-predictor`.
3. **Agreement with people**: agreement, correlation, SRCC, Spearman, Pearson, κ. At two
   levels: **system-level** (ranks models) and **clip-level** (also per-utterance,
   per-sentence, per-take), and the two come apart sharply. For audio LLM judges the
   ρ is 0.77-0.94 at system level and 0.20-0.26 at clip level (`et07`, `e24`). The
   proposed terms are `system-level` and `clip-level`, as values or near misses of a
   `grain` idea (Set C).
4. **Judge biases**: position bias (both orders, display order), self-preference,
   length preference, loudness ("louder, longer, livelier"), label bias, shared extractor
   bias (`e03`, `e09`, `e16`, `e22`, `e33`, `et06`). Proposed term: `judge-bias`, with
   `position-bias` and `self-preference` as narrower terms. They cover both voices, and
   round 2 sorted them as `whole-voice` (`h07`, `h13`).
5. **Secondary measures beside the main test**: diagnostics, WER, similarity, F0 spread,
   size and the watermark check (stage 1 `t05`). Proposed term: `diagnostic`.
6. **Test material**: test cases, test sentences and test sets. EmergentTTS-Eval's hard
   cases are grown by an LLM from seed sentences (`e15`). Stage 1 kept `held-out-set` for
   his own real takes. A test case written to probe a model is a different thing. Proposed
   term: `test-case`.

## Homonyms

1. **reference**: the hidden reference in MUSHRA, a real take; the reference clip given to
   a cloning model; and "reference-based" metrics, which compare against a real take. Stage
   1 named `hidden-reference` as the fix and gave it no entry. Stage 2 adds it.
2. **judge**: an LLM judge, Jonathan judging, and listeners judging. "Judge" alone stays an
   alias of `llm-judge`. People are `listening-test` raters or `primary-test`.
3. **verifier**: harvest homonym 8, plus speaker and authorship verifiers used as metrics
   (`e28`, `e13`).
4. **baseline**: a comparison system in a test (`baseline`, stage 1), and a "baseline"
   score.
5. **benchmark**: a published suite (`benchmark`, exactMatch prompts), and an "own
   benchmark" of his data, which the repo calls the held-out set.

## The repo's own classifications

- **`spoken-evaluation.md` "What we conclude" 2-4**: identity, expression, accent and
  naturalness tests. This is stage 1's `trait` facet.
- **Primary test and milestone tests** (`e34`): Jonathan's test runs every round, and a
  listening test with other people runs at milestones. This is the `judge` question and a
  `use` value.
- **Never accept a take on a judge's score; compare checkpoints with it** (the coverage
  audit, spoken 5). The same judge is allowed for one use and not another, which is the
  `use` question.
- **What a score is set against**: his real take (speaker similarity, the hidden
  reference, authorship to his corpus), another system (A/B), what was asked
  (identification of the requested style, the accent list, instruction following), or
  nothing (MOS, predictors). This is the `reference` question.
- **Methods by people** (P.800 ACR, CMOS, MUSHRA, forced choice): kept as identifiers of
  the standards (stage 1, out of scope).

## Terms for the stage-2 glossary

These are drafted after Jonathan chooses the facet set. They are listed here so that the
choice can be judged.

- `primary-test`
- `hidden-reference`
- `mos-predictor`
- `system-level` and `clip-level`
- `judge-bias`, with `position-bias` and `self-preference`
- `diagnostic`
- `test-case`
- `identification-test`
- `instruction-following`
- `milestone-test`
- `significance`

## Stage-1 entries this touches (revision pass, M8)

- `llm-judge`: add audio LLM judges to the scope. They are already covered by "rate or
  compare outputs", so this is a clarification.
- `automatic-metric`: near miss to `mos-predictor` and `reward`.
- `listening-test`: its scope includes Jonathan's own blind tests, so `primary-test` is a
  narrower term of it (spoken), and of `pairwise-judgement` (both voices).
- `pairwise-judgement`: near miss to `preference-data`. This was added 2026-11-28 and is
  already there.
- `held-out-set`: near miss to `test-case`.
- `leakage`: add "reward and metric the same model" (Llasa) as a case, or keep that in
  `reward`'s near miss only.
- `calibration`: check it against `system-level` and `clip-level`.
