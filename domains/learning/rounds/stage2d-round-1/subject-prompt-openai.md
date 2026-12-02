# Learning taxonomy stage 2d, round 1 (subject): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,subject,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `subject` — Which subject is it about?

- **`oral-language`** (oral language): Oral language is a subject that covers speaking, listening and vocabulary. Includes talk, listening comprehension, vocabulary and communication and language in the EYFS. Excludes reading words (`literacy`). Near miss: Listening to a word and tapping its picture: vocabulary, so `oral-language`, though Flashtap files it under words. Teaching science's own words (force, attract): `science`, because a subject's own vocabulary is that subject, not a second one.
- **`maths`** (maths): Maths is a subject that covers number, measures, shape and data. Includes early number, counting, facts, place value, the operations, geometry and statistics. An item that names maths takes this value, even when its result may hold for other subjects; one that names no subject is `cross-subject`. Near miss: Interleaved maths homework: the result is reported for maths, so `maths`; a review of interleaving across subjects is `cross-subject`.
- **`computing`** (computing): Computing is a subject value for items about computer science, algorithms, programming, information technology and digital literacy. Covers algorithms, creating and debugging programs, logical prediction of program behaviour, creating and organising digital content, recognising everyday uses of IT and online safety. Excludes cross-curricular digital literacy inside another subject (`digital-ai-literacy` applied theme) and physical making (`design-technology`). Near miss: Using an adaptive maths tablet app to practise number bonds: the subject being learned is `maths`, not `computing`.
- **`design-technology`** (design technology): Design technology is a subject value for items about designing, making and evaluating purposeful functional products, structures, mechanisms and food preparation. Covers iterative design criteria, selecting tools and materials to make functional prototypes, evaluating against criteria, building stronger/stiffer structures, exploring mechanisms (levers, sliders, wheels, axles) and cooking and nutrition. Excludes expressive visual artwork (`art`) and software programming (`computing`). Near miss: Painting a still-life bowl of fruit to study colour and texture: visual expression belongs to `art`, not `design-technology`.
- **`cross-subject`** (cross-subject): Cross-subject is a subject value used when an item names no subject or holds for several. Includes learning-science results, learner models, privacy rules and engagement findings not tied to a subject. Not a catch-all: an item that names one subject takes that value. Near miss: A spacing study on maths facts: it names maths, so `maths`. A framework with a numeracy guide and a literacy guide names two subjects, so `cross-subject`, even when one is named first.
- **`geography`** (geography): Geography is a subject value for items about places, locations, physical and human environments, maps and fieldwork. Covers locational knowledge (continents, oceans, countries, capitals), place comparisons, weather and climate zones, physical and human landscape vocabulary, compass directions, maps, keys and geographical fieldwork. Excludes causal Earth-and-Sun physics (`science`) and past-time chronology (`history`). Near miss: Investigating why day length changes across the four seasons: a natural-science phenomenon (`science`), whereas comparing hot and cold regions near the Equator and Poles is `geography`.
- **`physical-education`** (physical education): Physical education is a subject value for items about physical movement skills, games, gymnastics, dance, athletics and physical fitness. Covers mastering fundamental movement skills (running, jumping, throwing, catching, balance, agility, coordination), participating in team games with simple tactics and performing dances using simple movement patterns. Excludes biological study of human organs or hygiene (`science`). Near miss: Naming parts of the human body and explaining why exercise keeps the heart healthy: biological knowledge belongs to `science`, not `physical-education`.
- **`literacy`** (literacy): Literacy is a subject that covers reading and writing. Includes phonological awareness, phonics, word reading, fluency, comprehension, spelling, handwriting and composition. Excludes talk and vocabulary before reading (`oral-language`). Near miss: Vocabulary taught through shared reading: about words heard, so `oral-language`.
- **`music`** (music): Music is a subject value for items about singing, playing instruments, listening, composing and musical elements. Covers expressive singing, playing tuned and untuned instruments, listening with concentration to live and recorded music, and experimenting with pitch, duration, dynamics, tempo, timbre, texture and structure. Excludes the physics of sound waves (`science`) and dance movement (`physical-education`). Near miss: Investigating how vibrating strings produce sound waves: that is `science`, not `music`.
- **`art`** (art): Art is a subject value for items about visual drawing, painting, sculpture, craft and studying artists and designers. Covers using materials creatively to design and make visual works, developing techniques in colour, pattern, texture, line, shape, form and space, and learning about the work of artists, craft makers and designers. Excludes functional engineered products and mechanisms (`design-technology`). Near miss: Designing and building a wheeled vehicle with an axle to carry a load: functional engineering belongs to `design-technology`, not `art`.
- **`history`** (history): History is a subject value for items about the past, chronology, historical enquiry, continuity and change, and significant people or events. Covers chronological awareness, changes within and beyond living memory, significant national and global events, significant historical individuals, local heritage and using stories and sources to understand how the past is represented. Excludes spatial place studies (`geography`) and fictional storytelling (`literacy`). Near miss: Reading a fictional story set in a castle to practise inference: that is reading comprehension (`literacy`), not `history`.
- **`science`** (science): Science is a subject that covers the natural world and how it is studied. Includes KS1–KS2 biology, chemistry, physics and working scientifically, and understanding the natural world in the EYFS. Excludes maths, literacy and the foundation subjects (`computing`, `geography`, `history`, `music`, `art`, `design-technology`, `physical-education`). Near miss: Sorting animals by kind in a game: `science` content practised through a sort mechanic.

## Items (50 items)

- **s01**: Comparing two fractions with the same denominator using a bar model to decide which share is larger.
- **s02**: Using a rekenrek to partition 14 into 10 and 4 before subtracting 6.
- **s03**: Counting backwards in steps of 5 from 50 on a bead string to find missing multiples.
- **s04**: Blending the split digraph a-e to decode unfamiliar words such as 'spade' and 'flame'.
- **s05**: Proofreading a short recount to replace missing full stops and capital letters for proper nouns.
- **s06**: Adding the suffix -ful to root words like 'care' and 'help' to spell adjectives accurately.
- **s07**: Retelling a picture book aloud in complete sentences using time connectives during small-group talk.
- **s08**: Playing a barrier game where one pupil describes a hidden picture so a partner can draw it from spoken clues.
- **s09**: Expanding receptive vocabulary by discussing the difference between 'whisper', 'mutter' and 'murmur' in circle time.
- **s10**: Observing which household powders dissolve in warm water and recording results in a simple table.
- **s11**: Testing whether a magnet attracts a paperclip through a sheet of cardboard or a plastic ruler.
- **s12**: Comparing the roots, stems and leaves of two weeds dug up from the school flowerbed.
- **s13**: Tracing a sequence of four arrow commands to predict which square a programmable floor robot will land on.
- **s14**: Finding and fixing a wrong turn command in a block-based maze sequence so the sprite reaches the goal.
- **s15**: Deciding which personal details should never be typed into an unfamiliar website and who to tell if a pop-up feels unsafe.
- **s16**: Locating the Amazon rainforest and the Sahara desert on a globe in relation to the Equator.
- **s17**: Drawing a bird's-eye sketch map of the local park with a three-symbol key for ponds, paths and benches.
- **s18**: Comparing rainfall and housing styles between a coastal village in Cornwall and a rural settlement in Kenya.
- **s19**: Sequencing four photographs of household telephones from 1950 to today on a simple timeline.
- **s20**: Examining old school logbooks and local census entries to discover what the high street looked like a hundred years ago.
- **s21**: Comparing the achievements of Amelia Earhart and Bessie Coleman using two short biographical accounts.
- **s22**: Clapping a steady four-beat pulse while a partner improvises a short rhythmic ostinato on woodblocks.
- **s23**: Listening to an orchestral piece to identify when the tempo speeds up and when the dynamics shift from quiet to loud.
- **s24**: Singing a two-part call-and-response folk song in pitch with clear phrasing.
- **s25**: Mixing primary tempera paints to create tints and shades of green for a woodland collage.
- **s26**: Rolling, pinching and scoring air-dry clay to sculpt a textured pinch pot inspired by ceramicists.
- **s27**: Observing cross-hatching and stippling in ink illustrations before trying charcoal shading in a sketchbook.
- **s28**: Building a freestanding cardboard bridge and testing how many wooden blocks it holds before reinforcing the folds.
- **s29**: Attaching a split-pin pivot to stiff card to make a moving-arm greetings card mechanism.
- **s30**: Peeling, grating and combining seasonal vegetables safely with a bridge-hold knife grip to prepare a salad.
- **s31**: Practising underarm throwing and two-handed catching with a partner while stepping into space.
- **s32**: Linking a curled balance, a stretched jump and a controlled roll into a short floor gymnastics sequence.
- **s33**: Moving to a steady beat in a three-step folk dance pattern with changes of direction and level.
- **s34**: Scheduling spaced retrieval reviews at 1, 3 and 7 days to slow forgetting across any school topic.
- **s35**: Designing a child-safe session timer and parent-controlled progress report for an educational tablet app.
- **s36**: Measuring how interleaved practice across maths and spelling affects delayed retention after two weeks.
- **s37**: Sorting a folder of class photographs into named subfolders and renaming each image file clearly.
- **s38**: Explaining how a supermarket checkout barcode scanner looks up item prices in a digital database.
- **s39**: Using a simple four-point compass outdoors to record which direction the school gate faces from the playground.
- **s40**: Sorting postcard photos of harbours, valleys, offices and cliffs into natural landscape and built features.
- **s41**: Interviewing a grandparent about how children travelled to school and bought groceries in the 1960s.
- **s42**: Comparing two museum picture reconstructions of a Tudor street to notice what details differ between them.
- **s43**: Tapping a pentatonic glockenspiel pattern to create a four-bar accompaniment for a class chant.
- **s44**: Distinguishing high and low pitches played on a recorder and showing the contour with hand heights.
- **s45**: Printing repeating leaf patterns onto fabric squares using foam rollers and block-printing ink.
- **s46**: Drawing observational pencil studies of seashells focusing on curved line, proportion and surface texture.
- **s47**: Joining wooden dowels with card wheels and straws to make a rolling chassis that travels straight down a ramp.
- **s48**: Evaluating two prototype lunchbox lids to decide which clasp opens easily while keeping food sealed.
- **s49**: Dodging defenders in a small-sided tag game by changing speed and direction into open space.
- **s50**: Holding a controlled three-point balance on a mat for five seconds before transitioning smoothly into a roll.
