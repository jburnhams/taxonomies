# Pictures taxonomy: map to other contexts

**In one line**: which pictures terms look like terms of the `visual`, `ux` and `learning` contexts but mean something else, so a word keeps one meaning in each context (spec C1, C3).

**In plain words**: Etch's pictures are drawings it stores and serves, not photographs, and a look styles pictures the way a theme styles screens. Where a word could be confused across contexts, the link says so. `closeMatch` is the default (C3); only `relatedMatch` is used here, because no pictures term has the same definition as a term elsewhere.

## Links (spec §5)

- `picture` relatedMatch `visual:capture`: a capture is a photograph or scan of something in the world; a picture here is a drawing of one concept. Both are images, but only a capture is evidence of a real scene.
- `look` relatedMatch `ux:theme`: a theme is the set of colour, type and shape roles that styles an app's screens; a look is the set of drawing rules (palette, line weight, detail) that styles its pictures. A product can have one of each, chosen separately.
- `picture` relatedMatch `learning:representation`: a picture is a fixed SVG master served by Etch; a `learning:representation` spans any concrete, pictorial or symbolic teaching form, including dynamic widgets.
- `picture` relatedMatch `learning:parametric-manipulative`: a picture is stored as an SVG master (illustration, diagram or map), whereas a parametric manipulative is rendered dynamically from structured state in `strata-react`.
- `picture-spec` relatedMatch `learning:diagram-brief`: a picture spec is Etch's look-independent structured brief driving diagram, map or scene drawing; a `learning:diagram-brief` is the lesson author's upstream request.
- `concept` relatedMatch `learning:word-list`: a concept names what a picture shows across apps; a `learning:word-list` holds words and lexical facts referencing a concept by descriptive name.

## Not linked

- `audience` and `subject-group`: no term in `learning`, `visual`, `ux` or `agents` covers them, so there is nothing to map. A learner's age or year group is named in `audience`'s near miss only to say what an audience is not.
