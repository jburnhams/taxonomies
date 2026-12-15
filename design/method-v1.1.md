# Method version 1.1: changes for large domains (proposed)

**In one line**: ten changes to process v1 and spec v1 that the prompts domain needs
because it is about thirty times the size of ux: build in stages, draw samples by a
written rule, test on more items, rate with three model families, say how a rater run
through an agent CLI is kept clean, and check a round's report against its evidence.

**In plain words**: the ux taxonomy was built from about 100 short catalogue rows; one
pass and two raters were enough. The prompts repo has about 1,000 sections over 815,000
words. Doing it in one pass would mean hundreds of words tested on 30 items, which shows
little about any one of them. So we split the work into stages, test on bigger samples,
and use three raters instead of two, one of them not from the family that wrote the
definitions.

**Status**: proposed 2026-11-26, not adopted (◆ J20-J22, J24-J26, J33, J34, J36 in
[`decisions.md`](./decisions.md)). The prompts domain (`domains/prompts/`) follows these
proposals while they are open, as v1 did with its open recommendations; each one says
what it changes. When Jonathan adopts them, they are folded into
[`process.md`](./process.md) and [`spec.md`](./spec.md) and both become version 1.1.
Citations follow the spec's rules: a stored source with page or section, ⚠ where the
best source is not stored, "reasoning" where none is claimed.

## Why v1 needs changing

v1 was written before any domain was built, and its sizes (J7: build 30-60, test 30) were
"prior knowledge" with no stored source ([`process.md` step 2](./process.md#step-2-collect-the-samples)).
ux met them easily: 53 build items, κ 0.78-1.00 on 30 items. The prompts repo differs in
three ways that matter:

1. **Size**: 1,070 sections in the analysis docs alone, 584 left after filtering
   (`domains/prompts/samples.md`), against ux's 109 items in total.
2. **Many areas**: tools, context, control, coordination, output, evals and operations
   each have their own vocabulary (approval modes, risk dimensions, memory types), and
   their own existing classifications inside the docs.
3. **The author is a rater**: Claude drafts the definitions and is rater A, so agreement
   between Claude and one other model partly measures how well the other model reads
   Claude's prose (reasoning; not a stored finding).

## M1. Build a large domain in stages, inside one context (◆ J20)

- **Change**: when a domain has more than about 300 candidate items or more than about
  six distinct areas, build it in stages. **Stage 1** covers the kernel (the words every
  area uses) and one facet that sorts every item into an area. **Each later stage** takes
  one area, adds facets that only make sense there, and adds that area's terms. Every
  stage is a full run of steps 2-10, with its own samples, rounds and adoption. All
  stages share one `domains/<name>/` folder and one glossary, so a word keeps one
  meaning across areas.
- **Why**: Ranganathan's Colon Classification gives each main class its own facet
  formula, so History is sorted by "[Community], [Constituent]: [Problem]. [Period]"
  while other classes have their own ([Colon Classification 6th ed., rules 05112-05114][cc]).
  A domain's areas are main classes in this sense. Splitting into separate bounded
  contexts instead would let one word mean two things in two areas, which a context
  exists to stop ([Evans p. 2][ev]); shared terms across contexts need a shared kernel
  that changes only with every owner's agreement ([Evans p. 31][ev]), which is heavy for
  one owner. Denton's step 1 already says "In a large domain, get enough to cover all
  foreseen possibilities" ([Denton §2.3 step 1][den]); staging is how to do that without
  testing everything at once. Clio does the same thing at scale: base clusters first,
  then "a multi-level hierarchy" over them ([Tamkin et al. §2][tam]).
- **Changes**: process steps 1 and 2 (stages are written in `scope.md`); spec §2 adds a
  **Stages** field to `scope.md`.

## M2. Write the item unit and population down, and draw by a seeded rule (◆ J21)

- **Change**: before drawing, `samples.md` states what one item is, which files the
  population comes from, the filters, and the seed. Items are drawn by a script stored
  with the samples, shuffled within and across sources and taken source by source, so
  every source gives a few items before any gives many. Hand removals are listed by
  position.
- **Why**: Denton asks for a "representative sample" chosen for variety
  ([§2.3 step 1][den]); with 584 candidates nobody can choose that by eye, and a hand
  pick by the author of the definitions would favour items that fit them (reasoning). A
  separate validation sample is how TnT-LLM chooses between taxonomies
  ([Wan et al. §5.2.2][wan]); a written rule keeps the held items honestly unseen. A
  stored script makes the draw checkable (reasoning).
- **Changes**: process step 2; spec §1 lists the sample script beside `samples.md`.

## M3. Test sample: at least 30, and at least 5 per value of the largest facet (◆ J22)

- **Change**: each round's fresh sample is at least 30 items **and** at least five times
  the number of values in the largest facet. For prompts stage 1 (`area` has 8 values)
  that is 40; the domain uses 60, the round size J7 allowed for building.
- **Why**: T8 already asks that "every value [be] used at least once" ([spec T8](./spec.md#judgement-while-building-and-at-each-review)),
  and a value used once cannot show whether raters agree on it. Five per value is prior
  knowledge, not a stored rule: kappa on few items "has a wide margin of error" is the
  reason J7 gave, and its margin shrinks roughly with the square root of the sample.
  ⚠ Tullis and Wood 2004 (card-sort sample size) is in [`to-fetch.md`](../to-fetch.md)
  and may give a sourced figure; check this rule when it is read.
- **Changes**: process step 2 and spec T8 (sample line); J7 stays as the floor.

## M4. Three raters from three families, scored with Fleiss' and pairwise kappa (J23, adopted by Jonathan 2026-11-26)

- **Change**: T8 uses three raters, each from a different model family, each the
  strongest model that family offers on Jonathan's plans at the time (for 2026-11:
  Claude, an OpenAI model through `codex exec`, and a Gemini Pro model through
  Antigravity's `agy -p`; not a Flash model). The ending condition becomes **Fleiss' κ ≥
  0.6 on every facet across all three, and Cohen's κ ≥ 0.6 on every facet between the two
  raters not from the family that drafted the definitions.** Pairwise Cohen's κ for all
  three pairs is reported.
- **Why**: Jonathan asked for "more / better llm judges - openai and agy with a better
  gemini than flash" (2026-11-26). TnT-LLM reports Cohen's kappa "between two raters and
  Fleiss' Kappa among multiple raters" ([Wan et al. §5.2.3][wan]), so the measure for
  three raters is the one it uses, and the 0.6 target (J5) carries over. The non-author
  pair is the reasoning in "Why v1 needs changing", item 3: if two models that did not
  write the prose agree, the prose is clear to readers other than its author. GPT-4
  agreed with the human majority better than humans agreed with each other on single
  labels ([Wan et al. §5.2.3][wan]), which is the evidence that model raters are worth
  using at all; it says nothing about which families, so the strongest-model rule is
  Jonathan's decision, not a sourced one.
- **Changes**: spec T8 rater rules and target; `tools/kappa.py` takes any number of
  raters (done: it prints Fleiss' κ and every pair's Cohen's κ).

## M5. With three raters, the majority answer is the round's label (◆ J24)

- **Change**: an item where two of three raters agree takes that value for T7; an item
  where all three differ goes to the facet's **Unsorted** list and is the first thing the
  next round's fixes address. Fixes still use the disagreements, not the majority.
- **Why**: TnT-LLM resolves "disagreements between human annotations by either voting or
  deliberation" and then treats the consensus as the reference ([Wan et al.
  §4.2][wan]). Disagreements "can point out problems in the controlled vocabulary"
  ([Z39.19 §11.2.2, p. 96][z39]), and a three-way split is the strongest sign of one.
- **Changes**: spec T7 and T8; process step 8.

## M6. A rater run through an agent CLI is kept to the prompt (◆ J25)

- **Change**: when a rater is called through a vendor's agent CLI rather than an API
  (Jonathan's ChatGPT and Google AI plans have no API credit), run it in a new, empty
  directory, read-only, with tools and web access off where the CLI allows, the whole
  rater prompt as the only user input, and record the CLI name and version, the model,
  the reasoning effort and the date. The CLI's own system prompt cannot be removed; say
  so in `results.md`. Never route the CLIs' sign-ins through a proxy.
- **Why**: T8's rule is that raters work "using only `facets.md` and `glossary.md`"
  ([spec T8](./spec.md#judgement-while-building-and-at-each-review)); a CLI in a repo
  checkout could read the repo and the other rater's answers (reasoning). The proxy rule
  is from Jonathan's machine notes (`jburnhams/docs`, `tech/code/strata-models/log.md`:
  Google disables accounts for it).
- **Changes**: process step 8; each round's `README.md`.
- **OpenCode as a route** (Jonathan, 2026-12-14: "update taxonomy so it also uses opencode go"): a family's model may be reached through OpenCode
  (the Go plan and its free models) when its own CLI cannot be used, for example when Codex is over its usage limit:
  `python3 tools/run_rater.py cli opencode PROMPT --family openai --model opencode-go/<model> --run-json RUN.json`. The family is the model
  maker's, not OpenCode's, so three families still means three makers. The run is the same M6 run (a new empty folder, OpenCode's
  read-only `plan` agent, the prompt on stdin, the answer from its JSON events) and its record names the route as a deviation (the
  model was not reached through its vendor's CLI, tools are not switched off, the user's own config is not switched off). `--effort` is
  refused: OpenCode has no such switch.
  The service on the home server, strata-models, also serves OpenCode's Go plan and free models (its usage windows and budgets are kept
  there), and `python3 tools/run_rater.py api strata-models PROMPT --family F --model KEY --run-json RUN.json` runs one as a `text` job,
  the prompt as its only input; `GET /api/roles/text/models` lists the keys. That is the route to use when the model is one the
  service offers (Jonathan, 2026-12-14: "it's on strata-models"); the CLI route is for a model it does not.

## M7. An item is a section's heading and its opening text, and raters sort the mechanism (◆ J26)

- **Change**: where items are sections of prose rather than catalogue rows, each item is
  the heading plus the first lines under it (up to about 300 characters), and the rater
  prompt says to classify the mechanism the section describes, not the doc it is in.
- **Why**: in the prompts bare-facet test, two of twelve headings (`t08`, `t11`) named a
  design change rather than a mechanism, and the heading alone did not say what
  decided or when (`domains/prompts/facets.md`). ux's items were one-line rows that
  already named the thing; Denton's test classification checks that "all the original
  entities can be described" ([§2.3 step 4][den]), which needs enough text to describe.
- **Changes**: process steps 2 and 5.

## M8. Each stage grows the vocabulary and revises what came before (◆ J33)

- **Change**: three standing steps in every stage after the first.
  1. **Term backlog**. `domains/<name>/backlog.md` lists concepts that a settled term
     opens but no stage has defined yet: narrower kinds, neighbours named in a near miss,
     and words raters or name-test readers reached for. Each row gives the concept, the
     term that opened it, its warrant and the stage expected to take it. A stage starts
     by taking its area's rows and ends by adding the rows it opened.
  2. **Revision pass**. Before drafting, the stage re-reads every earlier entry its
     harvest touches. It records each finding as one G4 operation: **redefine** or a new
     near miss for a clarification; **split**, **merge**, **move** or **deprecate** for a
     breaking change. Breaking changes keep the old ID and label findable (G5), and list
     the docs in the domain repo that use the old sense, for a rename (G6).
  3. **Retest**. Every earlier entry changed by the pass goes back to `candidate`. It is
     tested in the stage's own rounds (a facet value) or name test (a term), before the
     stage is adopted.
- **Why**: Z39.19 calls controlled vocabularies "dynamic instruments" and asks for
  "periodic review of terminology, establishment of new terms, and replacement of
  obsolete terms, especially in fields where the terminology changes rapidly"
  ([Z39.19 §11.3.1, p. 96][z39]). New terms are nominated as candidates when "an
  appropriate term ... cannot be found" (§11.3.1.1), and "an overused term can be replaced
  by two or more terms of greater specificity" (§11.3.1.3, p. 97), which is a split.
  Denton's last step is the same loop: "update terminology as it changes; verify that any
  new entities can be clearly and accurately classified ... You may need to add or
  rearrange foci, add a new facet" ([Denton §2.3 step 7][den]). In stage 2 of the prompts
  domain this happened without a rule. Sixteen terms were added, and `context-file` and
  `memory` were changed and retested. But `compaction` kept truncation in its scope after
  `truncation` became its own entry, and that overlap was not caught. Jonathan asked for
  the rule on 2026-11-27: "one decided concept opens up far more ... existing ones may need
  clarification or even breaking changes".
- **Changes**: process steps 3 (harvest takes the backlog and starts with the revision
  pass) and 10 (adoption needs changed entries retested); spec §1 lists `backlog.md`.

## M9. A value too thin in the test rounds gets probe items, refined and shortlisted by LLM judges (◆ J34)

- **Change**: after a stage's rounds, every facet value used by fewer than five test items
  (M3) gets **probe items**, rated in a probe round of their own.
  1. **Quote first.** Take items quoted as written from the domain repo's docs that were
     outside the stage's population (a design doc, an experiment table), so no one saw them
     while building. Cells are joined with their column names and links cut to their text;
     nothing else is reworded.
  2. **Write the rest.** Where quoting gives too few, the drafting agent writes about three
     times the number needed: each one sentence or two in the repo's register, citing the
     doc or source it rests on. At least half the drafts are about a **near miss** of the
     thin value (its neighbours in the facet), so that a third survive the shortlist and the
     round does not give the value away. (First use, voice stage 2, 2026-11-29: 4 of 10
     target drafts passed both judges but only 1 of 5 near misses.)
  3. **Refine and shortlist.** Three LLM judges, one from each rater family including the
     drafter's (for 2026-11: Claude, OpenAI and Gemini, run as M6), score every draft,
     without being shown the facets or their values: *faithful* (could it sit in the repo, and does the cited source
     say it?), *plain* (no definition or facet word copied in), and *ambiguous enough* (would
     a careful reader have to think?). The drafter revises once on their notes. The
     shortlist keeps drafts that at least two of the three judges pass as faithful and
     plain, ranked by the third score, with the near-miss share kept. (Jonathan,
     2026-11-29, chose three judges and two of three over the first version's two
     non-Claude judges who both had to agree; voice stage 2's probes ran under the first
     version.)
  4. **Rate.** The usual three raters sort the probes in a probe round, each in a fresh
     empty folder (M6). Probe rounds are scored on their own and recorded as
     **indicative**: they show the value can be applied, not agreement on the population.
     A value whose probes split or go to a neighbour returns to the revision pass (M8).
- **Why**: spec T8 asks that "every value [be] used at least once" and M3 asks for five,
  but a random draw from a small population can miss a rare value entirely. In voice
  stage 2 the three items where Jonathan judges were all drawn into the build set and the
  122-item population was exhausted, so no test could reach the value. Hand-picking items
  for one value tells raters what to expect; mixing in near misses and keeping the
  judges blind to the facets is the guard (reasoning). With three families judging and two of three needed, the drafter's own family cannot pass a
  draft alone, as M4 does for raters (reasoning). Jonathan
  asked for it on 2026-11-29: "should be standard for you to write probe items where
  missing, you can use multiple llm judges to refine and shortlist them".
- **Changes**: process step 8 (a probe round after the test rounds when a value is
  thin); spec T8 (probe rounds are indicative and listed apart).

## M10. A round's report is checked against its evidence by a tool (◆ J36)

- **Change**: a round that opts in keeps a `round.json` manifest beside `results.md`, and
  `python3 tools/check_round.py <round>` must pass before the stage is adopted. Raters are
  run through `tools/run_rater.py`, which does M6 mechanically and writes a **run record**
  per rater. The tool checks:
  1. **Run records (M6)**: each rater has CLI and version, model, effort, date, isolation
     (empty directory, read-only, tools off, user settings and memory not loaded) and a list
     of deviations, and `results.md` names the model and CLI version. Every isolation field a
     run did not meet must be named in its `deviations` (the Codex CLI cannot turn tools off
     and still loads the user's `~/.codex/AGENTS.md`; a subagent cannot be put in an empty
     directory), and the report lists them. A subagent run must also keep a redacted
     transcript of its tool calls in the repo, which the tool recounts: zero other than its
     reply. A prompt file whose hash differs from the run's is an error: prompts are not
     regenerated from a glossary that has changed since the run, and the items and
     definitions the checks measure must appear verbatim in the prompt each reader saw.
  2. **Claims against counts**: a facet agreement test needs three families, 30 items and
     five per value (M3, M4), and a manifest cannot lower that floor; anything smaller is
     labelled `supplementary` and `results.md` may not report T8 or J23 as passed. Items carry their intended value, so the report
     says how many each reader got as intended, not only that readers agreed.
  3. **Leakage**: the longest run of words an item shares with the definitions raters saw
     is measured and reported; four or more is an error. `results.md` may not claim zero
     leakage, because overlap shows copying and not its absence.
  4. **Name tests (T9)**: each new or revised term is read by two families, one label per
     fresh session. Each label has a `key_idea` written before the guesses are read, each
     guess is scored `clear`, `partial` or `missed` with a reason, each reading keeps its
     saved prompt and answer (the guess must come from that answer), and `results.md` states
     `T9 clear: N/M` computed from those scores. A reading that broke the one-label rule is
     kept as `supplementary` with its reason: it counts neither toward the score nor toward
     the two families. So is a reading whose guess was read before its `key_idea` was
     written (`rubric_blind: false`): only readings scored against a rubric fixed first count. A label with any reader short of clear
     needs a recorded `disposition` (kept with a note, rename recommended, renamed, retest
     pending). Where two labels are siblings, a **contrastive** reading shows both with no
     definitions and asks how they relate; a hierarchy read the wrong way round is `missed`.
  5. **Revised terms (M8)**: `check_round.py --stamp` records each tested term's version (a
     hash of its definition, scope and aliases) after checking that the raters saw today's
     definitions. With `--base <ref>`, a glossary term added, or an approved term whose
     meaning changed, that no manifest has tested *at its current version* in that domain is
     a warning, so a later revision is not hidden by an old round; a base ref that does not
     exist is an error, and a glossary absent at the base counts as empty (a new domain).
- **Why** (reasoning from this stage's reviews, not a stored finding): five review rounds
  on the learning domain's stages 3 to 3d (taxonomies #77, #78, #88, #89) found one fault
  five ways: the report said more than the files showed. Samples under five per value,
  two families reported as a T8 pass, a zero-leakage claim over items that echoed the
  definitions, a name test reported 6/6 where no reader had understood that a band sits
  inside a level, a revised term left untested, runs with no model recorded, and a rater run
  from a directory where the CLI loaded the user's own memory. Each was caught by a reviewer
  after the PR was opened. A check that fails before the PR costs a reviewer nothing, and a
  disposition field means a failed name test is written down rather than rounded up. The
  contrastive reading came from the stage 3d finding itself: read alone, `progression band`
  looked like a generic range; read beside `progression level`, it was inverted. TnT-LLM
  records its rater setup and agreement per taxonomy ([Wan et al. §5.2.2, §5.3.2][wan]); a
  machine-checked manifest is this repo's version of the same record.
- **Limits**: the leakage check finds copied words, not paraphrase that cues a value; the
  `key_idea` score is a judgement by the drafting agent, so Jonathan can re-score from the
  stored guesses; the tool cannot tell whether a subagent was truly blind, only what its
  transcript shows. Whether a run with disclosed isolation deviations may count toward a
  T8 test's independence is Jonathan's to decide: the tool requires the disclosure and the
  report prints it, but does not forbid the run.
- **Changes**: process steps 8 and 9 (the manifest, the run records, `T9 clear: N/M`, the
  contrastive reading); spec T9 (a score against a stated key idea); `tools/run_rater.py`,
  `tools/check_round.py`, `tools/test_tools.py` and the `Checks` workflow. The learning
  domain's stage 3d round is the first with a manifest; earlier rounds are legacy and are
  skipped by the tool.

## Not changed

- **κ ≥ 0.6** (J5) and **two families at least** (J6): M4 adds a third, it does not
  replace the rule.
- **Agents approve, Jonathan can veto** (J8): each stage is adopted the same way.
- **The light version** for small domains: unchanged; M1-M3 apply only above its size.

## Sources cited

[cc]: https://github.com/jburnhams/taxonomies-sources/blob/main/ranganathan-prolegomena/ranganathan-1960-colon-classification-6th-ed.ocr.txt
[den]: https://github.com/jburnhams/taxonomies-sources/blob/main/denton-2003-faceted-howto/denton-2003-faceted-howto.html
[ev]: https://github.com/jburnhams/taxonomies-sources/blob/main/evans-2003-domain-driven-design/evans-2015-ddd-reference.pdf
[tam]: https://github.com/jburnhams/taxonomies-sources/blob/main/tamkin-2024-clio/tamkin-2024-clio.pdf
[wan]: https://github.com/jburnhams/taxonomies-sources/blob/main/wan-2024-tnt-llm/wan-2024-tnt-llm.pdf
[z39]: https://github.com/jburnhams/taxonomies-sources/blob/main/niso-z39-19-2005/ansi-niso-z39-19-2005-r2010.pdf
