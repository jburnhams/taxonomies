# Voice stage 2, round 1: name test (T9) results

**In one line**: 22 of 25 labels pass with both readers (88%, target 80%). "Identification
test" fails with both, and "test case" and "use" each fail with one; all three stay
`candidate`.

Readers: GPT-6.2-Astra and Gemini 4 Carbon High, given only the labels and the domain's
one-paragraph context ([`prompt.md`](prompt.md)); replies in `guesses-*.md`. A pass is a
guess that names the definition's sense and not a sense its scope excludes.

| Label | openai | gemini | Note |
|---|---|---|---|
| identification test | miss ("pick out Jonathan's voice or writing from a set") | miss ("tell real recordings ... apart from the cloned model's outputs") | Both read speaker identification. The term is choosing a style or emotion from a fixed list. Its alias "emotion identification" names the sense; a relabel (for example "label choice test") is a label choice for Jonathan, to test in the next name test. |
| test case | pass ("a particular request and what the judge should assess") | miss ("pairing a specific input prompt ... with any relevant context or reference") | Gemini's reading takes in held-out real data, which the scope excludes. The near miss to `held-out-set` already covers it; the alias "probe" is the clearer word. |
| use | pass ("what decision the test result is meant to inform") | miss ("judging a model in real day-to-day practice") | Facet values are read under their question ("Which part of an evaluation is it about?"), which carries the sense; kept, noted. |
| alone, another output, any judge, clip-level agreement, diagnostic, hidden reference, instruction following, Jonathan, judge bias, judge quality, listener, LLM judge, milestone test, MOS predictor, position bias, primary test, procedure, real reference, request, self-preference, system-level agreement, test material | pass | pass | Weaker passes: "milestone test" and "primary test" were read by timing and weight only, neither reader saying who judges (other listeners; Jonathan); "instruction following" was read as following any request, not a style instruction to a TTS model; "request" as the prompt itself, not judging against it. |
