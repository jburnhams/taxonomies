# Learning taxonomy: scope

**In one line**: the vocabulary for `jburnhams/learning-research` (what children learn, from the early
years to Key Stage 1 and beyond, and how children learn and how software should choose what comes next), built
in stages: first the core words and the questions that sort every source and finding, then the curriculum
area and the adaptive-learning area.

**In plain words**: learning-research reads curricula, evidence reviews and papers for the Flashtap app. The
field uses many words for one thing (skill, objective, outcome, goal, standard, benchmark, attainment target,
statement; mastery, secure, independent, at expected level) and one word for several things ("assessment" is a
national test, a teacher's judgement and one item in a game; "mastery" is a teaching approach, a learner state
and a threshold in a model; "stage" is a key stage, an EYFS age band and a phase of a phonics programme). This
folder fixes one word per idea, and a few questions that sort every source and finding, so research passes, the
Flashtap packs and the agents that write them say the same thing the same way.

Built with the method in [`design/process.md`](../../design/process.md) (version 1) and
[`design/spec.md`](../../design/spec.md), with the large-domain changes of
[`design/method-v1.1.md`](../../design/method-v1.1.md) (M1-M9, proposed), as the `voice` and `agents`
domains are.

- **Context**: [`jburnhams/learning-research`](https://github.com/jburnhams/learning-research) (private): the
  agenda, the topic docs at the root (`curriculum-*.md`, `learning-*.md`), the designs in `design/`, and the
  READMEs of the source folders (`curricula/`, `guidance/`, `reviews/`, `papers/`, `specs/`, `repos/`). Also
  read by [`jburnhams/flashtap`](https://github.com/jburnhams/flashtap) (public) and future learning apps,
  whose content, templates and engines use the same words. Product-neutral controlled word lists live under
  [`wordlists/`](./wordlists/README.md) (superseding the separate `domains/flashtap-words/` draft). Short
  context name: `learning`.
- **Purpose**: to name the concepts of early learning and adaptive learning once, and sort every source and
  finding the repo holds by the questions a research pass or a Flashtap design asks of it: which part of the
  work it is about, which subject, and what kind of evidence it is.
- **Readers**, in priority order (◆ J9, recommendation followed): Jonathan first; then the agents that write
  learning-research and Flashtap. Where they conflict, Jonathan's reading wins.
- **Owner**: Jonathan. Agents approve changes that pass T1-T6 with a logged reason; Jonathan reviews
  [`changelog.md`](./changelog.md) and can veto (J8, spec G1).
- **Status**: stage 1 `in use`, 2026-11-30 (Jonathan chose to adopt). Steps 0-3 done (this file, [`samples.md`](./samples.md), [`harvest.md`](./harvest.md)); step 4 facet set A chosen by Jonathan; rounds 1 and 2 passed J23 (T8) with one item Unsorted, and T9 is at 94% ([`rounds/round-2/results.md`](./rounds/round-2/results.md)); probe rounds 3 and 4 brought every value to at least five items ([`rounds/round-3/results.md`](./rounds/round-3/results.md), [`rounds/round-4/results.md`](./rounds/round-4/results.md)); step 10: all 54 glossary entries `approved`; step 11: linked from learning-research's `CLAUDE.md`.
  step 4 facet set A chosen by Jonathan; step 5 glossary candidates written; rounds 1 and 2 passed J23 (T8) with one item Unsorted, and T9 is at 94% ([`rounds/round-2/results.md`](./rounds/round-2/results.md)); probe round 3 on 37 quoted items filled `science`, `oral-language` and `school-age` ([`rounds/round-3/results.md`](./rounds/round-3/results.md)); probe round 4 on 26 shortlisted written probes ([`probes/`](./probes/README.md)) put every target on its value and every near miss on its neighbour, so every value now has at least five items ([`rounds/round-4/results.md`](./rounds/round-4/results.md)). Step 10 (adopt) is next.

## Step 0: start, and reuse

- **The domain is being worked in**: learning-research was started on 2026-11-29 with about 200 sources, and
  Flashtap's packs already name skills, objectives and stages (J10).
- **Existing vocabularies to reuse** (Z39.19 §11.1.1; Noy and McGuinness step 2), checked when the sources are
  stored:
  - The curricula's own labels (England: Early Learning Goal, area of learning, programme of study, statutory
    requirement, non-statutory guidance, key stage; Scotland: experiences and outcomes, benchmark, level;
    Australia: content description, achievement standard, elaboration; US: standard, cluster, domain). These
    are standard identifiers of their owners and are not renamed (see Out of scope); the glossary maps to them.
  - Flashtap's own words (`docs/content.md`: skill, edge, prerequisite, mechanic, template, round, kind,
    attempt, reporting states introduced / emerging / independent / generalised / retained).
  - The spec's entity list (Domain, Strand, CapabilityFamily, Skill, ParameterDimension, Misconception,
    DependencyEdge, CurriculumObjective, Mechanic, ItemTemplate, EvidenceModel, LearnerState, ...).
  - Educational data mining terms (knowledge component, Q-matrix, learning opportunity, slip, guess) and the
    1EdTech CASE 1.1 (`CFDocument`, `CFItem`, `CFAssociation`), Schema.org (`LearningResource`, `AlignmentObject`),
    Oak National Academy (`sequence`, `thread`, `unit`, `lesson`), and England NC 2026 draft (`sub-subject`,
    `strand`, `sub-strand`, `substantive` vs `disciplinary`, `applied capability`) vocabularies (read 2026-12-01
    in `learning-research`).

## Stages (proposal M1)

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel | the words every part uses (skill, objective, curriculum, stage, item, attempt, mastery, evidence, learner model, ...) and the split into areas | in use 2026-11-30 after rounds 1-2 (J23 passed) and probe rounds 3-4 |
| 2. Curriculum | what is learned and in what order: subjects, strands, big ideas, topics, levels, relations, mappings, leaves, enrichment | in use 2026-12-01 after stage 2 round 1 (J23 passed: Fleiss' κ 0.82–1.00, T9 94%, 0 Unsorted; subject to Jonathan veto) |
| 3. Adaptive learning | how it is learned and chosen: practice effects, instruction, learner models, scheduling, engagement, evaluation | not started |

## Competency questions (stage 2: curriculum)

14. What is the difference between a subject, a sub-subject, a strand, a sub-strand, a big idea, a topic and a skill?
15. Which curriculum nodes are statutory in England, which come from official guidance, and which are depth or breadth enrichment from international or mastery sources?
16. What kind of knowledge does a curriculum node represent (factual, conceptual, procedural, disciplinary or metacognitive)?
17. Which links between curriculum nodes are acyclic prerequisites, which are longitudinal spirals, which are taxonomic parts, and which are lateral cross-links or diagnostic confounders?
18. Which curriculum nodes can software practise and observe directly, and which require practical enquiry, adult dialogue or extended creation?
19. How does our canonical curriculum graph map to multiple external frameworks (England NC 2013, England NC 2026 draft, Singapore, Scotland, NGSS) without renaming their objectives or breaking stable IDs?
20. Where do prose explanations, representations, hands-on activities and citations live relative to the structured curriculum data?

## Competency questions (stage 1)

Answered from `facets.md` and `glossary.md` alone (T10).

1. Which sources and findings are about what is learned (the curriculum), and which about how it is learned or chosen (learning science, adaptive learning)?
2. Which sources bind Flashtap (statute, regulation), which advise (guidance, reviews), and which are research?
3. Which findings come from children of the ages Flashtap starts with, and which are carried over from older learners?
4. What is the difference between a skill, a curriculum objective, a learning goal and an item?
5. What is the difference between a stage of a curriculum (key stage, EYFS), a phase of a phonics programme, and a step of difficulty?
6. What is the difference between mastery as a teaching approach, mastery as a learner's state, and a mastery threshold in a model?
7. What is the difference between an assessment, a test, a probe, an attempt and an item?
8. What is the difference between a prerequisite, a progression and a learning trajectory?
9. What is the difference between retrieval practice, spaced practice and interleaving?
10. What is the difference between a learner model, a knowledge-tracing model and a psychometric model (IRT)?
11. What is the difference between engagement, motivation, enjoyment and frustration, and which can software observe?
12. Which findings concern children's privacy, safety or screen time?
13. Which words here mean the same as an `agents` or `voice` term, and which only look the same?

## Out of scope

- **Curricula's own identifiers and wording**: objective text, codes and labels belong to their publishers
  (DfE, Education Scotland, ACARA, MOE Singapore, CCSSO). An entry names and maps them; it does not rename them.
  Flashtap's curriculum packs keep the framework's wording.
- **The skill graph itself**: which skills exist and how they depend on each other is Flashtap's content
  (`src/flashtap/packs/`), checked by `flashtap content check`. This domain names the kinds of thing (skill,
  edge, misconception), not the instances (`maths.counting.objects`).
- **Stored copies and quotes** keep their authors' words.
- **Interface design** of Flashtap's screens: the `ux` context. **Agent design**: `agents`.

## Neighbours

- **ux** (`domains/ux/`): Flashtap's screens follow it; possible shared words: feedback, progress.
- **agents**: language model, eval, benchmark (when research uses models to write content or judge it).
- **voice**: Flashtap's spoken lines are made by the same voice service; possible shared words: recording,
  clip.
- **pictures** (`domains/pictures/`): Etch owns illustrations, diagrams and maps referenced by `template-input` and `word-list` rows; parametric widgets stay in `strata-react` (`parametric-manipulative`). See [`map.md`](./map.md).

## Ending conditions (each stage)

As `voice` (J23 and method v1.1), on the same round: T1-T6 clean; T7 on a fresh sample of 45 (M3: five per value of a 9-value facet) with at most
3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on every facet across three raters from three model families, and
Cohen's κ ≥ 0.6 between the two non-Claude raters; T9 at least 80% of preferred labels guessed right; T10 every
competency question answered in `changelog.md`; T11 no unmarked synonym or missing facet; no facet added, split
or merged in the last round.
