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

### speaker verifier (`issue-62`)

- **Ask**: clarify
- **Term**: speaker-verifier
- **Concept**: The same model (ECAPA-TDNN, CAM++, w2v-BERT 2.0) is used to cluster speakers in diarization and to match a speaker against enrolled people in speaker identification, not only to score takes or clones. Does `speaker-verifier` include those uses (its scope today lists SIM metrics and take filtering), or is the model then something else? And its area is `evaluation`; in diarization it is preparation or analysis of found recordings.
- **Looked at**: `speaker-verifier` (scope and area), `identity-embedding` (the vector it produces).
- **Example**: https://github.com/jburnhams/voice-research/blob/claude/project-thread-8xtijk/voice-design/speaker-recognition.md
- **Warrant**: "speaker verifier" 6 in 5 *.md files; identity-embedding models used in diarization 175 mentions, 2026-11-30
- **Asked**: voice-research, who-is-speaking research pass, branch claude/project-thread-8xtijk
- **From**: [#62](https://github.com/jburnhams/taxonomies/issues/62)
- **Outcome**: clarified, `speaker-verifier`: the same model in every use, so its scope now names giving the embeddings a diariser clusters and scoring a speaker against each enrolment (CAM++ and w2v-BERT 2.0 added to the examples). A widening that keeps every earlier case, so non-breaking (R4). On area: a term is not sorted by area; the item that uses it is, by that use, so a diarisation item is not `evaluation` because a verifier is in it. The entry stays under the stage-2 heading where it entered.
- **Answered**: 2026-12-01, Claude, weekly intake

### active speaker detection (`issue-61`)

- **Ask**: new
- **Concept**: Active speaker detection is a task that decides, for each face seen in a video, when that face is the one speaking, linking a voice to a face.
- **Looked at**: `identity`, `identity-embedding`, `speaker-verifier`: all audio-only. Spans voice and visual; the `visual` glossary has nothing for it either (`recognition` is face identity only). It may belong in a map entry between the two domains rather than in voice alone.
- **Example**: https://github.com/jburnhams/voice-research/blob/claude/project-thread-8xtijk/spoken-speaker-recognition.md
- **Warrant**: "active speaker detection" 24 in 10 *.md files of voice-research, 2026-11-30
- **Asked**: voice-research, who-is-speaking research pass, branch claude/project-thread-8xtijk
- **From**: [#61](https://github.com/jburnhams/taxonomies/issues/61)
- **Outcome**: candidate, `active-speaker-detection` (aliases ASD, `active-speaker`), with near miss voice activity detection. Kept in voice and linked from `map.md` as relatedMatch `visual:recognition`, since `visual` has no entry for it either.
- **Answered**: 2026-12-01, Claude, weekly intake

### enrolment (`issue-60`)

- **Ask**: new
- **Concept**: An enrolment is a set of clips known to be one person's voice, with the identity embedding made from them, that speaker identification compares new speech against; it carries its model and the dates it covers.
- **Looked at**: `identity-embedding` (one vector; an enrolment is the person's clips plus their summary), `reference-clip` (audio given to a TTS model to copy, not to recognise), `speaker-verifier` (the model). The `visual` glossary's `embedding` names a "recognition template" (several embeddings of one person) as its near miss, the face-side twin of this.
- **Example**: https://github.com/jburnhams/voice-research/blob/claude/project-thread-8xtijk/voice-design/speaker-recognition.md
- **Warrant**: "enrolment" 31 in 11 *.md files of voice-research, 2026-11-30 (strata-voice's ingest already builds Jonathan's from his studio takes)
- **Asked**: voice-research, who-is-speaking research pass, branch claude/project-thread-8xtijk
- **From**: [#60](https://github.com/jburnhams/taxonomies/issues/60)
- **Outcome**: candidate, `enrolment` (alias "enrollment"; spelling added to the J8 label choices for veto), with near miss `reference-clip`. `map.md` links it to `visual:embedding`, whose near miss "recognition template" is its face twin.
- **Answered**: 2026-12-01, Claude, weekly intake

### speaker identification (`issue-59`)

- **Ask**: new
- **Concept**: Speaker identification is a task that decides which of a set of known, enrolled people is speaking in a stretch of audio, or that it is none of them.
- **Looked at**: `speaker-verifier` (the model that scores two clips; identification uses one against each enrolment), `identity` (the trait), `style-identification-test` (a listening test that picks a style label, a different sense of identification). The `visual` domain's `recognition` covers verification, identification and clustering for faces; a voice term could mirror it ("speaker recognition") if you prefer one umbrella.
- **Example**: https://github.com/jburnhams/voice-research/blob/claude/project-thread-8xtijk/spoken-speaker-recognition.md
- **Warrant**: "speaker identification" 7 in 4 *.md files of voice-research, 2026-11-30 (new pass; the design depends on it)
- **Asked**: voice-research, who-is-speaking research pass, branch claude/project-thread-8xtijk
- **From**: [#59](https://github.com/jburnhams/taxonomies/issues/59)
- **Outcome**: candidate, `speaker-identification` (aliases speaker ID, voice identification, `speaker-id`). No umbrella "speaker recognition" term: the docs use it 4 times; `map.md` links it relatedMatch `visual:recognition`.
- **Answered**: 2026-12-01, Claude, weekly intake

### diarization (`issue-58`)

- **Ask**: new
- **Concept**: Diarization is a task that splits a recording into stretches by who is speaking, giving each speaker an anonymous label (speaker 1, speaker 2) and marking overlap, without saying who they are.
- **Looked at**: `identity` (a trait of a voice, not a task on a recording), `identity-embedding` (the vector a diarizer clusters, not the task), `speaker-verifier` (scores two clips; a diarizer may use one inside). Near miss to settle: speaker identification (names the speaker against enrolled people; requested separately).
- **Example**: https://github.com/jburnhams/voice-research/blob/claude/project-thread-8xtijk/spoken-speaker-recognition.md
- **Warrant**: "diarization" 175 in 25 *.md files of voice-research (incl. stored READMEs), 2026-11-30
- **Asked**: voice-research, who-is-speaking research pass, branch claude/project-thread-8xtijk
- **From**: [#58](https://github.com/jburnhams/taxonomies/issues/58)
- **Outcome**: candidate, `diarisation` (British spelling, Jonathan 2026-12-02; aliases diarization, speaker diarisation, speaker diarization, who spoke when, `diarize`), near misses `speaker-identification` and voice activity detection.
- **Answered**: 2026-12-01, Claude, weekly intake
