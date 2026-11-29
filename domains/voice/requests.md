# Voice taxonomy: requests

**In one line**: every request for a term, a clarification or a change that reached this
domain, with its outcome, so the asker can look the answer up.

**In plain words**: agents and people ask for a term, a clarification or a change by
filing a `term-request` issue in this repo ([form](https://github.com/jburnhams/taxonomies/issues/new?template=term-request.yml)),
domain `voice`. `python3 tools/term.py intake --write` copies new issues in as `open`
(ID `issue-<number>`); whoever answers sets **Outcome** and **Answered**, logs any
operation in [`changelog.md`](./changelog.md), comments the outcome on the issue and
closes it. Rules: [`design/growth.md`](../../design/growth.md). Nothing here is deleted.

## Requests

### intensity ladder (`issue-39`)

- **Ask**: new
- **Concept**: An intensity ladder is a group of takes of one recording prompt in one style at two or three requested intensities, kept in order so intensity can be learned as a ranking.
- **Looked at**: `lookup voice "intensity ladder"`: no term found. `requested-style` covers the intensity asked for but not the ordered group; `coverage` includes intensities as units, not the recording design.
- **Example**: https://github.com/jburnhams/voice-research/blob/main/voice-design/data-collection.md §1.4 (`intensity_ladder`); spoken-style-representation.md 2025–2026 additions (Emo-LiPO: 8.77% of human-checked takes did not follow the requested order).
- **Warrant**: 2 hits (new concept from the 2026-11-28 research pass; papers/emo-lipo).
- **Asked**: voice-research taxonomy pass 2026-11-29, branch `claude/project-thread-g414aq`.
- **From**: [#39](https://github.com/jburnhams/taxonomies/issues/39)
- **Outcome**: candidate, `intensity-ladder` (elicitation, kernel). The asker's word and draft kept; near miss against `parallel-set` (one style at several intensities vs one text across styles); the Emo-LiPO order check is in scope.
- **Answered**: 2026-11-29, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### parallel set (`issue-38`)

- **Ask**: new
- **Concept**: A parallel set is a group of takes of one neutral-content recording prompt, read back to back in neutral and then in each style, so neutral/styled pairs exist for style directions, contrastive tests and large-margin training pairs.
- **Looked at**: `lookup voice "parallel block neutral styled pair"`: closest were `preference-data` (his choices between outputs, not his takes) and `take` (one reading). Nothing names the group. The docs use "parallel block", "parallel style set" and "parallel group" for it; one word is needed. A large-margin pair (Step-Audio-EditX: neutral and styled renderings of one text kept when the difference is rated ≥6/10) and his `style_margin` rating are one use of it and may be scope rather than separate terms.
- **Example**: https://github.com/jburnhams/voice-research/blob/main/voice-design/data-collection.md §1.2 (parallel block), §1.4 (`parallel_group`, `style_margin`); papers/step-audio-editx, papers/emoknob.
- **Warrant**: parallel block/set/group 6 hits; large-margin or style margin 10 hits (voice-research Markdown).
- **Asked**: voice-research taxonomy pass 2026-11-29, branch `claude/project-thread-g414aq`.
- **From**: [#38](https://github.com/jburnhams/taxonomies/issues/38)
- **Outcome**: candidate, `parallel-set` (elicitation, kernel), with "parallel block", "parallel style set", "parallel group" and `parallel_group` as aliases. The large-margin pair and `style_margin` rating went into its scope as one use, not separate terms, as the request suggested. Near misses: `intensity-ladder`, `preference-data`, and a voice-conversion parallel corpus (same text, different speakers).
- **Answered**: 2026-11-29, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### speaker verifier (`issue-37`)

- **Ask**: new
- **Concept**: A speaker verifier is a model that scores whether two clips share a speaker; its score is what speaker similarity is measured with, and it must be named with every number.
- **Looked at**: `lookup voice "speaker verifier"`: no term. `reward` names it in its near miss ("it is a reward only when used to train or choose"); `speaker-encoder` is the part inside a TTS model, not the checking model; `speaker-similarity` is the property the verifier measures. The docs use "verifier" in both senses (speaker check and search reward), so the checking sense needs its own heading.
- **Example**: https://github.com/jburnhams/voice-research/blob/main/spoken-dataset-qa.md (in one line: "a speaker verifier calibrated on his own sessions"); voice-design/spoken.md §10.2 ("name the verifier with every similarity number").
- **Warrant**: "verifier" 74 hits across voice-research Markdown (both senses); speaker-check sense in spoken-dataset-qa, spoken-teachers, spoken-synthetic-augmentation, voice-design/spoken.md and data-collection.md (`verifier` field).
- **Asked**: voice-research taxonomy pass 2026-11-29, branch `claude/project-thread-g414aq`.
- **From**: [#37](https://github.com/jburnhams/taxonomies/issues/37)
- **Outcome**: candidate, `speaker-verifier` (evaluation, stage 2 terms): the model, kept apart from `speaker-similarity` (its score), `speaker-encoder` (the part inside a TTS model) and `reward` (only when its score trains or chooses). Those three entries now point to it (clarified, non-breaking). An authorship verifier for writing (LUAR-based, also called "verifier" in voice-research) is named in its scope as a separate concept with no entry yet; request one if the written docs need it.
- **Answered**: 2026-11-29, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)
