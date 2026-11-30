# Judge claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-29T20:52:18Z to 2026-11-29T20:53:14Z (UTC), 56 s. Tokens: 8690 in, 5927 out (4124 thinking); list-price equivalent $0.18, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `judge-prompt-2.md` (commit `7531e38`), copied alone into a fresh empty temp directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (32 rows, w01-w32, faithful and plain yes or no, ambiguous 1-3); no re-run.

## Reply

```
id,faithful,plain,ambiguous,rewrite,note
w05,yes,yes,2,,"""Prediction"" is a fair reading of ""error""; the draft does not say who the learners were (Duolingo users)"
w13,yes,yes,2,,"Faithful to the numbers; the learners are not stated"
w08,yes,yes,2,,"Clear about what it would change (sequencing policy); the learners are not stated"
w20,yes,yes,2,,"Faithful; it does not say which apps or children were studied"
w07,yes,yes,2,,"""Wrong options"" for ""lures"" is a good plain swap; the learners are not stated"
w23,yes,yes,1,,"States that the learners were adults, which matters under an L1 children heading"
w24,yes,yes,1,,"Learners stated (college students); a close match"
w25,yes,yes,1,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Undergraduates learning painters' styles classified new paintings better when each painter's paintings were mixed with other painters' than when they came in a block (61% vs 35% in the first test block), yet most believed blocking had worked better.","""The block had worked better"" reads oddly; ""blocking"" matches the passage"
w10,yes,yes,2,,"The passage gives ages 6-25 for the meta-analysis, but the draft does not, so the learners are unclear"
w28,yes,yes,1,,"Faithful and clear about whose evidence is missing"
w12,yes,yes,1,,"Drops ""contingent"" and the H5 tag without changing the point"
w21,yes,yes,1,,"""Only a tap that answers can earn a reward"" is equivalent to ""no reward for a tap that is not an answer"""
w15,yes,no,2,"[Instruction, scaffolding and feedback (L3) / Evidence] For pre-readers, words should be spoken alongside the pictures rather than shown as on-screen text, as the multimedia findings on modality (1.00), coherence (0.86) and redundancy (0.10) suggest.","The bare principle names with numbers read like labels; the learners behind the numbers are not stated"
w14,yes,yes,1,,"""For a child"" is implied by the Children's Code; an L10-style rule under an L8 heading"
w01,yes,yes,2,,"Reads the 50%-or-below condition as applying to both feedback figures, which fits the passage; the learners are not stated"
w02,yes,yes,2,"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] Across 317 experiments, spreading practice out beat doing it all at once whatever the wait before the test, and the longer that wait, the longer the best gap between practice sessions.","""However long the learning had to last"" is a loose gloss on retention interval; the rewrite uses one phrase for it. The learners (mostly young adults) are not stated"
w11,yes,yes,3,,"Faithful, but the reader must work out why skipping unknown items shows poor judgement; it is also a design rule given under Evidence"
w03,yes,yes,2,,"Faithful; the learners are not stated"
w06,yes,yes,2,,"""Observational support from Duolingo"" is slightly technical; the learners are implied, not stated"
w16,yes,yes,1,,"Faithful; a spec, so no learners are needed"
w31,yes,no,2,"[Instruction, scaffolding and feedback (L3) / Evidence] ICAP ranks learning activities from passive through active and constructive to interactive, and tapping one answer is only active.","Reads as a classification exercise; the evidence base is not stated"
w32,yes,yes,2,,"Good unpacking of the SDT terms; what it would change in the app and who was studied are both vague"
w04,yes,yes,1,,"Faithful and specific"
w22,yes,yes,2,,"Faithful; readers may not know GraphoGame or which children were studied"
w09,yes,yes,2,"[Motivation and engagement for young children (L8) / Evidence] In a review of 128 experiments, tangible rewards for taking part had effects of -0.43 and -0.46 in children against -0.21 in college students.","""Lowered interest"" names an outcome that the passage does not specify; the rewrite keeps to the given effects"
w30,yes,yes,2,,"Faithful; affects the scheduler defaults; no learners involved"
w26,yes,yes,1,,"Faithful; learners stated (Mechanical Turk workers)"
w29,yes,yes,2,,"""Without per-word features"" is technical; the learners (Duolingo) are implied by the scale but not named"
w18,yes,yes,1,,"Drops ""less is better"" harmlessly"
w19,yes,yes,2,,"Faithful; the link to an app decision is indirect"
w17,yes,yes,1,"[Child safety, privacy, screen time and accessibility (L10) / Evidence] WCAG 2.2 requires a single-pointer alternative to dragging, and targets of at least 24 by 24 px (44 at AAA).","""Every drag"" overstates a criterion that has exceptions; the passage does not say ""every"""
w27,yes,yes,1,,"Faithful; learners stated for both figures"
```
