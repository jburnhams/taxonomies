# Learning taxonomy: requests

**In one line**: every request for a term, a clarification or a change that reached this domain, with its
outcome, so the asker can look the answer up.

**In plain words**: agents and people ask by filing a `term-request` issue in this repo
([form](https://github.com/jburnhams/taxonomies/issues/new?template=term-request.yml)), domain `learning`.
`python3 tools/term.py intake --write` copies new issues in as `open`. Rules:
[`design/growth.md`](../../design/growth.md). Nothing here is deleted.

## Requests

### parameter ladder (in `progression-band` scope) (`issue-94`)

- **Ask**: clarify
- **Term**: progression-band
- **Looked at**: The scope says it excludes "a per-template parameter ladder (`difficulty-step`)". "Ladder" is not a glossary word and `progression-level` already uses "ability-based ladder" for the coarse scale, so the word means two different things. With the new `parameter scale` request the sentence should say "a single template's `difficulty-step`" and drop "ladder".
- **Warrant**: Found while naming parameter scales in learning-research, 2026-12-03.
- **Asked**: learning-research, parameter-scales pass (2026-12-03)
- **From**: [#94](https://github.com/jburnhams/taxonomies/issues/94)
- **Outcome**: clarified, `progression-band`. The scope's exclusion now names `difficulty-step` as "a single item template's setting" and adds `parameter-scale`; the word "ladder" is gone from it. Every earlier use still fits, so not breaking (R4); named in the PR for Jonathan's veto (R5).
- **Answered**: 2026-12-03, Claude (intake in the learning-research thread, asked by Jonathan)

### parameter scale (`issue-93`)

- **Ask**: new
- **Concept**: A parameter scale is, for one parameter dimension (or several that move together), the ordered values a skill is expected to take, each tied to the progression band where it first applies; product-neutral, so an app maps each step onto its own difficulty steps.
- **Looked at**: `parameter dimension` is the axis; `difficulty step` is one app template's setting (its scope lists number range and number of choices); `objective parameter bound` is one framework's limit on an objective; `progression band` groups skills, not values. Nothing names which values of a dimension belong to which band. `ladder` has no entry, and `progression-band` scope already uses "per-template parameter ladder" for the difficulty step, so "ladder" would blur the two (see the companion clarify request).
- **Example**: Counting a set of things: up to 10 at L0.2, up to 20 at L0.3 (learning-research `curriculum/taxonomy/scales.json`, `scale.number_range.count_things`).
- **Warrant**: 6 draft scales over 42 mapped objectives in learning-research, 2026-12-03; first used to map Flashtap onto the curriculum graph.
- **Asked**: learning-research, parameter-scales pass (2026-12-03)
- **From**: [#93](https://github.com/jburnhams/taxonomies/issues/93)
- **Outcome**: candidate, `parameter-scale`, labelled "parameter scale" (R3). The label was weighed under N2: "scale" had no entry, and "ladder", the asker's working word, is used loosely for a series of difficulty steps and for the progression levels, so it is not an alias (T2). Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-03, Claude (intake in the learning-research thread, asked by Jonathan)

### split a skill (`issue-106`)

- **Ask**: clarify
- **Term**: parameter-dimension
- **Concept**: When is a difference between an early and a later form of the same thing a second skill, and when is it a value of a `parameter-dimension` on one skill? Jonathan's rule (2026-12-04) is to split readily where forms differ, "err on the side of dupes"; the glossary says a parameter dimension controls complexity or range "without multiplying separate skill nodes". Case: object patterns (AB, ABB) against shape patterns, and the single "Phases 2-5" grapheme skill against one skill per phase. A rule of thumb in the scope or near miss would settle both.
- **Looked at**: `parameter-dimension` (near: complexity or range on one skill). `skill` (a unit of knowing that is practised and estimated on its own). Neither says what makes two forms separate skills.
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-ztyfrc/design/graph-gaps.md
- **Warrant**: The rule has driven 3 splits in 2026-12 (#50 and pass 1); the phonics-phase split is next.
- **Asked**: learning-research, graph audit pass 1, PR 55
- **From**: [#106](https://github.com/jburnhams/taxonomies/issues/106)
- **Outcome**: changed, `parameter-dimension` (a boundary **redefine**, R4-R5). The scope gains a rule of thumb: two forms are one skill with a parameter dimension only when the later form is the same task on the same material made harder (a wider range that contains the smaller, a longer or more complex structure such as AB to ABB, or less support); they are separate skills when the later form brings new things to learn that the earlier does not contain, or works on different material a learner may handle in one form and not the other; when a case could be read either way, split (Jonathan's rule of 2026-12-04). The near miss gains the Phases 2-5 case. For the asker's cases: object patterns and shape patterns are two skills (different material), AB and ABB stay a dimension on each, and the Phases 2-5 grapheme skill becomes one skill per phase. It narrows the term, so it is breaking: `Breaking: split any skill whose parameter values bring new things to learn or different material into separate skills (e.g. one grapheme skill per phonics phase)`. `parameter-dimension` is not a facet value, so no round is needed (R5); named in the PR for Jonathan's veto.
- **Answered**: 2026-12-08, Claude, weekly intake

### skill graph (`issue-105`)

- **Ask**: new
- **Concept**: A skill graph is a set of skills joined by prerequisite and other typed edges, with each skill in a progression sub-level, that an app reads to decide what a learner can start next.
- **Looked at**: Lookup of "skill graph" finds only `parameter-dimension` (near). `skill` and `prerequisite` define the nodes and edges but nothing names the whole; `curriculum-objective` is the statement a curriculum makes, not the graph.
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-ztyfrc/design/graph-gaps.md
- **Warrant**: "graph" or "skill graph" 40+ times in learning-research curriculum README, changelog and design, 2026-12-08
- **Asked**: learning-research, graph audit pass 1, PR 55
- **From**: [#105](https://github.com/jburnhams/taxonomies/issues/105)
- **Outcome**: candidate, `skill-graph`, labelled "skill graph" (R3), the asker's word. Aliases "canonical graph", "curriculum graph" (this glossary's own working words, 12 uses without an entry) and "prerequisite graph". "Knowledge graph" is not an alias: the wider field uses it for graphs of facts (N2, J35). The definition keeps the asker's draft and adds that the graph also holds the groups above skills (`part-of` edges). On J8 item 5 for veto, with "curriculum graph" as the alternative. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake
