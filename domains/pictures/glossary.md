# Pictures taxonomy: glossary

**In one line**: one entry per concept in the Etch design, with the word to use, a definition, an example and a near
miss: five words of the design, the five subject groups of flashtap's catalogue, and six concepts whose names have
more than one sense.

**In plain words**: Etch gives every picture a concept and asks callers for pictures by name. This file fixes the
words the design uses and starts the list of concepts those names resolve to. It is a **first batch**, not the
902 pictures: concept entries are added as a name is asked for that needs a decision (a name with two senses, an alias
that is not obvious). Everything is `candidate` until stage 1 passes its rounds (spec G3), and the entry format is
[`design/spec.md` §4](../../design/spec.md#4-glossarymd).

**Status**: started 2026-12-20 (Jonathan chose to start the domain, Etch design Q4); 18 `candidate` entries; no round
has been run. Examples link to flashtap `cbc683c` and strata-etch `2aed94b`.

## Label choices for Jonathan's veto (J8)

1. **`subject group`, not "category"**: T3 refuses "category" as a label word (a claim word). "Category" is kept as an
   alias, since it is flashtap's field name.
2. **The five subject groups are flashtap's (Noto's) five**, relabelled in plain words: `living-thing` (animals-nature),
   `food` (food-drink), `travel` (travel-places), `object`, `activity`. The design wants a finer set (animals,
   shapes, actions); that needs a round and a bigger sample, so it is left for stage 2 (see `scope.md`).
3. **A concept entry exists only where a name has more than one sense**, so the first batch is six, not 902.

## Core terms

### picture (`picture`)

- **Definition**: A picture is an image of one concept that Etch stores as SVG and serves as a bitmap.
- **Scope**: Includes imported icons, drawn illustrations and spec-backed `map:` / `diagram:` assets in any look. Excludes data-driven charts, maps and interactive widgets drawn from numeric or state parameters (`learning:parametric-manipulative`).
- **Example**: [catalogue.json: 902 pictures](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A photograph: Etch holds drawings, and a photograph is a `capture` in `visual`.
- **Kind**: thing
- **Related**: `concept`, `look`
- **Status**: candidate
- **Warrant**: docs/design.md §1, §5 (`pictures` table); flashtap catalogue.json.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain). 2026-12-20 scope clarified for spec-backed diagrams and maps.

### concept (`concept`)

- **Definition**: A concept is a thing, living thing or action that has one name people ask a picture for.
- **Scope**: Includes the concept's plural and its aliases. Excludes a word with several senses: each sense is its own concept.
- **Aliases**: subject
- **Example**: [catalogue.json: noto:cat](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A name such as "bat" on its own: it can name two concepts, so the entry for each sense carries the sense in its definition.
- **Kind**: thing
- **Related**: `picture`
- **Status**: candidate
- **Warrant**: docs/design.md §3 decision 5 (one picture per concept and look); strata-etch `concepts` table.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### look (`look`)

- **Definition**: A look is a set of drawing rules (palette, line weight, level of detail) that makes pictures read as one family.
- **Scope**: Includes an imported icon set treated as one look (`noto`, `lucide`) and the looks strata-agent names. Excludes a single picture's own choices.
- **Aliases**: style
- **Example**: [design.md §3 decision 3](https://github.com/jburnhams/strata-etch/blob/2aed94b/docs/design.md)
- **Near miss**: A theme of an app: a theme styles the screens, a look styles the pictures.
- **Kind**: thing
- **Related**: `audience`, `picture`
- **Status**: candidate
- **Warrant**: docs/design.md §3; strata-agent `diagrams/looks.py` (`child-vivid`, `educational`).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### audience (`audience`)

- **Definition**: An audience is a role a picture is made to serve, named for its use and never for an age.
- **Scope**: Includes `early`, `learner` and `plain` as proposed in docs/design.md Q3. Excludes a person or a year group.
- **Example**: [design.md Q3](https://github.com/jburnhams/strata-etch/blob/2aed94b/docs/design.md)
- **Near miss**: A learner's age or year group: Flashtap decides by ability and stores no age.
- **Kind**: role
- **Related**: `look`
- **Status**: candidate
- **Warrant**: docs/design.md §9 Q3 (proposed names, not yet chosen by Jonathan).
- **History**: 2026-12-20 added; the three names are Jonathan's to choose (design Q3).

### subject group (`subject-group`)

- **Definition**: A subject group is a sorting question for a concept: which broad kind of thing does the picture show.
- **Scope**: Facet. Values follow the five groups of the Noto emoji set that flashtap's catalogue uses. Excludes tags, which are free words.
- **Aliases**: category
- **Example**: [catalogue.json: category field](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A look: a group says what is shown, a look says how it is drawn.
- **Kind**: property
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (`category`, five values over 902 pictures); docs/design.md §6.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

## Subject group values (`subject-group`)

### living thing (`living-thing`)

- **Definition**: A living thing is a subject group of concepts that are animals, plants or other nature.
- **Scope**: Includes animals, birds, insects, flowers and trees (172 of 902 pictures). Excludes food made from them (`food`) and weather (`travel`).
- **Aliases**: animals-nature
- **Example**: [catalogue.json: noto:cow](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A cooked chicken: it is `food`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `category: animals-nature`.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### food (`food`)

- **Definition**: Food is a subject group of concepts that are things people eat or drink.
- **Scope**: Includes dishes, fruit, vegetables and drinks (141 of 902). Excludes the plant it grows on (`living-thing`) and a cup or knife (`object`).
- **Aliases**: food-drink
- **Example**: [catalogue.json: noto:pizza](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: An apple tree: a `living-thing`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `category: food-drink`.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### travel (`travel`)

- **Definition**: Travel is a subject group of concepts that are places, buildings, vehicles, weather or sky.
- **Scope**: Includes the flashtap catalogue's `travel-places` group (226 of 902). Excludes tools and household things (`object`).
- **Aliases**: travel-places
- **Example**: [catalogue.json: noto:bus](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A suitcase: an `object`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `category: travel-places`.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### object (`object`)

- **Definition**: An object is a subject group of concepts that are made things people use, wear or own.
- **Scope**: Includes tools, clothes, instruments and symbols (276 of 902). Excludes vehicles and buildings (`travel`).
- **Aliases**: objects
- **Example**: [catalogue.json: noto:key](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A bicycle: it is `travel`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `category: objects`.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### activity (`activity`)

- **Definition**: An activity is a subject group of concepts that are sports, games, events or awards.
- **Scope**: Includes the equipment of a game and medals (87 of 902). Excludes the people who play.
- **Aliases**: activities
- **Example**: [catalogue.json: noto:1st-place-medal](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A ball used for no game in the picture: an `object`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `category: activities`.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

## Concepts with more than one sense

### bat (`bat`)

- **Definition**: A bat is a flying mammal that hangs upside down to rest.
- **Scope**: The animal. A cricket or baseball bat is a different concept.
- **Example**: [catalogue.json: noto:bat](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A cricket bat: sports equipment, not yet in the catalogue; it would be its own concept.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:bat`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### mouse (`mouse`)

- **Definition**: A mouse is a small rodent with a long tail.
- **Scope**: The animal. The computer mouse is `computer-mouse`.
- **Example**: [catalogue.json: noto:mouse](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A computer mouse: see `computer-mouse`.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:mouse`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### computer mouse (`computer-mouse`)

- **Definition**: A computer mouse is a hand-held device that moves a pointer on a screen.
- **Scope**: Includes wired and wireless mice. Excludes the animal (`mouse`).
- **Example**: [catalogue.json: noto:computer-mouse](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A touchpad: it moves a pointer without being held.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:computer-mouse`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### seal (`seal`)

- **Definition**: A seal is a sea mammal with flippers that rests on shore or ice.
- **Scope**: The animal. A stamp for pressing a mark into wax is a different concept.
- **Example**: [catalogue.json: noto:seal](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A sea lion: a different animal that has ear flaps.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:seal`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### ring (`ring`)

- **Definition**: A ring is a band of metal worn on a finger.
- **Scope**: The jewellery. A circle, a bell's sound and a boxing ring are different concepts.
- **Example**: [catalogue.json: noto:ring](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A circle: a shape with no band.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:ring`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

### bank (`bank`)

- **Definition**: A bank is a building where people keep money.
- **Scope**: The building. The side of a river is a different concept.
- **Example**: [catalogue.json: noto:bank](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A piggy bank: a pot for coins at home, a different concept.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json `noto:bank`; a name with more than one common sense (design.md §4 step 1b).
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

## Diagram and map assets (2026-12-20)

### picture spec (`picture-spec`)

- **Definition**: A picture spec is a look-independent structured brief describing the elements, layout relations, labels, constraints and alt text of a complex diagram, map or scene.
- **Scope**: Used in Etch for prefixed non-parametric assets (`map:`, `diagram:`, reserved `scene:`) drawn and checked through `strata-agent`. Excludes plain single-concept illustrations that need no layout brief (`concept`) and visual styling rules (`look`).
- **Related**: `picture`, `concept`, `look`
- **Example**: A brief for `diagram:plant-parts` listing root, stem, leaf and flower elements, labels, forbidden text and alt description.
- **Near miss**: A `learning:diagram-brief` inside a lesson draft: that is the lesson's request before Etch stores its own versioned picture spec.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: learning-architecture agreed design 2026-12-20 (`strata-etch` contract for diagrams and maps).
- **History**: 2026-12-20 added as candidate (learning-architecture phase 1).

### picture region (`picture-region`)

- **Definition**: A picture region is a named interactive area defined in normalised coordinates on a picture so tapping or labelling stays aligned with the drawing.
- **Scope**: Covers `polygon`, `rect` and `circle` outlines stored with a `picture` (coordinates `0` to `1` across and down) for maps and labelled diagrams rendered by `Hotspots`. Excludes decorative shapes inside the SVG artwork itself.
- **Related**: `picture`, `picture-spec`
- **Example**: The polygon outline labelled `Wales` stored alongside `map:uk-countries` in Etch.
- **Near miss**: A polygon hard-coded inside a consumer app's content pack: that splits hit-testing geometry away from its SVG master.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: learning-architecture agreed design 2026-12-20 (`strata-etch` contract for diagrams and maps).
- **History**: 2026-12-20 added as candidate (learning-architecture phase 1).
