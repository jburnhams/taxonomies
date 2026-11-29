# Name test: openai guesses

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high (the log reports 0 reasoning tokens). No tool calls.
- **Run**: 2026-11-28T15:41:06Z to 2026-11-28T15:41:25Z (UTC), 19 s. Tokens: 18740 in, 502 out.
- Prompt: the whole of `prompt.md` (kit commit `878f661`), copied alone into a fresh empty temp directory, as the only input. API keys and proxy variables removed, no proxy.

## Reply

- alone: The judge rates one output on its own, without a comparison sample.
- another output: The judge compares the output with a second generated response to the same request.
- any judge: The assessment can be made by either a person or an automated judge.
- clip-level agreement: This measures how closely two judges’ ratings match for individual audio clips.
- diagnostic: A diagnostic is a check that helps explain a problem, such as whether a low voice-match score comes from pronunciation or pacing.
- hidden reference: A genuine sample from Jonathan is mixed in with the outputs, and the judge is unaware of its source.
- identification test: The judge tries to pick out Jonathan’s voice or writing from a set of samples.
- instruction following: The judge checks whether the output does what the request asked.
- Jonathan: Jonathan is the person whose voice and writing are being cloned, and this label means he judges the output himself.
- judge bias: A judge consistently favors some outputs for reasons unrelated to the quality being assessed.
- judge quality: This describes how reliably a judge assesses the quality the test is meant to measure.
- listener: A person listens to a speech sample and gives a judgment about what they hear.
- LLM judge: A large language model evaluates an output against the test criteria.
- milestone test: The team runs this test at a defined stage to see whether the model is ready to move on.
- MOS predictor: This model predicts the mean opinion score that human listeners would give a speech clip.
- position bias: A judge tends to favor an output because of where it appears in the presentation order.
- primary test: This is the main test used to decide how well the model meets its goal.
- procedure: The procedure specifies how samples are presented and how judgments are collected.
- real reference: The judge uses an authentic recording or piece of writing by Jonathan as the comparison sample.
- request: The request is the prompt that tells the model what to say or write.
- self-preference: A model acting as judge tends to favor outputs it generated itself.
- system-level agreement: This measures how closely judges agree about whole systems after combining ratings across samples.
- test case: One test case specifies a particular request and what the judge should assess in the resulting output.
- test material: These are the prompts, clips, or written samples used to run the test.
- use: This indicates what decision the test result is meant to inform.
