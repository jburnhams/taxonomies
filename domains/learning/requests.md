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

### decoding (`issue-144`)

- **Ask**: new
- **Concept**: Decoding is reading an unfamiliar written word by turning its graphemes into sounds and blending them, without guessing from pictures.
- **Looked at**: Lookup of "decoding" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#144](https://github.com/jburnhams/taxonomies/issues/144)
- **Outcome**: candidate, `decoding`, labelled "decoding" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### high-frequency word (`issue-143`)

- **Ask**: new
- **Concept**: A high-frequency word is one of the words that make up much of what children read and write (the, and, was), some decodable and some exception words.
- **Looked at**: Lookup of "high-frequency word" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#143](https://github.com/jburnhams/taxonomies/issues/143)
- **Outcome**: candidate, `high-frequency-word`, labelled "high-frequency word" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### affix (`issue-142`)

- **Ask**: new
- **Concept**: An affix is a prefix (un- on the front) or a suffix (-ing, -ed, -ly on the end) added to a root word to change its meaning or use.
- **Looked at**: Lookup of "affix" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#142](https://github.com/jburnhams/taxonomies/issues/142)
- **Outcome**: candidate, `affix`, labelled "affix" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### contraction (`issue-141`)

- **Ask**: new
- **Concept**: A contraction is a shortened word or pair of words with an apostrophe where letters are left out (don't, it's).
- **Looked at**: Lookup of "contraction" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#141](https://github.com/jburnhams/taxonomies/issues/141)
- **Outcome**: candidate, `contraction`, labelled "contraction" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### homophone (`issue-140`)

- **Ask**: new
- **Concept**: A homophone is a word that sounds like another but is spelled differently and means something else (there, their).
- **Looked at**: Lookup of "homophone" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#140](https://github.com/jburnhams/taxonomies/issues/140)
- **Outcome**: candidate, `homophone`, labelled "homophone" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### letter formation (`issue-139`)

- **Ask**: new
- **Concept**: Letter formation is writing each letter with the correct strokes, starting point and direction.
- **Looked at**: Lookup of "letter formation" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#139](https://github.com/jburnhams/taxonomies/issues/139)
- **Outcome**: candidate, `letter-formation`, labelled "letter formation" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### pre-writing (`issue-138`)

- **Ask**: new
- **Concept**: Pre-writing is the hand control that comes before forming letters: lines, curves, loops and patterns made with a pencil or finger, and holding the pencil well.
- **Looked at**: Lookup of "pre-writing" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#138](https://github.com/jburnhams/taxonomies/issues/138)
- **Outcome**: candidate, `pre-writing`, labelled "pre-writing" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### bar model (`issue-137`)

- **Ask**: new
- **Concept**: A bar model is a drawing of a number story as a bar for the whole over bars for its parts, used to find a missing part.
- **Looked at**: Lookup of "bar model" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#137](https://github.com/jburnhams/taxonomies/issues/137)
- **Outcome**: candidate, `bar-model`, labelled "bar model" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### number bond (`issue-136`)

- **Ask**: new
- **Concept**: A number bond is a pair of parts that make a whole number (3 and 2 make 5), recalled as a fact and used in adding and taking away.
- **Looked at**: Lookup of "number bond" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#136](https://github.com/jburnhams/taxonomies/issues/136)
- **Outcome**: candidate, `number-bond`, labelled "number bond" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### place value (`issue-135`)

- **Ask**: new
- **Concept**: Place value is that a digit's worth depends on its place in a number (the 3 in 34 is thirty), the base of reading, comparing and calculating with numbers beyond ten.
- **Looked at**: Lookup of "place value" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#135](https://github.com/jburnhams/taxonomies/issues/135)
- **Outcome**: candidate, `place-value`, labelled "place value" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### ordinal number (`issue-134`)

- **Ask**: new
- **Concept**: An ordinal number says position in an order (first, second, third) rather than how many.
- **Looked at**: Lookup of "ordinal number" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#134](https://github.com/jburnhams/taxonomies/issues/134)
- **Outcome**: candidate, `ordinal-number`, labelled "ordinal number" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### cardinality (`issue-133`)

- **Ask**: new
- **Concept**: Cardinality is knowing that the last number said in a count tells how many there are altogether, and that moving the things does not change it.
- **Looked at**: Lookup of "cardinality" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#133](https://github.com/jburnhams/taxonomies/issues/133)
- **Outcome**: candidate, `cardinality`, labelled "cardinality" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### subitising (`issue-132`)

- **Ask**: new
- **Concept**: Subitising is seeing how many in a small set at once without counting, perceptually for a pattern seen as a whole or conceptually by seeing it as smaller groups.
- **Looked at**: Lookup of "subitising" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#132](https://github.com/jburnhams/taxonomies/issues/132)
- **Outcome**: candidate, `subitising`, labelled "subitising" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### array (`issue-131`)

- **Ask**: new
- **Concept**: An array is objects laid out in equal rows and columns, used to show multiplication and that the order of two factors does not change the total.
- **Looked at**: Lookup of "array" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#131](https://github.com/jburnhams/taxonomies/issues/131)
- **Outcome**: candidate, `array`, labelled "array" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### tally (`issue-130`)

- **Ask**: new
- **Concept**: A tally is a count kept by marks, one per thing, with every fifth mark crossing the four before it.
- **Looked at**: Lookup of "tally" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#130](https://github.com/jburnhams/taxonomies/issues/130)
- **Outcome**: candidate, `tally`, labelled "tally" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### pictogram (`issue-129`)

- **Ask**: new
- **Concept**: A pictogram is a chart that shows how many in each category by a row of pictures, one picture for one or for a set number of things.
- **Looked at**: Lookup of "pictogram" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#129](https://github.com/jburnhams/taxonomies/issues/129)
- **Outcome**: candidate, `pictogram`, labelled "pictogram" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### hundred square (`issue-128`)

- **Ask**: new
- **Concept**: A hundred square is a grid of the numbers 1 to 100 in ten rows of ten, used to count, find 10 more or less and see patterns in number.
- **Looked at**: Lookup of "hundred square" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#128](https://github.com/jburnhams/taxonomies/issues/128)
- **Outcome**: candidate, `hundred-square`, labelled "hundred square" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### seriation (`issue-127`)

- **Ask**: new
- **Concept**: Seriation is putting three or more things in order along one dimension such as length, height or size.
- **Looked at**: Lookup of "seriation" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#127](https://github.com/jburnhams/taxonomies/issues/127)
- **Outcome**: candidate, `seriation`, labelled "seriation" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### sorting (`issue-126`)

- **Ask**: new
- **Concept**: Sorting is putting objects or words into groups by one attribute such as colour, size or kind, and saying what each group has in common.
- **Looked at**: Lookup of "sorting" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#126](https://github.com/jburnhams/taxonomies/issues/126)
- **Outcome**: candidate, `sorting`, labelled "sorting" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### repeating pattern (`issue-125`)

- **Ask**: new
- **Concept**: A repeating pattern is a row of objects, colours, shapes or sounds in which a unit repeats (AB, ABB, ABC), copied, continued and completed.
- **Looked at**: Lookup of "repeating pattern" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#125](https://github.com/jburnhams/taxonomies/issues/125)
- **Outcome**: candidate, `repeating-pattern`, labelled "repeating pattern" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### alliteration (`issue-124`)

- **Ask**: new
- **Concept**: Alliteration is words that begin with the same sound (big blue ball), heard and picked out as a phonological skill.
- **Looked at**: Lookup of "alliteration" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#124](https://github.com/jburnhams/taxonomies/issues/124)
- **Outcome**: candidate, `alliteration`, labelled "alliteration" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### rhyme (`issue-123`)

- **Ask**: new
- **Concept**: A rhyme is a pair of words that end with the same sound (cat, hat), heard before it can be made.
- **Looked at**: Lookup of "rhyme" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#123](https://github.com/jburnhams/taxonomies/issues/123)
- **Outcome**: candidate, `rhyme`, labelled "rhyme" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### alternative pronunciation (`issue-122`)

- **Ask**: new
- **Concept**: An alternative pronunciation is one of the sounds a single grapheme can make in different words (i in fin and find, ow in cow and blow).
- **Looked at**: Lookup of "alternative pronunciation" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#122](https://github.com/jburnhams/taxonomies/issues/122)
- **Outcome**: candidate, `alternative-pronunciation`, labelled "alternative pronunciation" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### alternative spelling (`issue-121`)

- **Ask**: new
- **Concept**: An alternative spelling is one of several graphemes that write the same sound (ai, ay, a-e), learned from Phase 5 of Letters and Sounds.
- **Looked at**: Lookup of "alternative spelling" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#121](https://github.com/jburnhams/taxonomies/issues/121)
- **Outcome**: candidate, `alternative-spelling`, labelled "alternative spelling" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### sound position (`issue-120`)

- **Ask**: new
- **Concept**: A sound position is where a sound falls in a spoken word: initial (first), medial (middle) or final (last).
- **Looked at**: Lookup of "sound position" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#120](https://github.com/jburnhams/taxonomies/issues/120)
- **Outcome**: candidate, `sound-position`, labelled "sound position" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### segmenting (`issue-119`)

- **Ask**: new
- **Concept**: Segmenting is splitting a spoken word into its separate sounds (cat into c-a-t), the reverse of blending, used to spell.
- **Looked at**: Lookup of "segmenting" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#119](https://github.com/jburnhams/taxonomies/issues/119)
- **Outcome**: candidate, `segmenting`, labelled "segmenting" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### blending (`issue-118`)

- **Ask**: new
- **Concept**: Blending is joining separate sounds, said or written as taught graphemes, into a word from left to right (c-a-t, cat); oral blending is done with spoken sounds alone.
- **Looked at**: Lookup of "blending" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#118](https://github.com/jburnhams/taxonomies/issues/118)
- **Outcome**: candidate, `blending`, labelled "blending" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### exception word (`issue-117`)

- **Ask**: new
- **Concept**: An exception word is a word whose spelling is not fully predictable from the usual sound-letter matches (the, said), also called a common exception word or tricky word, and learned by noting its unusual part.
- **Looked at**: Lookup of "exception word" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#117](https://github.com/jburnhams/taxonomies/issues/117)
- **Outcome**: candidate, `exception-word`, labelled "exception word" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### opposite (`issue-116`)

- **Ask**: new
- **Concept**: An opposite (antonym) is a word whose meaning is the reverse of another's (hot, cold).
- **Looked at**: Lookup of "opposite" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#116](https://github.com/jburnhams/taxonomies/issues/116)
- **Outcome**: candidate, `antonym`, labelled "antonym" (R3), in the new "Subject terms of art" section. The asker's "opposite" is an alias: it has other senses in maths and geography (N2, J35); on J8 item 6 for veto. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### compound word (`issue-115`)

- **Ask**: new
- **Concept**: A compound word is a word made by joining two whole words (football, playground), read and spelled by its two parts.
- **Looked at**: Lookup of "compound word" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#115](https://github.com/jburnhams/taxonomies/issues/115)
- **Outcome**: candidate, `compound-word`, labelled "compound word" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### print concepts (`issue-114`)

- **Ask**: new
- **Concept**: Print concepts are what a learner knows about how print works before reading: it runs left to right and top to bottom, spoken words are written as letters, and spaces separate words.
- **Looked at**: Lookup of "print concepts" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#114](https://github.com/jburnhams/taxonomies/issues/114)
- **Outcome**: candidate, `print-concepts`, labelled "print concepts" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### alphabetical order (`issue-113`)

- **Ask**: new
- **Concept**: Alphabetical order is the fixed order of the letters of the alphabet, said or used to find a letter or sort words.
- **Looked at**: Lookup of "alphabetical order" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#113](https://github.com/jburnhams/taxonomies/issues/113)
- **Outcome**: candidate, `alphabetical-order`, labelled "alphabetical order" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### letter name (`issue-112`)

- **Ask**: new
- **Concept**: A letter name is the name a letter is called when the alphabet is said (bee, em), as against the sound it makes in a word.
- **Looked at**: Lookup of "letter name" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#112](https://github.com/jburnhams/taxonomies/issues/112)
- **Outcome**: candidate, `letter-name`, labelled "letter name" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### syllable (`issue-111`)

- **Ask**: new
- **Concept**: A syllable is a unit of speech made of one vowel sound, with or without consonant sounds around it (rab-bit has two), that a learner hears, claps or counts before splitting a word into single sounds.
- **Looked at**: Lookup of "syllable" finds no term, or only a near one that is about something else (`morphology`, `oral-language`, `skill`).
- **Example**: https://github.com/jburnhams/learning-research/blob/main/design/graph-gaps.md (skills in the English and maths graph use the word)
- **Warrant**: A term of art in skill titles and descriptions of learning-research's graph, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#111](https://github.com/jburnhams/taxonomies/issues/111)
- **Outcome**: candidate, `syllable`, labelled "syllable" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### digraph (`issue-110`)

- **Ask**: new
- **Concept**: A digraph is a grapheme of two letters that writes one phoneme (ch, ai, oa), or a split digraph whose two letters are apart in a word (a-e in cake); a trigraph is its three-letter form (igh).
- **Looked at**: Lookup of "digraph" finds no term (phoneme finds only `phoneme-manipulation`, near). `phonics-phase` and `phonics` name the programme and its blocks, not the units a skill is written in.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/english/word-reading/nodes.json (skills `gpc_phase3` and `sound_phase3`)
- **Warrant**: "digraph" used in 10+ skill titles and descriptions of learning-research's English word-reading skills, 2026-12-08
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#110](https://github.com/jburnhams/taxonomies/issues/110)
- **Outcome**: candidate, `digraph`, labelled "digraph" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### grapheme (`issue-109`)

- **Ask**: new
- **Concept**: A grapheme is a letter or group of letters (s, ch, igh, a-e) that writes one phoneme, and the unit a phonics skill teaches a learner to read and spell.
- **Looked at**: Lookup of "grapheme" finds no term (phoneme finds only `phoneme-manipulation`, near). `phonics-phase` and `phonics` name the programme and its blocks, not the units a skill is written in.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/english/word-reading/nodes.json (skills `gpc_phase3` and `sound_phase3`)
- **Warrant**: "grapheme" used in 10+ skill titles and descriptions of learning-research's English word-reading skills, 2026-12-08
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#109](https://github.com/jburnhams/taxonomies/issues/109)
- **Outcome**: candidate, `grapheme`, labelled "grapheme" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### phoneme (`issue-108`)

- **Ask**: new
- **Concept**: A phoneme is a sound unit of a spoken language that distinguishes one word from another (/k/ in cat), which a grapheme writes down in one or more letters.
- **Looked at**: Lookup of "phoneme" finds no term (phoneme finds only `phoneme-manipulation`, near). `phonics-phase` and `phonics` name the programme and its blocks, not the units a skill is written in.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/english/word-reading/nodes.json (skills `gpc_phase3` and `sound_phase3`)
- **Warrant**: "phoneme" used in 10+ skill titles and descriptions of learning-research's English word-reading skills, 2026-12-08
- **Asked**: learning-research, graph audit pass 2, PR 57
- **From**: [#108](https://github.com/jburnhams/taxonomies/issues/108)
- **Outcome**: candidate, `phoneme`, labelled "phoneme" (R3), in the new "Subject terms of art" section. Approval waits for a fresh-reader name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### dynamics (`issue-149`)

- **Ask**: new
- **Concept**: How loud or quiet music is, and how that changes.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/music/foundations/nodes.json
- **Warrant**: A term of art in new music skills in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#149](https://github.com/jburnhams/taxonomies/issues/149)
- **Outcome**: candidate, `dynamics`, labelled "dynamics" (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### pitch (`issue-148`)

- **Ask**: new
- **Concept**: How high or low a musical sound is.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/music/foundations/nodes.json
- **Warrant**: A term of art in new music skills in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#148](https://github.com/jburnhams/taxonomies/issues/148)
- **Outcome**: candidate, `pitch`, labelled "pitch" (R3), in "Subject terms of art". On J8 item 9 for veto (other senses in PE and science, named in the scope). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### pulse (`issue-147`)

- **Ask**: new
- **Concept**: The steady beat underneath music that listeners tap or step along to.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/music/foundations/nodes.json
- **Warrant**: A term of art in new music skills in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#147](https://github.com/jburnhams/taxonomies/issues/147)
- **Outcome**: candidate, `pulse`, labelled "pulse" (R3), in "Subject terms of art". On J8 item 9 for veto (other senses in PE and science, named in the scope). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### rime (`issue-146`)

- **Ask**: new
- **Concept**: The part of a syllable from its vowel to its end (the "at" in cat, hat and flat); words that share a rime rhyme.
- **Looked at**: Lookup of "rime" finds no term; `rhyme` and `syllable` are candidates but neither names the vowel-plus-ending part.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/english/word-reading/nodes.json (skill rhyme and rhyme_produce descriptions use the word)
- **Warrant**: A term of art in the descriptions of the rhyme skills in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#146](https://github.com/jburnhams/taxonomies/issues/146)
- **Outcome**: candidate, `rime`, labelled "rime" (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### programmable-toy (`issue-160`)

- **Ask**: new
- **Concept**: A toy or on-screen character that follows a short run of commands a child enters.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/computing/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#160](https://github.com/jburnhams/taxonomies/issues/160)
- **Outcome**: candidate, `programmable-toy` ("programmable toy") (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### capacity (`issue-159`)

- **Ask**: new
- **Concept**: How much a container holds, measured in litres and millilitres.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/measurement/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#159](https://github.com/jburnhams/taxonomies/issues/159)
- **Outcome**: candidate, `capacity` ("capacity") (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### edge-vertex-face (`issue-158`)

- **Ask**: new
- **Concept**: The parts of a 3-D shape: the line where two faces meet, the corner where edges meet, and a flat or curved surface.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/geometry/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#158](https://github.com/jburnhams/taxonomies/issues/158)
- **Outcome**: candidate, `shape-edge` ("edge of a shape"), `vertex` ("vertex"), `face` ("face") (R3), in "Subject terms of art". The word named several concepts, so each is its own term (one concept per term). `shape-edge` is not labelled "edge", already an alias of `prerequisite` (T2); J8 item 10. Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### line-of-symmetry (`issue-157`)

- **Ask**: new
- **Concept**: A line that splits a shape into two halves that match when folded.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/geometry/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#157](https://github.com/jburnhams/taxonomies/issues/157)
- **Outcome**: candidate, `line-of-symmetry` ("line of symmetry") (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### primary-secondary-colour (`issue-156`)

- **Ask**: new
- **Concept**: The colours (red, yellow, blue) that cannot be mixed from others, and the colours made by mixing two of them.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/art/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#156](https://github.com/jburnhams/taxonomies/issues/156)
- **Outcome**: candidate, `primary-colour` ("primary colour"), `secondary-colour` ("secondary colour") (R3), in "Subject terms of art". The word named several concepts, so each is its own term (one concept per term). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### continent-ocean (`issue-155`)

- **Ask**: new
- **Concept**: The seven large land masses and five large seas used to say where in the world a place is.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/geography/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#155](https://github.com/jburnhams/taxonomies/issues/155)
- **Outcome**: candidate, `continent` ("continent"), `ocean` ("ocean") (R3), in "Subject terms of art". The word named several concepts, so each is its own term (one concept per term). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### equator (`issue-154`)

- **Ask**: new
- **Concept**: The imaginary line round the middle of the Earth, between the hot and cold parts of the world; with the poles it organises early climate talk.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/geography/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#154](https://github.com/jburnhams/taxonomies/issues/154)
- **Outcome**: candidate, `equator` ("equator") (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### deciduous-evergreen (`issue-153`)

- **Ask**: new
- **Concept**: A tree that loses its leaves in autumn, and one that keeps them all year.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/science/living-things/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#153](https://github.com/jburnhams/taxonomies/issues/153)
- **Outcome**: candidate, `deciduous` ("deciduous"), `evergreen` ("evergreen") (R3), in "Subject terms of art". The word named several concepts, so each is its own term (one concept per term). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### vertebrate (`issue-152`)

- **Ask**: new
- **Concept**: An animal with a backbone; the groups are fish, amphibians, reptiles, birds and mammals.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/science/living-things/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#152](https://github.com/jburnhams/taxonomies/issues/152)
- **Outcome**: candidate, `vertebrate` ("vertebrate") (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### carnivore-herbivore-omnivore (`issue-151`)

- **Ask**: new
- **Concept**: Words for what an animal eats: only meat, only plants, or both.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/science/living-things/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary
- **Asked**: 2026-12-08
- **From**: [#151](https://github.com/jburnhams/taxonomies/issues/151)
- **Outcome**: candidate, `carnivore` ("carnivore"), `herbivore` ("herbivore"), `omnivore` ("omnivore") (R3), in "Subject terms of art". The word named several concepts, so each is its own term (one concept per term). Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### branching (`issue-165`)

- **Ask**: new
- **Concept**: A point in a set of instructions where what happens next depends on a choice, written as if.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/computing/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#165](https://github.com/jburnhams/taxonomies/issues/165)
- **Outcome**: candidate, `branching`, labelled "branching" (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### repetition (`issue-164`)

- **Ask**: new
- **Concept**: Part of a set of instructions that runs again a stated number of times, written as repeat or a loop.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/computing/foundations/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#164](https://github.com/jburnhams/taxonomies/issues/164)
- **Outcome**: candidate, `loop`, labelled "loop" (R3), in "Subject terms of art". The asker's "repetition" is an alias: as a label it collides with spaced repetition (N2, J35); J8 item 11. Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### food-chain-role (`issue-163`)

- **Ask**: new
- **Concept**: The part a living thing plays in a food chain: producer, consumer, predator or prey.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/science/living-things/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#163](https://github.com/jburnhams/taxonomies/issues/163)
- **Outcome**: candidate, `food-chain-role`, labelled "food chain role" (R3), in "Subject terms of art". One term, with producer, consumer, predator and prey in its scope; J8 item 11. Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### equals-sign (`issue-162`)

- **Ask**: new
- **Concept**: The sign = read as 'has the same value as': both sides of an equation are equal.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/number/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#162](https://github.com/jburnhams/taxonomies/issues/162)
- **Outcome**: candidate, `equals-sign`, labelled "equals sign" (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### consonant-cluster (`issue-161`)

- **Ask**: new
- **Concept**: Two or three consonant letters side by side in a word, each still said, as in stop or strap.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/english/word-reading/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#161](https://github.com/jburnhams/taxonomies/issues/161)
- **Outcome**: candidate, `consonant-cluster`, labelled "consonant cluster" (R3), in "Subject terms of art". Approval waits for a name test (T9) and use in two docs.
- **Answered**: 2026-12-08, Claude, weekly intake

### number-sequence (`issue-170`)

- **Ask**: new
- **Concept**: A list of numbers that follows a rule, such as adding 3 each time.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/number/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#170](https://github.com/jburnhams/taxonomies/issues/170)
- **Outcome**: candidate, `number-sequence`
- **Answered**: 2026-12-12 by Codex

### line-of-symmetry (`issue-169`)

- **Ask**: new
- **Concept**: A line that splits a shape into two halves that match exactly when folded or mirrored.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/number/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#169](https://github.com/jburnhams/taxonomies/issues/169)
- **Outcome**: use, `line-of-symmetry`
- **Answered**: 2026-12-12 by Codex

### expanded-form (`issue-168`)

- **Ask**: new
- **Concept**: A number written as the sum of its place values, such as 687 = 600 + 80 + 7.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/number/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#168](https://github.com/jburnhams/taxonomies/issues/168)
- **Outcome**: candidate, `expanded-form`
- **Answered**: 2026-12-12 by Codex

### ten-frame (`issue-167`)

- **Ask**: new
- **Concept**: A grid of two rows of five boxes in which counters show a number up to ten, used to see a number and its distance from ten.
- **Looked at**: Lookup finds no term.
- **Example**: https://github.com/jburnhams/learning-research/blob/main/curriculum/subjects/maths/number/nodes.json
- **Warrant**: A term of art in skill titles or descriptions in learning-research, 2026-12-08; Jonathan asked that every term of art be in the glossary.
- **Asked**: 2026-12-08
- **From**: [#167](https://github.com/jburnhams/taxonomies/issues/167)
- **Outcome**: candidate, `ten-frame`
- **Answered**: 2026-12-12 by Codex

### minimal pair (`issue-174`)

- **Ask**: new
- **Concept**: A minimal pair is two spoken words that differ in only one phoneme (pin, pen), which a learner must hear the whole word to tell apart.
- **Looked at**: lookup 'minimal pair': only 'peer pair' came back, which is about people.
- **Example**: curriculum/subjects/english/word-reading/nodes.json, english.word_reading.hear_minimal_pairs
- **Warrant**: minimal pair 6 in curriculum and exercises, 2026-12-08
- **Asked**: jburnhams/learning-research, branch claude/project-thread-u08956 (phonics skills from three phonics repos), 2026-12-08
- **From**: [#174](https://github.com/jburnhams/taxonomies/issues/174)
- **Outcome**: candidate, `minimal-pair`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### schwa (`issue-173`)

- **Ask**: new
- **Concept**: A schwa is a weak vowel phoneme, the unstressed sound at the end of ladder or in about, which phonics teaching warns against adding after a consonant.
- **Looked at**: lookup 'schwa': no term found; 'phoneme' is broader and does not carry the rule about not adding it.
- **Example**: curriculum/subjects/english/word-reading/nodes.json, english.word_reading.schwa_er_ending
- **Warrant**: schwa 5 in curriculum, exercises and the changelog, 2026-12-08 (misc.english.added_schwa already uses it)
- **Asked**: jburnhams/learning-research, branch claude/project-thread-u08956 (phonics skills from three phonics repos), 2026-12-08
- **From**: [#173](https://github.com/jburnhams/taxonomies/issues/173)
- **Outcome**: candidate, `schwa`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### onset (`issue-172`)

- **Ask**: new
- **Concept**: An onset is the part of a syllable that comes before its vowel, which with the rime makes the syllable (the m in mat).
- **Looked at**: lookup 'onset': no term found; 'rime' is its other half, and 'phoneme' is a single sound, where an onset may be one phoneme or several (the str in strap).
- **Example**: curriculum/subjects/english/word-reading/nodes.json, english.word_reading.blend_onset_rime
- **Warrant**: onset 4 in curriculum and exercises, 2026-12-08
- **Asked**: jburnhams/learning-research, branch claude/project-thread-u08956 (phonics skills from three phonics repos), 2026-12-08
- **From**: [#172](https://github.com/jburnhams/taxonomies/issues/172)
- **Outcome**: candidate, `onset`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### diagram brief (`issue-183`)

- **Ask**: new
- **Concept**: A diagram brief is a written description of a diagram a lesson wants, precise enough for an agent to draw it and a judge to check it: purpose and claims carried, each element with an id and a position in words, labels, what must not appear, and which round uses it.
- **Looked at**: `representation` (the diagram itself, tracked on nodes), `block-diagram`, `venn-diagram`, `bar-model` (particular diagrams); lookup found no term (2026-12-14).
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-gdc7ws/exercises/lessons/README.md
- **Warrant**: Jonathan, 2026-12-14: the lesson gives a detailed description of the diagram it wants; learning-research exercises/lessons
- **From**: [#183](https://github.com/jburnhams/taxonomies/issues/183)
- **Outcome**: candidate, `diagram-brief`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### claim (`issue-182`)

- **Ask**: new
- **Concept**: A claim is one true statement in a lesson that the learner is meant to keep, with its source. It is the unit every lesson round tests. Excludes a story's key fact, which is true only inside the story.
- **Looked at**: `factual` and `conceptual` (knowledge forms of a claim, not the statement); lookup found no term (2026-12-14).
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-gdc7ws/exercises/lessons/README.md
- **Warrant**: Used throughout the lessons proposal as the unit of a lesson; learning-research exercises/lessons, 2026-12-14
- **From**: [#182](https://github.com/jburnhams/taxonomies/issues/182)
- **Outcome**: candidate, `key-claim`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### read-aloud text (`issue-181`)

- **Ask**: new
- **Concept**: A read-aloud text is a short, checked text, spoken to a learner who does not read it, whose rounds are derived from facts the text carries. It includes a story and a lesson.
- **Looked at**: `oral-language`, `oracy` (the skill, not the text), `adult-observed` (mentions parent-guided read-alouds as a scoring mode); lookup found no term (2026-12-14).
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-gdc7ws/exercises/lessons/README.md
- **Warrant**: Shared shape of Flashtap stories and the proposed lessons (one pack codec, one store, one agentic loop); learning-research exercises/lessons, 2026-12-14
- **From**: [#181](https://github.com/jburnhams/taxonomies/issues/181)
- **Outcome**: candidate, `read-aloud-text`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### story (`issue-180`)

- **Ask**: new
- **Concept**: A story is a short, checked, invented text of events and characters, with sentence ids, key facts and a reading level, from which read-aloud rounds are generated.
- **Looked at**: `history` (excludes fictional storytelling), `app-content`; `term.py lookup learning "story"` found no term (2026-12-14). Stories are already used across learning-research exercises/stories and Flashtap.
- **Example**: https://github.com/jburnhams/learning-research/tree/main/exercises/stories
- **Warrant**: "story" is used throughout exercises/stories and the Flashtap stories pack; needed to define `lesson` against it, 2026-12-14
- **From**: [#180](https://github.com/jburnhams/taxonomies/issues/180)
- **Outcome**: candidate, `story`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### lesson (`issue-179`)

- **Ask**: new
- **Concept**: A lesson is a short, checked, spoken non-fiction text that states a few claims about the world or explains one idea, with an optional diagram, from which exercises that check understanding are generated.
- **Looked at**: `sub-skill` ("lesson-sized" unit inside a skill, not a text), the MEP lesson headings (a class period), `instruction` (the approach, not the unit), `app-content` (a framework role, not the unit); `term.py lookup learning "lesson"` found no term (2026-12-14).
- **Example**: https://github.com/jburnhams/learning-research/blob/claude/project-thread-gdc7ws/exercises/lessons/README.md
- **Warrant**: Proposed content unit for Flashtap, the non-fiction twin of a story; learning-research exercises/lessons, 2026-12-14
- **From**: [#179](https://github.com/jburnhams/taxonomies/issues/179)
- **Outcome**: candidate, `spoken-lesson`
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### quadrilateral (`issue-208`)

- **Ask**: new
- **Concept**: A quadrilateral is a polygon with exactly four sides.
- **Looked at**: `term.py lookup learning "quadrilateral"`: No term found. Closest related: `polygon`, `triangle`, `concave-polygon`; none names this figure.
- **Example**: Squares, rectangles and kites are quadrilaterals. A triangle has three sides and is not one.
- **Warrant**: 85 candidate records
- **Asked**: learning-research MEP 2026-12-21 (diagram models batch)
- **From**: [#208](https://github.com/jburnhams/taxonomies/issues/208)
- **Outcome**: candidate, `quadrilateral`. Clear for all three name-test readers in both framings. `rectangle` already uses the word in its definition. Added next to `triangle`.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### pentagon (`issue-207`)

- **Ask**: new
- **Concept**: A pentagon is a polygon with exactly five sides.
- **Looked at**: `term.py lookup learning "pentagon"`: No term found. Closest related: `polygon`, `triangle`, `concave-polygon`; none names this figure.
- **Example**: A composite figure's reduced outlines are sorted by side count: 5 sides is a pentagon. 6 sides is a hexagon.
- **Warrant**: 56 candidate records
- **Asked**: learning-research MEP 2026-12-21 (diagram models batch)
- **From**: [#207](https://github.com/jburnhams/taxonomies/issues/207)
- **Outcome**: candidate, `pentagon`. Clear in the primary-school framing; one reader took it for a five-part framework in the learning-app framing, the other two for the shape. `polygon`'s example already uses it. Not asked: `hexagon` and the other counted polygons, which the asker's sorting by side count will need next; file a request for any that come up.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### outcome of a chance event (`issue-257`)

- **Ask**: new
- **Concept**: An outcome is one of the possible results of a chance event.
- **Looked at**: `term.py lookup learning "outcome of a chance event"`: no term has this label.
- **Example**: Heads is an outcome of tossing a coin.
- **Warrant**: Used by the draft skill `maths.statistics.chance.list_outcomes`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#257](https://github.com/jburnhams/taxonomies/issues/257)
- **Outcome**: candidate, `chance-outcome`, labelled "outcome of a chance event" (R3). Aliases: outcome, chance outcome.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### line graph (`issue-256`)

- **Ask**: new
- **Concept**: A line graph is a graph that joins points with lines to show how a quantity changes along a scale.
- **Looked at**: `term.py lookup learning "line graph"`: no term has this label.
- **Example**: Temperature through a day.
- **Warrant**: Used by the draft skill `maths.statistics.data.line_graph`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#256](https://github.com/jburnhams/taxonomies/issues/256)
- **Outcome**: candidate, `line-graph`, labelled "line graph" (R3). Aliases: line chart.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### mode (`issue-255`)

- **Ask**: new
- **Concept**: The mode is the value that occurs most often in a set of data.
- **Looked at**: `term.py lookup learning "mode"`: no term has this label.
- **Example**: The mode of 2, 3, 3, 7 is 3.
- **Warrant**: Used by the draft skill `maths.statistics.data.mode`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#255](https://github.com/jburnhams/taxonomies/issues/255)
- **Outcome**: candidate, `statistical-mode`, labelled "mode of a data set" (R3). Aliases: mode, modal value.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### mean (`issue-254`)

- **Ask**: new
- **Concept**: The mean is the average found by adding the values and dividing by how many there are.
- **Looked at**: `term.py lookup learning "mean"`: no term has this label.
- **Example**: The mean of 2, 3 and 7 is 4.
- **Warrant**: Used by the draft skill `maths.statistics.data.mean`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#254](https://github.com/jburnhams/taxonomies/issues/254)
- **Outcome**: candidate, `arithmetic-mean`, labelled "arithmetic mean" (R3). Aliases: mean, mean value.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### net (`issue-253`)

- **Ask**: new
- **Concept**: A net is a flat shape that folds up to make the surface of a solid.
- **Looked at**: `term.py lookup learning "net"`: no term has this label.
- **Example**: Six squares in a cross fold into a cube.
- **Warrant**: Used by the draft skill `maths.geometry.shapes.cube_nets`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#253](https://github.com/jburnhams/taxonomies/issues/253)
- **Outcome**: candidate, `solid-net`, labelled "net of a solid" (R3). Aliases: net.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### rotation (`issue-252`)

- **Ask**: new
- **Concept**: A rotation is a movement of a shape that turns every point through the same angle about one fixed point.
- **Looked at**: `term.py lookup learning "rotation"`: no term has this label.
- **Example**: A quarter turn about a corner.
- **Warrant**: Used by the draft skill `maths.geometry.shapes.rotate`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#252](https://github.com/jburnhams/taxonomies/issues/252)
- **Outcome**: alias, `turn` (R2). "turn of a shape" was already defined as a rotation about a fixed point; "rotation" and "rotation of a shape" now find it.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### translation (`issue-251`)

- **Ask**: new
- **Concept**: A translation is a movement of a shape in which every point moves the same distance in the same direction.
- **Looked at**: `term.py lookup learning "translation"`: no term has this label.
- **Example**: Slide 3 right and 2 up.
- **Warrant**: Used by the draft skill `maths.geometry.shapes.translate`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#251](https://github.com/jburnhams/taxonomies/issues/251)
- **Outcome**: candidate, `translation`, labelled "translation of a shape" (R3). Aliases: translation.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### protractor (`issue-250`)

- **Ask**: new
- **Concept**: A protractor is a measuring tool marked in degrees, used to measure or draw angles.
- **Looked at**: `term.py lookup learning "protractor"`: no term has this label.
- **Example**: Measure a 70 degree angle.
- **Warrant**: Used by the draft skill `maths.geometry.angles.measure_degrees`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#250](https://github.com/jburnhams/taxonomies/issues/250)
- **Outcome**: candidate, `protractor`, labelled "protractor" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### reflex angle (`issue-249`)

- **Ask**: new
- **Concept**: A reflex angle is an angle greater than a half turn and less than a whole turn.
- **Looked at**: `term.py lookup learning "reflex angle"`: no term has this label.
- **Example**: 250 degrees.
- **Warrant**: Used by the draft skill `maths.geometry.angles.name_types`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#249](https://github.com/jburnhams/taxonomies/issues/249)
- **Outcome**: candidate, `reflex-angle`, labelled "reflex angle" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### acute angle (`issue-248`)

- **Ask**: new
- **Concept**: An acute angle is an angle smaller than a right angle.
- **Looked at**: `term.py lookup learning "acute angle"`: no term has this label.
- **Example**: 60 degrees.
- **Warrant**: Used by the draft skill `maths.geometry.angles.name_types`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#248](https://github.com/jburnhams/taxonomies/issues/248)
- **Outcome**: candidate, `acute-angle`, labelled "acute angle" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### lowest terms (`issue-247`)

- **Ask**: new
- **Concept**: A fraction in lowest terms is a fraction whose numerator and denominator share no whole-number factor above 1.
- **Looked at**: `term.py lookup learning "lowest terms"`: no term has this label.
- **Example**: 36/48 is 3/4.
- **Warrant**: Used by the draft skill `maths.number.fractions.simplify`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#247](https://github.com/jburnhams/taxonomies/issues/247)
- **Outcome**: candidate, `lowest-terms-fraction`, labelled "fraction in lowest terms" (R3). Aliases: lowest terms, simplest form, irreducible fraction.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### recurring decimal (`issue-246`)

- **Ask**: new
- **Concept**: A recurring decimal is a decimal whose digits after some place repeat for ever.
- **Looked at**: `term.py lookup learning "recurring decimal"`: no term has this label.
- **Example**: 1/3 = 0.333...
- **Warrant**: Used by the draft skill `maths.number.fractions.to_decimal`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#246](https://github.com/jburnhams/taxonomies/issues/246)
- **Outcome**: candidate, `recurring-decimal`, labelled "recurring decimal" (R3). Aliases: repeating decimal.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### decimal (`issue-245`)

- **Ask**: new
- **Concept**: A decimal is a number written in base ten with digits after a point for tenths, hundredths and smaller parts.
- **Looked at**: `term.py lookup learning "decimal"`: no term has this label.
- **Example**: 3.25 is 3 ones, 2 tenths, 5 hundredths.
- **Warrant**: Used by the draft skill `maths.number.decimals.order`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#245](https://github.com/jburnhams/taxonomies/issues/245)
- **Outcome**: alias, `decimal-notation` (R2). Write "decimal" or "decimal number"; both now find "decimal notation".
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### proportion (`issue-244`)

- **Ask**: new
- **Concept**: Proportion is a relation between two quantities in which one changes by the same factor as the other, or by its reciprocal (inverse proportion).
- **Looked at**: `term.py lookup learning "proportion"`: no term has this label.
- **Example**: Twice as many buns need twice the flour.
- **Warrant**: Used by the draft skill `maths.number.proportion.scale_quantities`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#244](https://github.com/jburnhams/taxonomies/issues/244)
- **Outcome**: candidate, `proportionality`, labelled "proportionality" (R3). Aliases: proportion, proportional relationship.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### ratio (`issue-243`)

- **Ask**: new
- **Concept**: A ratio is a comparison of two or more quantities of one kind that says how many of one there are for each so many of another.
- **Looked at**: `term.py lookup learning "ratio"`: no term has this label.
- **Example**: 2 red to every 3 blue is 2:3.
- **Warrant**: Used by the draft skill `maths.number.ratio.write_simplify`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#243](https://github.com/jburnhams/taxonomies/issues/243)
- **Outcome**: candidate, `ratio`, labelled "ratio" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### percentage (`issue-242`)

- **Ask**: new
- **Concept**: A percentage is a fraction written as a number of parts in every hundred.
- **Looked at**: `term.py lookup learning "percentage"`: no term has this label.
- **Example**: 25% of 80 is 20.
- **Warrant**: Used by the draft skill `maths.number.percentages.of_quantity`, from MEP Primary exercises.
- **Asked**: learning-research branch claude/project-thread-td1rma, 2026-12-28
- **From**: [#242](https://github.com/jburnhams/taxonomies/issues/242)
- **Outcome**: candidate, `percentage`, labelled "percentage" (R3). Aliases: percent, per cent.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### scale factor (`issue-241`)

- **Ask**: new
- **Concept**: A scale factor is the number that every length of a shape is multiplied by to make an enlarged or reduced copy of it.
- **Looked at**: `term.py lookup learning "scale factor"`: no term has this label; the near match offered was `factor`, a different idea.
- **Example**: Scale factor 2 makes every side twice as long, the area 4 times and the volume 8 times.
- **Warrant**: Named in MEP Year 3 (lesson 95) and England's Key Stage 4 programme; used by the skills `enlarge` and `enlarge_area_volume`.
- **Asked**: learning-research PR 149, 2026-12-28
- **From**: [#241](https://github.com/jburnhams/taxonomies/issues/241)
- **Outcome**: candidate, `scale-factor`, labelled "scale factor" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### distributive law (`issue-240`)

- **Ask**: new
- **Concept**: The distributive law says that multiplying a sum gives the same answer as multiplying each part and adding the results.
- **Looked at**: `term.py lookup learning "distributive law"`: no term has this label; the only near match offered was `statute`, which is unrelated.
- **Example**: 14 x 6 = 10 x 6 + 4 x 6
- **Warrant**: Named in England's Year 4 programme, the DfE's Year 4 guidance (4MD-3) and Common Core 3.OA.5, which say law and property; used by the skill `distributive`.
- **Asked**: learning-research PR 149, 2026-12-28
- **From**: [#240](https://github.com/jburnhams/taxonomies/issues/240)
- **Outcome**: candidate, `distributive-law`, labelled "distributive law" (R3). Aliases: distributive property.
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### cube number (`issue-239`)

- **Ask**: new
- **Concept**: A cube number is a whole number made by multiplying a whole number by itself, and by itself again.
- **Looked at**: `term.py lookup learning "cube number"`: no term found. Closest related: `array`, `prime-number`; neither names this.
- **Example**: 27 is a cube number, because 3 layers of 3 rows of 3 make 27.
- **Warrant**: Named in England's Year 5 programme and the Northern Ireland 2028 draft (Primary 5 and 7); used by three skills in the graph.
- **Asked**: learning-research Cube Cakes spec and the square and cube number skills, 2026-12-28
- **From**: [#239](https://github.com/jburnhams/taxonomies/issues/239)
- **Outcome**: candidate, `cube-number`, labelled "cube number" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)

### square number (`issue-238`)

- **Ask**: new
- **Concept**: A square number is a whole number made by multiplying a whole number by itself.
- **Looked at**: `term.py lookup learning "square number"`: no term found. Closest related: `array`, `prime-number`; neither names this.
- **Example**: 9 is a square number, because 3 rows of 3 make 9.
- **Warrant**: Named in England's Year 5 programme, the Northern Ireland 2028 draft (Primary 5 and 6) and Beast Academy Level 1; used by three skills in the graph.
- **Asked**: learning-research Cube Cakes spec and the square and cube number skills, 2026-12-28
- **From**: [#238](https://github.com/jburnhams/taxonomies/issues/238)
- **Outcome**: candidate, `square-number`, labelled "square number" (R3).
- **Answered**: 2026-12-28, Claude (intake thread, asked by Jonathan)
