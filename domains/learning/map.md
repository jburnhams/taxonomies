# Learning taxonomy: map to other contexts

**In one line**: which learning terms are the same as, or only look like, terms of the `agents`, `voice`, `ux` and
`pictures` contexts (spec C1, C3); filled in when the glossary has entries.

## Links (spec §5)

- `representation` relatedMatch `pictures:picture`: a `pictures:picture` is a stored SVG asset (illustration, diagram or map) owned by Etch; a `representation` here is any concrete, pictorial or symbolic form of a concept, including dynamic widgets (`parametric-manipulative`).
- `parametric-manipulative` relatedMatch `pictures:picture`: a parametric manipulative is rendered dynamically from structured state in `strata-react`, whereas a `pictures:picture` is a fixed SVG master served by Etch (which a manipulative may embed in sub-slots).
- `diagram-brief` relatedMatch `pictures:picture-spec`: a diagram brief is the lesson's written description of what a diagram must show; `pictures:picture-spec` is Etch's look-independent structured brief driving diagram, map or scene drawing and checks.
- `word-list` relatedMatch `pictures:concept`: a word list names words and lexical facts with a descriptive `picture_ref`; `pictures:concept` names what a picture shows across apps (two words may share a concept or differ by sense).

## Candidates seen in the harvest

- `benchmark`: Scotland's curriculum benchmarks are not `agents:benchmark`; a model benchmark
  (srs-benchmark) is. relatedMatch at most.
- `eval`: learning-research says "evaluation" for trials of teaching; `agents:eval` is a test of a model or
  agent. Different concepts.
- `feedback`: to a learner after an answer; `ux` uses it for interface responses. To check.
- `recording`: a grown-up's recording of a sound on Flashtap's Sounds screen is close to `voice:take`. To check.
