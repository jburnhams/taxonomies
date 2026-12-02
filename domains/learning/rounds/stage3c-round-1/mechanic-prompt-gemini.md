# Stage 3c Independent Classification Task (rater=gemini, seed=403)

Classify each of the 60 unseen learning-exercise scenarios below into **ONE** `interaction-mechanic` value:

- `dialogue-roleplay`: engage in multi-turn back-and-forth spoken or text conversation, character role-play or Socratic inquiry with a person or AI.
- `adjust-instrument`: continuously dial, slide, rotate or position a measurement or control instrument (clock hands, number-line slider, thermometer, Rekenrek bead bar, turn dial).
- `encode-compose`: author, type or assemble structured symbolic or media output (typing/writing text, spelling with letter tiles, building sentences with word magnets, composing music loop grids, snapping code blocks). Precedence: any discrete letter/word/code/music tile assembly is `encode-compose`, not `construct-manipulate`.
- `sort-classify`: assign items into two or more labelled categories, buckets, hoops or Venn sets.
- `real-world-task`: carry out an everyday practical-life, crafting, cooking, gardening or physical tabletop board/card game routine in the physical world.
- `spatial-explore`: navigate and investigate a 3D, VR, AR or real-world outdoor/indoor environment (steering, walking, teleporting, spinning a globe, hunting/spotting landmarks or objects).
- `speak-recite`: produce single-turn or rhythmic spoken or sung output (reading aloud, chanting, echoing melodies/phonemes/rhymes) without multi-turn conversation.
- `sequence-order`: place items, numbers, events, timeline cards or steps into an ordered sequence.
- `select-match`: pick, tap or pair from discrete presented options (multiple-choice, memory pairs, toggling fixed regions) without open building or ordering.
- `trace-draw`: produce guided or freehand 2D strokes via stylus, finger, pencil or brush (handwriting, tracing, sketching, painting, dot-grid drawing).
- `embodied-movement`: perform whole-body physical movement, dance, balance, hopping, rhythm clapping/stomping, sport actions or drama staging.
- `construct-manipulate`: assemble, combine, partition or rearrange discrete virtual or physical spatial/quantity pieces (blocks, counters, tangrams, coins, circuits) to form a target quantity, model or structure; excludes symbolic word, letter, code or music tile authoring (`encode-compose`).

## Output format
Return **ONLY** valid CSV sorted by `id` (`m01`..`m60`) with this exact header and 60 rows (no markdown fences, no commentary):
`id,interaction-mechanic`

## Items

- **m06**: A child drags twelve illustrated food cards into three labelled hoops: fruit, vegetable, and dairy.
- **m05**: A pupil selects the right homophone button from three options ('there', 'their', 'they're') to complete an on-screen sentence.
- **m09**: A pupil drags twelve everyday-object icons into 'has a computer inside' and 'no computer inside' bins.
- **m07**: A pupil sorts twenty spoken words into two buckets depending on whether they contain a long or short vowel sound.
- **m21**: A child drags a red thermometer mercury column up or down until it reads exactly 18 degrees Celsius.
- **m27**: A pupil uses a paintbrush on an easel to mix primary yellow and blue into shades of green across a landscape.
- **m25**: A learner slides a bead bar on a digital Rekenrek in one smooth push to show 8 beads.
- **m56**: A child practises buttoning a coat, pouring water cleanly from a jug into a cup, and wiping up any spills with a cloth.
- **m16**: A child snaps virtual interlocking cubes together into four equal towers of five to build 4 x 5.
- **m43**: A parent and child discuss an ethical picture-book dilemma back and forth, with the parent asking 'What would you do if...'.
- **m51**: Wearing a VR headset, a child teleports through an ancient Roman street inspecting market stalls and aqueducts.
- **m35**: A child arranges grapheme letter tiles ('sh', 'i', 'p') into boxes to spell a dictated word.
- **m44**: A pupil argues back and forth with a silly AI robot to convince it why a 5p coin is worth more than a larger 2p coin.
- **m03**: A pupil taps two out of six equal bars on a strip to shade two-sixths of the whole.
- **m52**: With a joystick, a learner steers a submarine through a 3D coral reef to photograph five sea creatures.
- **m36**: A child reads a list of ten decodable pseudo-words aloud into a microphone while an ASR model checks each phoneme.
- **m34**: A pupil moves magnetic word tiles on a rail to assemble a complete sentence with a conjunction and full stop.
- **m14**: A child puts four illustrated story scenes into beginning, middle, climax, and ending order.
- **m32**: A pupil snaps musical note blocks onto a four-bar grid sequencer to compose an original upbeat melody.
- **m37**: A pupil chants the 5 times table aloud in time with a metronome pulse.
- **m04**: A child taps the odd-one-out picture among four shapes where three are triangles and one is a pentagon.
- **m57**: Three friends sit around a carpet playing a physical Snakes and Ladders board game with a wooden die and counters.
- **m50**: A group of six children play a 3v3 end-zone ball game in the gym hall practising spreading into open space.
- **m22**: A learner slides a point smoothly along an unmarked 0 to 50 number line to estimate where 37 belongs.
- **m19**: A child combines coloured Cuisenaire rods side by side to build three different trains matching the length of the 10-rod.
- **m20**: A learner snaps battery, wire and bulb pieces onto a tabletop circuit board to light up a mini lamp.
- **m29**: A child sketches a real oak leaf from observation in a sketchbook using a graphite pencil.
- **m18**: A pupil places plastic UK coins (20p, 10p, 5p, 2p) onto a virtual checkout tray to make exactly 37p.
- **m12**: A pupil drags six recipe instruction cards into the exact step-by-step order needed to make a jam sandwich.
- **m39**: A child reads a short illustrated decodable story page aloud while an AI reading coach tracks each word.
- **m47**: A small group of pupils clap and stomp a call-and-response rhythm pattern across the classroom hall.
- **m23**: A pupil rotates a virtual compass bezel and protractor dial to set a three-quarter clockwise turn.
- **m54**: A pupil spins a 3D virtual globe and flies from their hometown down to the Equator and the North Pole.
- **m01**: A child flips over pairs of illustrated memory cards on a tablet to match each baby animal with its adult parent.
- **m15**: A pupil orders the twelve months of the year around a circular wheel starting from January.
- **m41**: A child has a five-turn spoken conversation with an AI park ranger asking questions about nocturnal owls and responding to follow-ups.
- **m33**: A learner chains forward, turn-right and repeat code blocks together to guide a Bee-Bot around a maze.
- **m31**: A child types a three-sentence diary entry about a school trip on a tablet keyboard and fixes missing full stops.
- **m02**: A learner hears a spoken colour word and taps the matching paint swatch from four circles shown on screen.
- **m46**: A child hops, balances on one foot, and freezes in a wide star shape while a pose camera tracks their stability.
- **m28**: A learner copies a pentagon by drawing straight strokes between pegs on a digital dot grid.
- **m38**: A learner echoes a short sung four-note solfa melody back into the tablet microphone.
- **m40**: A pupil recites a short Irish action rhyme aloud after hearing a native-speaker audio clip.
- **m13**: A learner lines up five numbered lily pads from smallest to largest so a frog can hop across the pond.
- **m11**: A child arranges five historical transport photographs from oldest (horse carriage) to newest (electric train) along a timeline.
- **m30**: A pupil traces sandpaper letters with two fingers to practise the anticlockwise stroke of lowercase 'a'.
- **m59**: With an adult in the kitchen, a child weighs 100g of oats, slices an apple into equal quarters, and makes a healthy snack.
- **m49**: Children hop forwards and backwards along a giant chalk number line on the playground to solve addition jumps.
- **m55**: Walking around the house with a tablet camera, a child hunts for real objects that are green or start with /b/.
- **m17**: A learner rearranges seven wooden tangram pieces on a mat to fill the silhouette of a sailing boat.
- **m42**: Two classmates take turns interviewing each other in character as Florence Nightingale and a hospital nurse.
- **m08**: At a desk, a learner places shells, pebbles and corks into 'sinks' and 'floats' trays after testing them.
- **m53**: Out in the woods with a magnifying glass and trail map, a child follows north-east markers to spot fungi and beetles.
- **m45**: A child chats turn-by-turn in Irish with an animated shopkeeper to order fruit and ask the price.
- **m10**: A child groups animal cards into three labelled Venn rings for herbivore, carnivore, and omnivore.
- **m26**: Using an Apple Pencil, a child traces dotted spiral loops and then writes the numeral 8 freehand on lined paper.
- **m24**: A child drags the minute hand of a geared analogue clock until it points to twenty past seven.
- **m58**: A learner plants runner bean seeds in compost pots, waters them with a watering can, and labels each pot with a wooden stick.
- **m60**: At a craft table, a pupil cuts folded card, attaches split-pin levers, and tests a pop-up birthday card.
- **m48**: A pupil acts out the sneaky tiptoe and big roar of a story giant using posture and facial expression on a floor stage.
