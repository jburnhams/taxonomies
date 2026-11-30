# Visual stage 1, round 1: name test results

**In one line**: 49 of 53 labels pass (92%, target 80%, T9). Four fail and are relabelled: `account`,
`records`, `real photos` and `hallucination`.

Readers: GPT-6.2-Astra ([guesses-openai.md](./guesses-openai.md)) and Gemini 3.8 Flash
([guesses-gemini.md](./guesses-gemini.md)), each given [prompt.md](./prompt.md) alone. Scored by this thread's
Claude against each label's definition: a label passes when both guesses fit it. Lenient on facet values read as
the thing rather than the task or kind of support (`geometry` read as facial shape), strict on near misses.

| Label | Fails because | New label |
|---|---|---|
| account | read as a provenance record and as a relative's testimony | description only |
| records | read as birth certificates and archive documents, not the task of what is stored | storage |
| real photos | read as any camera photo, which does not separate it from `benchmark` | real degraded photos |
| hallucination | both read it as an unsupported detail, which is `synthesised detail` | false detail |

Borderline passes, watched in round 2: `theory` (openai read it as a framework, gemini as a general principle),
`derivative` (gemini listed a scan as one), `reference photo` (gemini added "or judge its output", the ground-truth
sense), `inferred detail` (openai included priors).
