# Visual stage 1, round 2: name test results

**In one line**: 50 of 53 labels pass (94%, target 80%, T9). Of round 1's four new labels, three pass (`storage`,
`real degraded photos`, `false detail`) and one fails (`description only`). `theory` and `inferred detail`, borderline in round 1, fail.

Readers: GPT-6.2-Astra ([guesses-openai.md](./guesses-openai.md)) and Gemini 3.8 Flash
([guesses-gemini.md](./guesses-gemini.md)), each given [prompt.md](./prompt.md) alone. Scored as round 1.

| Label | Fails because | New label |
|---|---|---|
| description only | both read it as a verbal or written description of the person, not a claim without a measurement | unmeasured claim |
| theory | gemini read it as the repo's own framework, in both rounds | proof |
| inferred detail | gemini included details from "learned priors", which is `synthesised detail` (Codex review on PR #64) | kept: it is the agenda's evidence-level word (N6); near miss tightened |

Both new labels are untested; the next name test checks them.
