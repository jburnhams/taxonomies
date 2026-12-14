# Probe round: reading-and-words

Classify each item into **exactly one** of the 16 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `pre-writing`
- **Definition**: Pre-writing is a hand skill area that covers the control that comes before forming letters.
- **Scope**: Includes lines, curves, loops and patterns made with a pencil or finger, and holding a pencil well. Excludes forming the letters themselves (`letter-formation`).
- **Near miss**: Writing a c from the right starting point: `letter-formation`.

### `alliteration`
- **Definition**: Alliteration is a run of words that begin with the same phoneme.
- **Scope**: Includes hearing and picking out words that start alike and making alliterative strings, as phonological awareness. Excludes words that end alike (`rhyme`) and naming the first sound of one word (`sound-position`).
- **Near miss**: *cat*, *hat*: alike at the end, so `rhyme`.

### `contraction`
- **Definition**: A contraction is a shortened form of a word or words with an apostrophe where letters are left out.
- **Scope**: Includes the KS1 contractions (don't, can't, it's, I'll). Excludes the apostrophe for possession and two whole words joined (`compound-word`).
- **Near miss**: *the dog's bone*: an apostrophe for possession, not missing letters.

### `letter-formation`
- **Definition**: Letter formation is a handwriting skill area that covers writing each letter with the right strokes, starting point and direction.
- **Scope**: Includes lower-case and capital letters and the letter families that share a movement (c, a, d, g). Excludes the hand control before letters (`pre-writing`) and joining letters.
- **Near miss**: Drawing loops and zigzags: `pre-writing`.

### `affix`
- **Definition**: An affix is a word part that is added to a root word to change its meaning or use.
- **Scope**: Includes prefixes (un-) and suffixes (-ing, -ed, -ly, -ful) at KS1 and KS2, read and spelled as units. The wider system of word parts is `morphology`. Excludes a whole word joined to another (`compound-word`).
- **Near miss**: *foot* in *football*: a whole word, so `compound-word`.

### `print-concepts`
- **Definition**: Print concepts is a body of knowledge of how print works that a learner needs before reading words.
- **Scope**: Includes reading left to right and top to bottom, turning pages, that spoken words are written as letters, that spaces separate words, and the difference between a letter and a word. Excludes reading the words themselves (`decoding`).
- **Near miss**: Sounding out *dog* from its letters: `decoding`, which print concepts come before.

### `blending`
- **Definition**: Blending is a phonics process that joins separate phonemes into a word from left to right.
- **Scope**: Includes oral blending (spoken sounds alone, c-a-t to *cat*) and blending sounds read from taught graphemes. Excludes splitting a word into its sounds (`segmenting`) and changing a sound in it (`phoneme-manipulation`).
- **Near miss**: Saying c-a-t on hearing *cat*: the reverse process, `segmenting`.

### `high-frequency-word`
- **Definition**: A high-frequency word is a word that makes up a large share of what children read and write.
- **Scope**: Includes the common words that phonics programmes list (the, and, was, said), some decodable and some `exception-word`. Excludes a word marked only for its unusual spelling (`exception-word`).
- **Near miss**: *island*: an unusual spelling, rare in early reading, so an `exception-word` and not high-frequency.

### `homophone`
- **Definition**: A homophone is a word that sounds like another word but is spelled differently and means something else.
- **Scope**: Includes the pairs the curriculum names for spelling (there, their, they're; to, too, two). Excludes words of reverse meaning (`antonym`).
- **Near miss**: *hot* and *cold*: reverse in meaning, not alike in sound (`antonym`).

### `compound-word`
- **Definition**: A compound word is a word made by joining two whole words.
- **Scope**: Includes reading and spelling a compound word by its two parts, and making new ones. Excludes a root word with a prefix or suffix (`affix`) and two words shortened with an apostrophe (`contraction`).
- **Near miss**: *unhappy*: a root word with a prefix (`affix`), not two whole words.

### `rhyme`
- **Definition**: A rhyme is a pair of words whose ends sound the same from the last vowel sound on.
- **Scope**: Includes hearing whether two words rhyme, then picking out and making rhymes, as phonological awareness before phonics. Words that rhyme share a `rime`. Excludes words that begin alike (`alliteration`).
- **Near miss**: *big* and *ball*: alike at the start, so `alliteration`.

### `segmenting`
- **Definition**: Segmenting is a phonics process that splits a spoken word into its separate phonemes, in order.
- **Scope**: Includes oral segmenting and segmenting to spell, writing a grapheme for each phoneme. Excludes joining sounds into a word (`blending`), changing a sound (`phoneme-manipulation`) and splitting a word into syllables (`syllable`).
- **Near miss**: Clapping *rab-bit*: splitting into syllables, not phonemes.

### `exception-word`
- **Definition**: An exception word is a word whose spelling the usual grapheme-phoneme correspondences taught so far do not predict.
- **Scope**: Includes the National Curriculum's common exception words and the tricky words of phonics programmes, learned by noting the unusual part. A word can stop being one when its grapheme is taught. Excludes a word that is only common (`high-frequency-word`).
- **Near miss**: *and*: very common but fully decodable, so a `high-frequency-word`, not an exception word.

### `antonym`
- **Definition**: An antonym is a word whose meaning is the reverse of another word's.
- **Scope**: Includes pairs taught in early vocabulary and spelling (hot and cold, up and down), including those made with a prefix (*happy*, *unhappy*). Excludes words that sound alike (`homophone`).
- **Near miss**: *there* and *their*: alike in sound, not reverse in meaning (`homophone`).

### `decoding`
- **Definition**: Decoding is a reading process that turns an unfamiliar written word's graphemes into phonemes and blends them into the word.
- **Scope**: Includes reading words made of taught graphemes without guessing from pictures or context. Excludes the joining step alone, which can be done with spoken sounds (`blending`), and recognising a word on sight.
- **Near miss**: Joining /sh/ /o/ /p/ heard aloud: oral `blending`, with no print.

### `alphabetical-order`
- **Definition**: Alphabetical order is a fixed order of the letters of the alphabet, used to find a letter or sort words.
- **Scope**: Includes saying the alphabet in order, finding the letter before or after another, and sorting words by first and then later letters, as in a dictionary. Excludes the order phonics teaches letters in (`phonics-phase`).
- **Near miss**: Letters and Sounds' Phase 2 order (s, a, t, p): a teaching order, not alphabetical order.

## Items

rea021: Using a big storybook on the easel, Miss Green asks a child to point to a single letter, frame a whole word with two fingers, and notice the blank gaps separating words.
rea039: Insert an apostrophe and an 's' to show who owns each item in phrases like 'Maya's rucksack' and 'the rabbit's hutch'.
rea002: Pupils can listen to four isolated spoken phonemes and merge them in sequence into a single recognisable word.
rea031: Pair up picture cards whose spoken endings chime alike from their last vowel onwards, setting 'coat' beside 'goat' and 'star' beside 'car'.
rea033: While marking Year 2 diaries, Mr Evans spots 'I can sea the boats' and prompts the class to compare two identically sounded words so the meaning fits the spelling.
rea049: To liven up a Year 2 story opening, Mrs Morris challenges the table to replace 'cheerful', 'bright' and 'smooth' with words of contrary meaning.
rea013: Key Stage 1 learners tackle words such as 'friend', 'school' and 'once' by pinpointing the unexpected letter patterns that depart from their current phonics knowledge.
rea040: Learners read and spell bound word parts such as 're-', 'dis-', '-ment' and '-less' attached to base words, explaining how each addition shifts meaning or grammatical role.
rea011: Look at the unfamiliar invented words on this card — 'thrimp', 'splog' and 'quain' — convert each printed grapheme into its spoken sound, and read every word aloud.
rea030: Invent a funny three-word café special — like 'silly sizzling sausages' — where every word launches with the same opening sound.
rea050: What single word carries the exact reverse sense of 'shallow' when describing how far down the far end of the swimming pool goes?
rea014: Mr Patel writes 'said' on the interactive whiteboard and asks the class to ring the 'ai' in red because those two letters behave unexpectedly for their current phonics stage.
rea051: Compare 'blue' and 'blew' in these two sentences, noticing that both are spoken identically despite having unrelated spellings and meanings.
rea028: Children build playful phrases in which every word opens with the same initial speech sound, strengthening their ear for spoken language ahead of phonics.
rea006: Before spelling 'chest' in their notebooks, Year 1 pupils slide four counters into a phoneme frame, pronouncing one sound aloud for each counter.
rea032: Key Stage 1 and 2 pupils distinguish words that are pronounced identically yet carry different spellings and distinct meanings, selecting the right option in context.
rea058: Hold your crayon comfortably near the tip and glide smoothly along the dotted zigzags and curly snail trails without letting your line wobble.
rea009: Children read unfamiliar printed words built from taught letter-sound correspondences by converting each grapheme into its sound and merging them aloud rather than guessing from illustrations.
rea022: Without reading the story yet, show me with your finger where the print begins on this page and which direction your eyes travel along the sentence.
rea059: Year 1 pupils write every small and capital character cleanly by beginning at the right start position and following the taught stroke direction for each movement family.
rea001: During Reception carpet time, a puppet speaks in separate speech sounds — /b/ /r/ /u/ /sh/ — and the children run those spoken sounds smoothly together to guess the mystery object.
rea005: Learners hear a spoken one-syllable word, pull it apart into its separate speech sounds in sequence, and jot down one grapheme for each sound.
rea036: Year 2 writers shorten everyday word pairs such as 'we are' and 'did not' into a single form, inserting an apostrophe precisely where letters have been omitted.
rea003: Listen closely as I call out the individual sounds /p/ /l/ /a/ /n/ /t/, then push them together without pauses to say the whole word.
rea029: At the sound table, Reception pupils sort wooden toys so that 'pig', 'pan' and 'peg' sit together as a set of objects sharing one starting phoneme.
rea047: Attach '-ed' or '-ing' onto the end of 'jump' and 'help' so each base verb fits the tense of your sentence.
rea055: Introduce the next batch of graphemes to Reception in the phonics teaching sequence m, d, g, o, c, k so children can build simple CVC words straight away.
rea004: Hold up one finger for every individual speech sound you hear as you break the spoken word 'frog' apart from start to finish.
rea043: Split 'sunflower' and 'playground' cleanly down the middle to reveal two standalone words that each make complete sense on their own.
rea018: Scan your reading page and count how many times the everyday words 'and', 'to' and 'said' pop up across three short paragraphs.
rea054: Arrange these animal names — 'badger', 'beaver', 'bison' and 'beetle' — into the fixed sequence a dictionary uses.
rea019: Inspect the rarely seen word 'yacht' on the display board and spot which letters refuse to follow standard phonics expectations.
rea046: Pick two standalone words from the box — 'snow', 'cup', 'ball', 'board', 'tea', 'spoon' — and join them together to build three longer words.
rea010: When Noah hesitates at the unseen printed word 'sprout' in his storybook, Mrs Khan covers the picture and asks him to work across every grapheme to read it out loud.
rea056: Nursery children strengthen wrist stability, finger dexterity and tripod pencil grip by tracing continuous arcs, spirals and straight tracks ahead of formal handwriting.
rea024: Early-years learners identify when spoken pairs finish identically from the final vowel sound onwards and generate further matching words orally.
rea060: During a handwriting session, Miss Shah groups 'r', 'n', 'm' and 'h' together on the whiteboard to model how each begins with a straight downward stroke followed by an upward bounce.
rea012: Close your eyes and listen as I speak the isolated sounds /c/ /r/ /a/ /b/ aloud, then fuse them smoothly to name the sea creature.
rea048: Pupils broaden their vocabulary by pairing adjectives and adverbs whose meanings pull in directly contrary directions, such as 'noisy' with 'quiet' and 'broad' with 'narrow'.
rea016: Practise reading 'with', 'from' and 'went' swiftly on flashcards because these completely regular words recur on almost every page children pick up.
rea045: During a literacy starter, children match cards from two bowls — pairing 'rain' with 'coat' and 'star' with 'fish' — to construct single joined words.
rea053: Before filing pupils' project folders, Mr Davies asks Year 2 to arrange six surnames from A through to Z using the banner along the wall.
rea023: Spot the unseen printed label 'crisp' beside the snack bowl, work out the sound for each letter in turn, and read what it says.
rea007: Say the word 'lamp' slowly to your partner: how many separate speech sounds do you hear, and what are they in sequence?
rea034: Choose between 'flour' and 'flower' for each gap below, thinking carefully about meaning since both words sound identical when spoken.
rea025: While sharing a nursery verse, Mrs Okafor pauses after 'spoon' and invites the group to call out spoken words that end the exact same way.
rea035: Swap the underlined word 'whisper' for a word with the exact contrary meaning so the character sounds loud instead of quiet.
rea037: On the board, Miss Clarke rubs out the 'o' in 'should not', squeezes the remaining letters together, and places an apostrophe in the gap left behind.
rea038: Rewrite 'I have' and 'she will' as single shortened forms using an apostrophe to mark the missing letters.
rea044: Year 1 pupils read and spell longer nouns formed by fusing two independent words together, breaking them into their two complete halves when writing.
rea042: Add a small word part to the start of 'appear' or the end of 'hope' to alter its meaning, and explain what your new word signifies.
rea008: Clap once for each word beat in 'garden', 'umbrella' and 'pencil', then sort the picture cards into piles of two-beat and three-beat words.
rea017: By the end of Reception, children swiftly read and write the everyday words that fill the bulk of early reading books, covering both phonically regular items like 'that' and irregular ones like 'the'.
rea027: Drop only the everyday objects whose names share an opening phoneme — 'sock', 'soap' and 'scarf' — into the basket.
rea041: In a Year 3 spelling investigation, pairs attach '-ful' or '-ness' onto base words like 'care' and 'dark' on magnetic tiles to observe how the word changes.
rea061: Trace the directional arrows on your laminated card to practise the exact start spot and anticlockwise stroke sequence for 'o', 'd' and 'g'.
rea062: Warm up your fingers at the easel by painting sweeping rainbow arcs, spiral shells and wavy sea tracks to build steady hand control.
rea015: Examine 'people' and 'busy' on your spelling strip and underline the unusual letter part that breaks the regular letter-sound patterns you have learned.
rea026: Listen to these three animal names — 'frog', 'dog' and 'fish' — and tell me which two finish with the same ending sound.
rea020: Before tackling written text independently, Nursery learners hold a picture book the right way up, turn pages one by one, and sweep a finger across each line before dropping down to the next.
rea057: In the outdoor area, the early-years practitioner sets out chunky chalks and trays of damp sand so toddlers practise drawing wavy ribbons and bumpy hills before attempting any letters.
rea052: Learners organise word lists and locate dictionary entries using the fixed A-to-Z sequence, checking second and third letters whenever initial letters match.
