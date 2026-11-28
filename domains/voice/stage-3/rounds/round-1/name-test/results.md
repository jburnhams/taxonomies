# Voice stage 3, round 1: name test (T9) results

**In one line**: all 20 labels pass with both readers.

Readers: GPT-6.2-Astra and Gemini 4 Carbon High, given only the labels and the domain's
one-paragraph context ([`prompt.md`](prompt.md)); replies in `guesses-*.md`. A pass is a
guess that names the definition's sense and not a sense its scope excludes.

| Label | openai | gemini | Note |
|---|---|---|---|
| architecture, augmentation, bake-off, codec, data, distillation, inference-time search, input, mixed data, model collapse, others' data, preference, real data, real-to-synthetic ratio, refinement, speaker encoder, synthetic data, vocoder, voice conversion, weight training | pass | pass | Weaker passes: OpenAI read "data" as the examples themselves, not making or mixing them (the facet question carries the method sense); "bake-off" was read as any comparison of approaches, neither reader saying it compares candidate teachers on his data. |
