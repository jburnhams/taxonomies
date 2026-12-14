# Probe round: science-art-music-computing

Classify each item into **exactly one** of the 18 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `carnivore`
- **Definition**: A carnivore is an animal that eats only or mainly other animals.
- **Scope**: Includes sorting animals by what they eat in KS1 science. Excludes animals that eat plants (`herbivore`) or both (`omnivore`).
- **Near miss**: A bear, which eats berries as well as fish: an `omnivore`.

### `food-chain-role`
- **Definition**: A food chain role is a role that a living thing plays in a food chain.
- **Scope**: Includes the four roles named in primary science: producer (a plant that makes its own food), consumer (an animal that eats), predator (an animal that hunts others) and prey (an animal that is hunted); an animal can be both predator and prey. Excludes what an animal eats (`carnivore`, `herbivore`, `omnivore`).
- **Near miss**: A rabbit as a `herbivore`: what it eats, not its place in a chain.

### `programmable-toy`
- **Definition**: A programmable toy is a toy or on-screen character that carries out a short sequence of commands that a learner enters.
- **Scope**: Includes floor robots and on-screen turtles used to teach algorithms and sequencing in KS1 computing. Excludes general-purpose programming on a computer.
- **Near miss**: A remote-control car: it obeys each press at once, with no stored sequence.

### `equator`
- **Definition**: The equator is an imaginary line round the middle of the Earth, the same distance from the North and South Poles.
- **Scope**: Includes locating hot areas of the world in relation to the equator and the poles (KS1 geography). Excludes the poles themselves and lines of longitude.
- **Near miss**: The Arctic Circle: a line near the North Pole, not the equator.

### `branching`
- **Definition**: Branching is a part of a set of instructions where what happens next depends on a condition.
- **Scope**: Includes if and if-else in block and text programs, and decision points in an algorithm drawn as a flowchart (the National Curriculum's "selection"). Excludes running steps again (`loop`).
- **Near miss**: repeat 3 [jump]: runs again with no choice, so a `loop`.

### `vertebrate`
- **Definition**: A vertebrate is an animal that has a backbone.
- **Scope**: Includes the five groups named in KS1 (fish, amphibians, reptiles, birds, mammals). Excludes animals with no backbone (invertebrates, such as insects and worms).
- **Near miss**: A snail: no backbone, so an invertebrate.

### `omnivore`
- **Definition**: An omnivore is an animal that eats both plants and other animals.
- **Scope**: Includes sorting animals by diet in KS1 science, and people as omnivores. Excludes animals that eat only animals (`carnivore`) or only plants (`herbivore`).
- **Near miss**: A cow: plants only, so a `herbivore`.

### `loop`
- **Definition**: A loop is a part of a set of instructions that runs again, a stated number of times or until something happens.
- **Scope**: Includes repeat blocks and repeat commands for programmable toys and on-screen sprites (the National Curriculum's "repetition"). Excludes a choice of what to do next (`branching`) and spaced repetition in practice (`spaced-practice`).
- **Near miss**: Revisiting a skill after a week: `spaced-practice`, not a loop.

### `secondary-colour`
- **Definition**: A secondary colour is a colour made by mixing two primary colours.
- **Scope**: Includes orange, green and purple in primary art. Excludes the colours they are mixed from (`primary-colour`).
- **Near miss**: Red: cannot be mixed, so a `primary-colour`.

### `deciduous`
- **Definition**: Deciduous is a property of a tree or shrub that loses all its leaves for part of the year.
- **Scope**: Includes identifying common deciduous trees in KS1 science. Excludes trees that keep leaves all year (`evergreen`).
- **Near miss**: A holly, green all winter: `evergreen`.

### `evergreen`
- **Definition**: Evergreen is a property of a tree or shrub that keeps green leaves all year.
- **Scope**: Includes identifying common evergreen trees in KS1 science. Excludes trees that lose all their leaves (`deciduous`).
- **Near miss**: A beech, bare in winter: `deciduous`.

### `ocean`
- **Definition**: An ocean is a body of salt water, one of the five largest on the Earth.
- **Scope**: Includes naming and locating the five oceans (KS1 geography). Excludes land masses (`continent`) and smaller seas (the North Sea).
- **Near miss**: The Mediterranean: a sea, not one of the five oceans.

### `dynamics`
- **Definition**: Dynamics is a musical element that is how loud or quiet music is, and how that changes.
- **Scope**: Includes loud and quiet, getting louder and quieter (crescendo, diminuendo), and their marks (f, p). Excludes how high or low a sound is (`pitch`) and how fast music goes (tempo).
- **Near miss**: A tune moving from low notes to high: that is `pitch`.

### `continent`
- **Definition**: A continent is a large land mass of the Earth, one of the seven that geography names.
- **Scope**: Includes naming and locating the seven continents (KS1 geography). Excludes the large bodies of water between them (`ocean`) and countries.
- **Near miss**: France: a country in the continent of Europe.

### `pulse`
- **Definition**: A pulse is a musical element that is the steady beat underneath music, which listeners tap, clap or step along to.
- **Scope**: Includes finding and keeping a steady beat while listening, moving, singing or playing. Excludes the pattern of long and short sounds over it (rhythm) and how fast it goes (tempo). Not the heartbeat felt at the wrist in science and PE.
- **Near miss**: Clapping the words "Twin-kle twin-kle": the rhythm of the words, not the pulse under them.

### `primary-colour`
- **Definition**: A primary colour is a colour that cannot be made by mixing other paint colours and that mixes to make others.
- **Scope**: Includes red, yellow and blue in primary art (paint mixing). Excludes colours made by mixing two primaries (`secondary-colour`) and the red, green and blue of light.
- **Near miss**: Green: made from blue and yellow, so a `secondary-colour`.

### `pitch`
- **Definition**: Pitch is a musical element that is how high or low a sound is.
- **Scope**: Includes hearing and showing high and low sounds, and higher and lower, by voice, movement or tuned instruments. Excludes how loud a sound is (`dynamics`). Not a playing area in PE (a football pitch).
- **Near miss**: A drum played louder: that is `dynamics`, not a change of pitch.

### `herbivore`
- **Definition**: A herbivore is an animal that eats only plants.
- **Scope**: Includes sorting animals by diet in KS1 science. Excludes animals that eat other animals (`carnivore`) or both (`omnivore`).
- **Near miss**: A hedgehog, which eats mostly insects: a `carnivore` in KS1 sorting, not a herbivore.

## Items

sci038: Which large area of land lies between the Atlantic and the Indian?
sci005: Name a farmyard animal that lives on grass, hay and leaves alone.
sci040: Which three paint pots do you need before you can mix every other colour?
sci036: Which water would a ship cross to sail from Britain to America?
sci021: Pine, fir and yew: what do their leaves do in winter that the horse chestnut's do not?
sci004: The owl swoops down on the mouse; label which creature is being hunted.
sci029: Point to the dotted line on the map that circles close to the North Pole.
sci020: Find a tree in the school grounds that still has green needles in midwinter.
sci066: Press the arrows on the bee-shaped robot to plan a route to the hive, then press go.
sci022: The beech hedge looks dead in February; explain what has happened to it.
sci041: Mix blue and yellow on your palette and name the colour you get.
sci031: Colour in Africa, Asia and the other big areas of land on the blank world map.
sci014: Under the log we found a snail and a woodlouse; do they have a skeleton inside?
sci052: Play the drum softly, then strongly, as the conductor raises a hand.
sci017: Photograph the playground oak each season and describe how its branches change.
sci037: Shade the Mediterranean in blue on your map of southern Europe.
sci059: Rewrite forward, forward, forward, forward so the robot uses one command four times.
sci034: Label the Pacific and the Atlantic in the gaps between the land.
sci030: Find the icy places at the very top and bottom of the globe.
sci053: Mark out the football area on the field with cones before the match.
sci049: After running, find the throb in your wrist and count it for a minute.
sci048: Clap the syllables of each child's name: Ja-mal, O-li-vi-a.
sci062: Draw a flowchart with a diamond asking 'Is it raining?' and two paths out.
sci056: Sing the scale climbing from your lowest note up to your highest.
sci050: Stretch up tall when the glockenspiel note goes up and crouch when it drops.
sci018: Why is the holly bush by the gate still green in January?
sci054: Sing the lullaby in a whisper, then the chorus as boldly as you can.
sci055: What do the letters f and p under the stave tell you to do?
sci015: Sort the shark, the eagle and the crocodile by what they hunt and eat.
sci009: Which animals belong in the overlap of the plant-eaters and meat-eaters Venn diagram?
sci003: Put the brown bear in the right hoop: it catches salmon but also gobbles berries.
sci001: Find three animals in the picture that would only ever eat meat and circle them.
sci019: Which two paints would you mix for the orange leaves of an autumn tree?
sci043: Paint a colour wheel, filling each gap between two paint pots with what they make together.
sci024: In seaweed, limpet, crab, gull, which living thing hunts and is also hunted?
sci010: The cow chews grass all day long; which diet hoop does it go in?
sci051: Which is the higher sound, the bird's whistle or the cow's moo?
sci060: Return to the tricky spellings next Friday to check they have stuck.
sci042: Blend two of the starting paints to make orange, then purple.
sci039: Try to mix yellow from the other paints in your tray. What happens?
sci025: Explain why every chain you draw must begin with a green plant.
sci028: On the globe, trace the line halfway between top and bottom where the hottest countries lie.
sci058: Make the sprite walk round a square using as few blocks as possible.
sci035: Name the five biggest stretches of salty water and find each one on the globe.
sci016: On the autumn walk, collect fallen leaves from trees that will stand bare by December.
sci023: Mix yellow with blue to paint the fir tree in your winter picture.
sci013: Frog, salmon, robin, lizard, dog: what one body feature do all of these share?
sci044: Can you make red by mixing any two paints in your tray?
sci064: Make the character jump three times using a single block.
sci069: Write a Python program on the laptop that adds two numbers together.
sci027: Is a lion a meat-eater or a plant-eater? Tick the right box.
sci057: Play the piece a little faster each time we go round.
sci006: Draw a dinner for a rabbit that contains nothing from another creature.
sci032: On which huge frozen land at the bottom of the world would you find no cities?
sci068: Steer the remote-control car round the cones in the hall.
sci026: The rabbit nibbles dandelions and clover; sort it by what it eats.
sci046: March on the spot to the music and keep your feet in time all the way through.
sci033: Mark France and Spain on your map of Europe.
sci047: Tap your knees evenly while the class sings, never rushing or dragging.
sci002: Why does the lion never graze on the grass alongside the zebras?
sci067: Predict where the turtle will finish after the commands you typed, then run them.
sci007: Hedgehogs snuffle for beetles and slugs in the garden; put them in the right diet group.
sci065: Press the forward arrow on the handset and the car rolls straight away.
sci008: Look at your lunchbox: does it show that people eat meat as well as vegetables?
sci063: Program the sprite to say 'Ouch!' only when it bumps the red wall.
sci061: If the cat touches the edge, turn round; otherwise keep walking.
sci012: Feel gently along your partner's spine, then list other creatures with bones like that down their back.
sci011: A fox catches a rabbit but nothing chases the fox; what part does the fox play?
sci045: Add a drop of white to the green to make it paler.
