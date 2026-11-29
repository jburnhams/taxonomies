# Recommending taxonomy: map to other contexts

**In one line**: which recommending terms are the same as, or only look like, terms of the `learning`,
`voice`, `prompts` and `ux` contexts (spec C1, C3); filled in when the glossary has entries.

## Candidates seen in the harvest

- `item`: a catalogue item or activity template here; `learning:item` is an assessment item. Different
  concepts; a Flashtap round is an activity here and holds `learning` items.
- `subject`: a person in the framework (§4.1); `learning:subject` is maths, literacy. Clash: one of them
  should not use the word in shared docs (label choice at step 6).
- `evidence`: the framework's derived record about a person's preference or outcome; `learning` uses it for
  evidence of ability. relatedMatch; the curriculum service's evidence feeds desirability, ours feeds preference.
- `engagement`: `learning:engagement` is an area (motivation, rewards, games); here it is an outcome to predict.
  To check.
- `sequencing`: `learning:sequencing` (how software chooses what comes next) is close to this whole domain's
  policy and selection terms; broadMatch candidate.
- `feedback`: implicit feedback (a person's signal) here; feedback to a learner in `learning`. Different.
- `reward`: `voice:reward` ("an automatic score used to train a model or choose among its outputs, never also
  the metric that judges it") is close to a bandit's reward; closeMatch candidate.
- `preference data`: `voice:preference data` (his A/B choices or edits, kept to train a model) is a kind of
  explicit feedback here.
- `model`, `eval`, `benchmark`, `LLM judge`: follow `prompts` where LLM enrichment or LLM-written profiles appear.
