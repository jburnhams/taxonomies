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
