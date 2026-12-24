# Pictures taxonomy: glossary

**In one line**: one entry per concept in the Etch design, with the word to use, a definition, an example and a near
miss: five words of the design, the sixteen subject groups that split flashtap's five, and thirty concepts whose names have
more than one sense.

**In plain words**: Etch gives every picture a concept and asks callers for pictures by name. This file fixes the
words the design uses and starts the list of concepts those names resolve to. It is a **first batch**, not the
902 pictures: concept entries are added as a name is asked for that needs a decision (a name with two senses, an alias
that is not obvious). Everything is `candidate` until stage 1 passes its rounds (spec G3), and the entry format is
[`design/spec.md` §4](../../design/spec.md#4-glossarymd).

**Status**: started 2026-12-20 (Jonathan chose to start the domain, Etch design Q4); 54 `candidate` entries; stage 2 round 1 run the same day ([`rounds/stage2-round-1`](./rounds/stage2-round-1/results.md)). Examples link to flashtap `cbc683c` and strata-etch `2aed94b`.

## Label choices for Jonathan's veto (J8)

1. **`subject group`, not "category"**: T3 refuses "category" as a label word (a claim word). "Category" is kept as an
   alias, since it is flashtap's field name.
2. **Sixteen subject groups replace flashtap's (Noto's) five** (stage 2, rounds 1 and 2): `animal`, `plant`, `sky-weather`, `food`, `place`, `vehicle`, `clothing`, `tool-device`, `home`, `office`, `money`, `sport`, `toy-game`, `award`, `party-festival`, `time`. Round 1 had `household-office` and `play-celebration`; Jonathan asked for them to be split (home is not office, toys are not medals).
3. **A concept entry exists only where a name has more than one sense**, so there are thirty, not 902. The full list of 902 is `concepts.csv`.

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
- **Scope**: Facet. Sixteen values (the leaves; `made-thing` is the parent of nine of them), a split of the five groups of the Noto emoji set that flashtap's catalogue uses. Excludes tags, which are free words.
- **Aliases**: category
- **Example**: [catalogue.json: category field](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A look: a group says what is shown, a look says how it is drawn.
- **Kind**: property
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (`category`, five values over 902 pictures); docs/design.md §6.
- **History**: 2026-12-20 added (stage 1 started; Jonathan chose to start the domain).

## Subject group values (`subject-group`)

### animal (`animal`)

- **Definition**: An animal is a subject group of concepts that are creatures.
- **Scope**: Includes mammals, birds, fish, insects, reptiles and imagined animals such as a dragon, with their faces and paw prints. Excludes the meat or eggs of an animal (`food`) and a toy copy of one (`toy-game`). (135 of 902 pictures)
- **Example**: [catalogue.json: cow](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A roast chicken: it is `food`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (animals-nature (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### plant (`plant`)

- **Definition**: A plant is a subject group of concepts that are plants or parts of plants.
- **Scope**: Includes trees, flowers, leaves, mushrooms and coral. Excludes a fruit or vegetable meant to be eaten (`food`) and a christmas tree used as a decoration (`party-festival`). (33 of 902 pictures)
- **Example**: [catalogue.json: sunflower](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: An apple: it is `food`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (animals-nature (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### sky weather (`sky-weather`)

- **Definition**: Sky weather is a subject group of concepts that are the sky, the weather or a natural element.
- **Scope**: Includes the sun, moon phases, stars, clouds, rain, snow, fire, water and mountains. Excludes a place built by people (`place`) and an umbrella, which is `clothing` (rain drops falling on one is `sky-weather`). (60 of 902 pictures)
- **Example**: [catalogue.json: rainbow](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A weather vane on a roof: a `tool-device`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (travel-places (part), animals-nature (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### food (`food`)

- **Definition**: Food is a subject group of concepts that are things people eat or drink, or the dishes used to serve them.
- **Scope**: Includes fruit, vegetables, meals, sweets, drinks, plates and chopsticks. Excludes the plant it grows on (`plant`) and a jar or bottle that only holds it (`home`). (139 of 902 pictures)
- **Example**: [catalogue.json: pizza](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: An apple tree: it is a `plant`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (food-drink).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### place (`place`)

- **Definition**: A place is a subject group of concepts that are a building, a landmark or a scene.
- **Scope**: Includes houses, castles, stations, bridges, statues, cityscapes and maps. Excludes a vehicle that travels there (`vehicle`) and the weather over it (`sky-weather`). (60 of 902 pictures)
- **Example**: [catalogue.json: castle](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A bus: it is a `vehicle`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (travel-places (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### vehicle (`vehicle`)

- **Definition**: A vehicle is a subject group of concepts that are machines for travelling.
- **Scope**: Includes cars, buses, trains, aeroplanes, boats, bicycles and wheelchairs. Excludes the station or road they use (`place`). (64 of 902 pictures)
- **Example**: [catalogue.json: taxi](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A bus stop: it is a `place`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (travel-places (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### clothing (`clothing`)

- **Definition**: Clothing is a subject group of concepts that are worn on the body.
- **Scope**: Includes shirts, shoes, hats, bags, jewellery, glasses and umbrellas held or carried. Excludes a tool kept in a pocket (`tool-device`). (54 of 902 pictures)
- **Example**: [catalogue.json: shirt](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A suitcase: it is a `home` thing carried, not worn.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (objects (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### tool device (`tool-device`)

- **Definition**: A tool device is a subject group of concepts that are tools, instruments or electronic devices.
- **Scope**: Includes hammers, phones, laptops, cameras, microscopes, musical instruments, medical items and keys. Excludes furniture (`home`) and stationery (`office`). (127 of 902 pictures)
- **Example**: [catalogue.json: hammer](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A desk: it is a `home` thing.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (objects (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

### household item (`home`)

- **Definition**: A household item is a subject group of concepts that are everyday things of a house.
- **Scope**: Includes furniture, beds, baths, toilets, cleaning and washing items, lamps, doors, windows, mirrors, wall clocks, candles and an umbrella lying on the ground. Excludes paper and stationery (`office`), money (`money`) and a tool or device (`tool-device`). (40 of 902 pictures)
- **Example**: [catalogue.json: sofa](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A pencil: it is an `office` thing.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### office item (`office`)

- **Definition**: An office item is a subject group of concepts that are paper and the things used with it.
- **Scope**: Includes books, notebooks, pens and pencils, files, mail, envelopes, calendars, charts, labels, pins and clips. Excludes a laptop or phone (`tool-device`) and money (`money`). (61 of 902 pictures)
- **Example**: [catalogue.json: closed book](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A sofa: it is a `home` thing.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### money (`money`)

- **Definition**: Money is a subject group of concepts that are used to pay.
- **Scope**: Includes coins, banknotes, payment cards and bags of money. Excludes the building where it is kept (`place`). (9 of 902 pictures)
- **Example**: [catalogue.json: euro banknote](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A bank: it is a `place`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### sport (`sport`)

- **Definition**: Sport is a subject group of concepts that are gear for ball games, racket games, snow and ice, or exercise.
- **Scope**: Includes balls, nets, rackets, skis, skates, gloves, weights and fishing and archery gear. Excludes a prize won at a sport (`award`) and a toy ball for play (`toy-game`). (29 of 902 pictures)
- **Example**: [catalogue.json: soccer ball](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A trophy: it is an `award`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### toy game (`toy-game`)

- **Definition**: A toy game is a subject group of concepts that are toys, games or rides for play.
- **Scope**: Includes dolls, teddy bears, playing cards, dice, puzzles, video games, kites, yo-yos, slides and carousels. Excludes the equipment of a sport (`sport`) and party items (`party-festival`). (27 of 902 pictures)
- **Example**: [catalogue.json: teddy bear](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A football: it is `sport` equipment.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### award (`award`)

- **Definition**: An award is a subject group of concepts that are prizes.
- **Scope**: Includes medals, trophies, ribbons and rosettes. Excludes the sport or contest itself (`sport`). (10 of 902 pictures)
- **Example**: [catalogue.json: trophy](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A football: it is `sport` equipment.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### party festival (`party-festival`)

- **Definition**: A party festival is a subject group of concepts that belong to parties, festivals and ceremonies.
- **Scope**: Includes balloons, fireworks, gifts, lanterns, decorations, tickets and a wedding. Excludes toys (`toy-game`) and prizes (`award`). (26 of 902 pictures)
- **Example**: [catalogue.json: party popper](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A teddy bear: it is a `toy-game` item.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.
- **History**: 2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request).

### made thing (`made-thing`)

- **Definition**: A made thing is a subject group of concepts that are objects people make and use, and the parents of nine narrower groups.
- **Scope**: A parent that stays empty by design (spec T6's "no empty value" is about leaves, and this value exists only to keep the top level near a dozen, S5): no picture is sorted into it, only into one of its nine children (`clothing`, `tool-device`, `home`, `office`, `money`, `sport`, `toy-game`, `award`, `party-festival`). Excludes food (`food`), vehicles (`vehicle`) and buildings (`place`).
- **Example**: [catalogue.json: hammer](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A taxi: a `vehicle`.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: stage2-round-2: the facet had sixteen values and spec T6 allows about a dozen; a missing level, so the nine kinds of made object got a parent (spec S5).
- **History**: 2026-12-20 added (stage 2, round 2).

### time (`time`)

- **Definition**: Time is a subject group of concepts that show a clock reading or a timer.
- **Scope**: Includes the clock faces for each hour and half hour, and the hourglass and timer. Excludes a wall clock as furniture (`home`). (28 of 902 pictures)
- **Example**: [catalogue.json: six o’clock](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A calendar: it is an `office` thing.
- **Kind**: property
- **Facet**: `subject-group`
- **Status**: candidate
- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field (travel-places (part)).
- **History**: 2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven).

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

### joker (`joker`)

- **Definition**: A joker is a playing card with a jester on it, used as a wild card.
- **Scope**: The card. A person who tells jokes or a court jester is a different concept.
- **Example**: [catalogue.json: joker](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A court jester: a person, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 40, `joker`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `joker (playing card)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### kite (`kite`)

- **Definition**: A kite is a light frame covered in paper or cloth that flies on a string in the wind.
- **Scope**: The toy. The bird of prey of the same name is a different concept.
- **Example**: [catalogue.json: kite](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A kite bird: a bird of prey, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 42, `kite`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `kite (toy)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### cricket (`cricket`)

- **Definition**: A cricket is a jumping insect that chirps by rubbing its wings together.
- **Scope**: The insect. The bat-and-ball game is a different concept (`cricket game`).
- **Example**: [catalogue.json: cricket](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A cricket game: the sport, with its own picture.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 119, `cricket`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `cricket (insect)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### ram (`ram`)

- **Definition**: A ram is an adult male sheep with curved horns.
- **Scope**: The animal. Computer memory and a battering ram are different concepts.
- **Example**: [catalogue.json: ram](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: Computer memory: a part of a computer, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 215, `ram`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `ram (sheep)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### turkey (`turkey`)

- **Definition**: A turkey is a large farm and wild bird with a fan tail and a red wattle.
- **Scope**: The bird. The country and the roast dish are different concepts.
- **Example**: [catalogue.json: turkey](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: Roast turkey: a meal, a `food`.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 248, `turkey`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `turkey (bird)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### wing (`wing`)

- **Definition**: A wing is a feathered limb that a bird flies with.
- **Scope**: The bird's wing. An aircraft wing and a building wing are different concepts.
- **Example**: [catalogue.json: wing](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: An aircraft wing: part of an aeroplane, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 256, `wing`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `wing (bird)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### cookie (`cookie`)

- **Definition**: A cookie is a small flat baked sweet biscuit, often with chocolate chips.
- **Scope**: The biscuit. A browser cookie is a different concept.
- **Example**: [catalogue.json: cookie](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A browser cookie: data a website stores, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 297, `cookie`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `cookie (biscuit)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### flute (`flute`)

- **Definition**: A flute is a thin wind instrument played by blowing across a hole at its side.
- **Scope**: The musical instrument. A champagne glass of the same name is a different concept.
- **Example**: [catalogue.json: flute](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A champagne flute: a tall narrow glass, a `food` item.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 494, `flute`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `flute (instrument)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### glasses (`glasses`)

- **Definition**: Glasses is a frame holding two lenses, worn in front of the eyes to see better.
- **Scope**: The spectacles. Drinking glasses are a different concept.
- **Example**: [catalogue.json: glasses](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: Drinking glasses: cups for a drink, in the catalogue as `clinking glasses`.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 500, `glasses`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `glasses (spectacles)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### key (`key`)

- **Definition**: A key is a small metal tool that opens a lock.
- **Scope**: The lock key. A piano key and a map key are different concepts.
- **Example**: [catalogue.json: key](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A piano key: part of a keyboard instrument, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 523, `key`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `key (lock)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### keyboard (`keyboard`)

- **Definition**: A keyboard is a set of keys that a person types on to enter text into a computer.
- **Scope**: The computer keyboard. The piano-style instrument is `musical keyboard`.
- **Example**: [catalogue.json: keyboard](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A musical keyboard: an instrument, its own concept.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 524, `keyboard`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `keyboard (computer)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### link (`link`)

- **Definition**: A link is a loop of a chain, or the chain symbol that shows two things are joined.
- **Scope**: The chain-link picture. A web address a person clicks is a different concept in use, shown with the same picture.
- **Example**: [catalogue.json: link](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A hyperlink on a page: text, not a picture of a thing.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 534, `link`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `link (chain)`.
- **History**: 2026-12-20 added (stage 2, round 1). 2026-12-24 redefined (`ring` here is the jewellery).

### pen (`pen`)

- **Definition**: A pen is a hand-held tool that writes with ink.
- **Scope**: The writing pen. A fenced animal enclosure is a different concept.
- **Example**: [catalogue.json: pen](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A pig pen: a fenced yard for animals, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 590, `pen`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `pen (writing)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### pick (`pick`)

- **Definition**: A pick is a heavy tool with a pointed iron head on a handle, for breaking rock or hard ground.
- **Scope**: The mining tool. A guitar pick is a different concept.
- **Example**: [catalogue.json: pick](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A guitar pick: a small plastic plectrum, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 593, `pick`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `pick (tool)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### present (`present`)

- **Definition**: A present is a gift wrapped in paper and tied with a ribbon.
- **Scope**: The wrapped gift. The present moment is a different concept.
- **Example**: [catalogue.json: present](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: The present time: now, not a thing to draw.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 601, `present`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `present (gift)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### ruler (`ruler`)

- **Definition**: A ruler is a flat strip with a straight edge marked in units, used to measure and draw lines.
- **Scope**: The measuring tool. A king or queen who rules is a different concept.
- **Example**: [catalogue.json: ruler](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A monarch: a person, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 614, `ruler`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `ruler (measure)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### shower (`shower`)

- **Definition**: A shower is a fixed spray head that a person washes under.
- **Scope**: The bathroom shower. A short fall of rain is a different concept.
- **Example**: [catalogue.json: shower](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A rain shower: weather, with its own pictures such as `umbrella with rain drops`.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 631, `shower`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `shower (bathroom)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### sponge (`sponge`)

- **Definition**: A sponge is a soft, porous block that soaks up water, used for washing.
- **Scope**: The cleaning sponge. The sea animal and the sponge cake are different concepts.
- **Example**: [catalogue.json: sponge](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A sea sponge: an animal, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 640, `sponge`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `sponge (cleaning)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### window (`window`)

- **Definition**: A window is a glass-filled opening in a wall that lets in light and air.
- **Scope**: The window of a building. A window on a computer screen is a different concept.
- **Example**: [catalogue.json: window](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A computer window: a box on a screen, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 669, `window`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `window (building)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### bridge (`bridge`)

- **Definition**: A bridge is a structure that carries a road, path or railway over water or a gap.
- **Scope**: The structure. The card game and a dental bridge are different concepts.
- **Example**: [catalogue.json: bridge](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: The card game bridge: a game, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 698, `bridge`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `bridge (structure)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### desert (`desert`)

- **Definition**: A desert is a dry, sandy place with very little rain.
- **Scope**: The landscape. The pudding course `dessert` is a different word and concept.
- **Example**: [catalogue.json: desert](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A dessert: a sweet course, a `food`.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 728, `desert`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `desert (landscape)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### fire (`fire`)

- **Definition**: A fire is a mass of flames and heat from something burning.
- **Scope**: The flames. Being dismissed from a job is a different concept.
- **Example**: [catalogue.json: fire](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: Gunfire: shooting, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 738, `fire`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `fire (flames)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### star (`star`)

- **Definition**: A star is a bright point of light in the night sky, drawn with five points.
- **Scope**: The sky star. A rating star and a celebrity are different concepts.
- **Example**: [catalogue.json: star](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A film star: a famous person, not in the catalogue.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 854, `star`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `star (sky)`.
- **History**: 2026-12-20 added (stage 2, round 1).

### musical keyboard (`musical-keyboard`)

- **Definition**: A musical keyboard is a row of black and white keys that a person plays to make music.
- **Scope**: The instrument. The keyboard of a computer is `keyboard`.
- **Example**: [catalogue.json: musical keyboard](https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json)
- **Near miss**: A computer keyboard: keys for typing, its own concept.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: flashtap catalogue.json (concept 562, `musical keyboard`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `musical keyboard`.
- **History**: 2026-12-20 added (stage 2, round 1).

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
