# Probe round: science-art-music-computing

Classify each item into **exactly one** of the 18 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `secondary-colour`
- **Definition**: A secondary colour is a colour made by mixing two primary colours.
- **Scope**: Includes orange, green and purple in primary art. Excludes the colours they are mixed from (`primary-colour`).
- **Near miss**: Red: cannot be mixed, so a `primary-colour`.

### `dynamics`
- **Definition**: Dynamics is a musical element that is how loud or quiet music is, and how that changes.
- **Scope**: Includes loud and quiet, getting louder and quieter (crescendo, diminuendo), and their marks (f, p). Excludes how high or low a sound is (`pitch`) and how fast music goes (tempo).
- **Near miss**: A tune moving from low notes to high: that is `pitch`.

### `equator`
- **Definition**: The equator is an imaginary line round the middle of the Earth, the same distance from the North and South Poles.
- **Scope**: Includes locating hot areas of the world in relation to the equator and the poles (KS1 geography). Excludes the poles themselves and lines of longitude.
- **Near miss**: The Arctic Circle: a line near the North Pole, not the equator.

### `programmable-toy`
- **Definition**: A programmable toy is a toy or on-screen character that carries out a short sequence of commands that a learner enters.
- **Scope**: Includes floor robots and on-screen turtles used to teach algorithms and sequencing in KS1 computing. Excludes general-purpose programming on a computer.
- **Near miss**: A remote-control car: it obeys each press at once, with no stored sequence.

### `ocean`
- **Definition**: An ocean is a body of salt water, one of the five largest on the Earth.
- **Scope**: Includes naming and locating the five oceans (KS1 geography). Excludes land masses (`continent`) and smaller seas (the North Sea).
- **Near miss**: The Mediterranean: a sea, not one of the five oceans.

### `branching`
- **Definition**: Branching is a part of a set of instructions where what happens next depends on a condition.
- **Scope**: Includes if and if-else in block and text programs, and decision points in an algorithm drawn as a flowchart (the National Curriculum's "selection"). Excludes running steps again (`loop`).
- **Near miss**: repeat 3 [jump]: runs again with no choice, so a `loop`.

### `vertebrate`
- **Definition**: A vertebrate is an animal that has a backbone.
- **Scope**: Includes the five groups named in KS1 (fish, amphibians, reptiles, birds, mammals). Excludes animals with no backbone (invertebrates, such as insects and worms).
- **Near miss**: A snail: no backbone, so an invertebrate.

### `pulse`
- **Definition**: A pulse is a musical element that is the steady beat underneath music, which listeners tap, clap or step along to.
- **Scope**: Includes finding and keeping a steady beat while listening, moving, singing or playing. Excludes the pattern of long and short sounds over it (rhythm) and how fast it goes (tempo). Not the heartbeat felt at the wrist in science and PE.
- **Near miss**: Clapping the words "Twin-kle twin-kle": the rhythm of the words, not the pulse under them.

### `loop`
- **Definition**: A loop is a part of a set of instructions that runs again, a stated number of times or until something happens.
- **Scope**: Includes repeat blocks and repeat commands for programmable toys and on-screen sprites (the National Curriculum's "repetition"). Excludes a choice of what to do next (`branching`) and spaced repetition in practice (`spaced-practice`).
- **Near miss**: Revisiting a skill after a week: `spaced-practice`, not a loop.

### `herbivore`
- **Definition**: A herbivore is an animal that eats only plants.
- **Scope**: Includes sorting animals by diet in KS1 science. Excludes animals that eat other animals (`carnivore`) or both (`omnivore`).
- **Near miss**: A hedgehog, which eats mostly insects: a `carnivore` in KS1 sorting, not a herbivore.

### `deciduous`
- **Definition**: Deciduous is a property of a tree or shrub that loses all its leaves for part of the year.
- **Scope**: Includes identifying common deciduous trees in KS1 science. Excludes trees that keep leaves all year (`evergreen`).
- **Near miss**: A holly, green all winter: `evergreen`.

### `continent`
- **Definition**: A continent is a large land mass of the Earth, one of the seven that geography names.
- **Scope**: Includes naming and locating the seven continents (KS1 geography). Excludes the large bodies of water between them (`ocean`) and countries.
- **Near miss**: France: a country in the continent of Europe.

### `evergreen`
- **Definition**: Evergreen is a property of a tree or shrub that keeps green leaves all year.
- **Scope**: Includes identifying common evergreen trees in KS1 science. Excludes trees that lose all their leaves (`deciduous`).
- **Near miss**: A beech, bare in winter: `deciduous`.

### `primary-colour`
- **Definition**: A primary colour is a colour that cannot be made by mixing other paint colours and that mixes to make others.
- **Scope**: Includes red, yellow and blue in primary art (paint mixing). Excludes colours made by mixing two primaries (`secondary-colour`) and the red, green and blue of light.
- **Near miss**: Green: made from blue and yellow, so a `secondary-colour`.

### `omnivore`
- **Definition**: An omnivore is an animal that eats both plants and other animals.
- **Scope**: Includes sorting animals by diet in KS1 science, and people as omnivores. Excludes animals that eat only animals (`carnivore`) or only plants (`herbivore`).
- **Near miss**: A cow: plants only, so a `herbivore`.

### `food-chain-role`
- **Definition**: A food chain role is a role that a living thing plays in a food chain.
- **Scope**: Includes the four roles named in primary science: producer (a plant that makes its own food), consumer (an animal that eats), predator (an animal that hunts others) and prey (an animal that is hunted); an animal can be both predator and prey. Excludes what an animal eats (`carnivore`, `herbivore`, `omnivore`).
- **Near miss**: A rabbit as a `herbivore`: what it eats, not its place in a chain.

### `pitch`
- **Definition**: Pitch is a musical element that is how high or low a sound is.
- **Scope**: Includes hearing and showing high and low sounds, and higher and lower, by voice, movement or tuned instruments. Excludes how loud a sound is (`dynamics`). Not a playing area in PE (a football pitch).
- **Near miss**: A drum played louder: that is `dynamics`, not a change of pitch.

### `carnivore`
- **Definition**: A carnivore is an animal that eats only or mainly other animals.
- **Scope**: Includes sorting animals by what they eat in KS1 science. Excludes animals that eat plants (`herbivore`) or both (`omnivore`).
- **Near miss**: A bear, which eats berries as well as fish: an `omnivore`.

## Items

sci022: Pupils will identify familiar conifers and shrubs, such as Scots pine and box, that retain live foliage throughout every season without ever going bare.
sci009: Tick every entry on the chart, such as chimpanzees, crows and humans, whose usual menu combines vegetation with meat, fish or grubs.
sci010: Use the school dinner menu of roast chicken, carrots and peas to help Year 1 pupils realise that human beings eat animal foods alongside crops.
sci018: Horse chestnut and sycamore trees turn golden in autumn and stand completely leafless through the frosty months. What scientific word describes trees that shed their foliage each year?
sci046: Maya cheered when her blue and yellow brush strokes turned into bright green, discovering one of the three blended shades you can manufacture from basic paints.
sci059: Instead of snapping twelve separate jump blocks together for the dancing cat, show the class how one counter block makes the same action run over and over.
sci052: Year 2 pupils will control their singing voices to match rising and falling melodies, distinguishing squeaky high notes from deep, low ones.
sci030: KS1 geography pupils will locate the warmest regions of the planet by spotting how close they sit to the invisible band circling Earth's waist.
sci061: Draw a diamond question box in your morning-routine flowchart that sends the reader to grab an umbrella when it is raining, or sunglasses when it is sunny.
sci040: Give each table pots of yellow, blue and red poster paint only, explaining that no blend of other hues can produce these three foundational pigments.
sci011: A robin pecks at mealworms in the morning and blackberries in the afternoon; how would you label an animal with that kind of mixed diet?
sci001: Circle the creatures on your sheet, such as lions, owls and sharks, whose diet consists solely of meat or insects.
sci029: Run your finger around the globe's central belt, midway between the northernmost and southernmost icy tips, and name two hot countries that lie along it.
sci006: Pupils should be able to group familiar wildlife, including sheep, caterpillars and tortoises, according to a strictly plant-based diet.
sci017: Take the class back to the playground oak and silver birch in November so they can sketch the bare branches after every leaf has dropped for winter.
sci031: Stretch an elastic band around the widest centre of an orange to model the imaginary ring dividing the northern and southern halves of our world equally.
sci036: Place sticky labels onto the globe for the Pacific, Atlantic, Indian, Southern and Arctic stretches of deep salt water.
sci004: Even though wild boars snap up lizards and grubs, their daily meals also rely heavily on roots, acorns and fallen fruit. Which diet group do they belong to?
sci002: Year 1 pupils will identify wild animals like crocodiles, eagles and seals that survive almost entirely on flesh, fish or spiders.
sci053: Let learners explore chime bars from largest to smallest so they can hear each tone stepping gradually upwards from a low rumble to a bright chime.
sci007: Remind the class before the farm visit that horses, guinea pigs and elephants never touch meat or worms, living solely on foliage, hay and roots.
sci015: Children were surprised to discover that snakes belong in the backboned category alongside salmon, toads and sparrows, because a snake's long skeleton is built around a flexible spine.
sci037: Year 2 pupils will identify the five enormous expanses of salty water covering most of the Earth's surface.
sci042: Why do we always need ready-made bottles of blue, yellow and red paint in the art cupboard instead of blending them from other shades?
sci027: Help pupils trace the feeding pathway from oak leaf to caterpillar to thrush to sparrowhawk, discussing how the thrush serves as both hunter and hunted in that sequence.
sci045: Year 1 art learners will experiment with wet brushes to produce the three intermediate tones formed whenever two original hues are stirred together.
sci056: Remind Year 1 drummers to watch for the quiet and loud picture cards so the whole percussion circle drops to a hush together on the final verse.
sci063: Ask the pupils to replace five identical forward-and-clap instructions with a single block that runs those two steps five times in a row without making any decisions.
sci025: Label the dandelion, aphid, ladybird and blue tit in your diagram as producer, consumer, predator or prey, remembering that one creature can hold more than one position.
sci024: Notice how the larch, despite having feathery needles like a pine, turns yellow in October and drops every single needle before winter arrives.
sci020: Walk past the school hedge in January to examine how yew and laurel keep a full coat of glossy green foliage right through the coldest months.
sci032: Ask older primary pupils to trace the imaginary vertical line running from pole to pole through Greenwich in London to see how time zones are measured.
sci023: Place a spruce branch beside an autumn photograph of the same tree so learners notice that its dark needles remain green in winter snow as well as summer sunshine.
sci047: Challenge Reception pupils to test whether blending green, purple and orange paints can ever recreate pure yellow, showing that yellow belongs to the unmixable starting trio.
sci026: Year 4 learners will describe how green plants act as producers making their own nourishment while animals act as consumers, hunters or hunted creatures within a feeding sequence.
sci016: Point out that crabs, beetles and jellyfish rely on hard shells or soft fluid-filled bodies instead of a bony spine, placing them in the spineless animal group.
sci028: Before building any feeding diagrams, Year 2 children sort deer, voles and caterpillars into a group solely because their meals consist exclusively of leaves, grass and bark.
sci064: Year 1 learners will predict and test the path taken by a small classroom floor bot or screen turtle after keying in a brief list of directional moves.
sci062: Model an if-else structure in block code so the class sees how the computer tests a true-or-false rule before choosing which pathway to follow.
sci066: Let Reception children steer the battery-powered radio-controlled truck around the cones using the handheld joystick, where every tilt instantly turns the wheels with no saved list of steps.
sci013: Learners will recognise that mammals, birds, reptiles, amphibians and fish all share an internal spine running along their bodies.
sci005: Giraffes munch acacia leaves and rabbits nibble grass and clover; what name do scientists give to creatures whose meals are made purely of greenery, fruit and seeds?
sci021: Collect a sprig of pine, holly or rosemary on your nature walk and explain why these woody plants stay leafy and green from January to December.
sci043: Ask the children to swirl equal dabs of red and yellow powder paint together on their palettes until a vivid orange appears, then name the type of hue they have just created.
sci008: Many young children assume garden moles nibble roots underground, yet their diet consists almost wholly of earthworms and beetle larvae. Which feeding group should pupils put them in?
sci039: Zoom into the map of Europe so learners can trace the smaller coastal waters of the Irish Sea and the Baltic Sea lying tucked between neighbouring nations.
sci019: Year 1 pupils will observe seasonal changes in local woodland by naming common broad-leaved trees that drop their entire canopy before winter and grow fresh buds in spring.
sci003: During our table sort, Sam moved the barn owl into the meat-only hoop once he remembered it swallows mice and voles rather than seeds.
sci065: Remember to clear the previous child's stored button presses on the Bee-Bot before the next pair enters their four-step route across the alphabet mat.
sci051: Listen as I strike two bars on the glockenspiel, then lift your hand towards the ceiling if the second note climbs higher or point to the floor if it drops lower.
sci038: Sing our geography rhyme to help the class recall all five immense saltwater basins, starting with the widest one between Asia and the Americas.
sci041: Paint the three inner sections of your wheel with the pure base shades, blue, red and yellow, that artists combine to build every other hue on the palette.
sci035: On the blank world map, challenge the class to locate Spain, Kenya and Japan as individual nations with their own capital cities and flags.
sci048: March on the spot like soldiers while the recording plays, matching every footstep to the regular, unchanging throb running beneath the melody.
sci033: Use your classroom atlas to colour in Africa, Asia, Europe, Antarctica, Oceania and both Americas, checking that you have found all seven giant landmasses.
sci050: Have the children tap out the exact syllable pattern of Humpty Dumpty on woodblocks, noticing where shorter and longer notes fit the spoken lyrics.
sci057: Shorten your Scratch script for drawing a square by wrapping the move and turn steps inside a block that executes them four times automatically.
sci060: In the maze game, add an if-else block so the sprite plays a cheer if it touches the star or bounces backwards if it touches a wall.
sci058: Pupils in Year 3 computing will streamline simple algorithms by grouping identical commands so the computer cycles through them continuously until a sprite touches the edge.
sci055: Follow the conductor's hands as we sing the storm chant, swelling from a tiny whisper into a roaring forte before fading gently away to piano.
sci014: Feel the row of hard bones down the centre of your own back, then sort the picture cards to keep only the creatures that possess that same skeletal column.
sci034: By the end of Key Stage 1, pupils should point to and name each of Earth's seven major stretches of land on a world wall map.
sci054: While playing a single C chime bar repeatedly, ask the class to move smoothly from a whisper-soft tap to a booming strike and back to a hush.
sci044: Blend pairs of starter paints on your tray to create purple, orange and green, then brush each newly mixed tint onto the outer ring of your chart.
sci049: Ask the class to pat their shoulders on every regular count throughout London Bridge so they hold the continuous musical throb even during silent bars.
sci012: Despite having enormous jaws that make them look like fierce hunters, hippopotamuses graze strictly on grasses and water plants. Which diet group do they fit into?
