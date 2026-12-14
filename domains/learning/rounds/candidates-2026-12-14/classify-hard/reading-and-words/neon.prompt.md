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

rea028: Listen to Peter Piper picked a peck and spot what the words have in common.
rea002: The puppet speaks in robot talk, d-o-g; children call out what the puppet wants.
rea036: Join sun and flower to make one longer word.
rea009: Point to each letter group in shrub, say its sound, then read it aloud.
rea014: Practise reading and, in, it and up instantly, as they turn up on every page.
rea031: Pair each word with its sound-alike: pear, bear, hear with pair, bare, here.
rea053: Show me a pinch grip on your chunky crayon before we start.
rea043: Spell jumping and jumped by adding the ending to jump.
rea055: Join the dots to draw the number 5 on your whiteboard.
rea046: Complete: An elephant is big but a mouse is ___.
rea006: Spell lamp by saying it slowly and writing a letter or letter pair for every sound.
rea047: Which word sounds like flour but grows in a garden?
rea039: Find the two small words hiding in rainbow.
rea045: Act out up and down, in and out, then find another pair that works the same way.
rea011: Point to where the story starts on the page and show which way we read.
rea019: Sort the word cards for, from, go and he as a dictionary would.
rea022: Say the sound of each letter under the picture of the fan and read it.
rea001: Listen as I say m-u-g slowly, then tell me what I said.
rea005: Stretch the word frog like elastic and say its sounds one at a time.
rea030: Choose see or sea to complete: I can ___ the boats.
rea003: Teacher says jam; children hold up a finger for every sound they can hear.
rea033: Shorten do not and I will, putting a mark where letters drop out.
rea051: Trace c, a, d and g, all starting with the same curly stroke.
rea004: Read the nonsense word zib on the card by saying each letter's sound and running them together.
rea040: Write isn't as two words and explain what n't stands for.
rea029: Which word goes with hat: cap, mat or hen?
rea032: Rewrite you're as two separate words.
rea056: Make b with a long stick down, then bounce back up and round.
rea018: Learn to spell yacht, paying attention to its odd middle letters.
rea021: Track the lines with your finger from the top down, turning over when you reach the end.
rea013: Which letters in once don't do what you'd expect? Underline them.
rea010: No cards today: children join sounds called out by the teacher into whole words.
rea049: Which letter comes just after m? Which comes just before r?
rea024: Thumbs up if fish and dish match at the end; thumbs down for fish and fox.
rea058: Make a row of loops across the page, keeping them all the same size.
rea012: Learn to spell said and could, noticing the part that does not match the sounds you know.
rea016: Read the hundred words most often met in early books fluently, on sight.
rea048: In happy, unhappy, careful and careless, circle the bit that was added.
rea050: Put ant, apple and arm in the order a dictionary would list them.
rea023: Follow a dotted wavy line left to right across the page with a crayon.
rea007: Hear s-t-o-p from the teacher and say the whole word back.
rea034: Which letters are missing from can't? Write the full words underneath.
rea025: Finish the verse: There was a fat cat who sat on a ___.
rea035: Put the apostrophe in: Sams coat is on the peg.
rea037: Add -ful and -less to care and hope; how does the meaning change?
rea038: Spell played, playing and player, keeping each ending as one chunk.
rea044: Why is there an apostrophe in won't?
rea042: How many new words can you build from cup, board, snow and man?
rea008: Read unfamiliar words such as crisp and plum by working through their letters, not using the picture.
rea017: Tally how many times was and the appear on one page of your reading book.
rea027: Invent a tongue-twister about a pig in which every word begins like pig.
rea041: Draw a picture for each half of toothbrush, then put them back together.
rea054: Start your o at the top and go round anticlockwise.
rea059: Link t to h in the with a smooth exit stroke.
rea015: Choose there or their to finish each sentence correctly.
rea026: Find the toys in the bag that start like sock: sun, sausage, seal.
rea020: Show me a single word on this page; now show me just one letter.
rea057: Which letters start like c? Practise them together as one family.
rea052: Draw big waves and spirals in shaving foam with one finger.
