# Probe round: phonics-units

Classify each item into **exactly one** of the 15 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `phonics`
- **Definition**: Phonics is a teaching method for reading and spelling that teaches the grapheme-phoneme correspondences of a language and how to blend and segment with them.
- **Scope**: Includes systematic synthetic phonics programmes (Letters and Sounds and validated programmes) and their `phonics-phase` blocks. Excludes word parts that carry meaning (`morphology`) and spoken-only sound work (`phoneme-manipulation`).
- **Near miss**: Learning *un-* means not: `morphology`.

### `minimal-pair`
- **Definition**: A minimal pair is a pair of spoken words that differ in one phoneme only.
- **Scope**: Includes pairs that differ in the first, middle or last sound (*pin* and *pen*, *pin* and *bin*, *pin* and *pit*), used to train a learner to hear the whole word. Excludes words that differ in more than one sound, and two people paired for work (`peer-pair`).
- **Near miss**: *seat* and *street*: they differ in more than one sound, so they are not a minimal pair.

### `alternative-pronunciation`
- **Definition**: An alternative pronunciation is a phoneme that a grapheme writes in some words, where the same grapheme writes a different phoneme in others.
- **Scope**: Includes the Phase 5 teaching of graphemes with more than one sound (i, ow, ea, c, g). Excludes one sound with several graphemes (`alternative-spelling`).
- **Near miss**: ai, ay and a-e for /ai/: one sound, several graphemes (`alternative-spelling`).

### `letter-name`
- **Definition**: A letter name is a name that a letter is called by when the alphabet is said.
- **Scope**: Includes saying and matching the 26 letter names, in lower and upper case. Excludes the sound a letter writes in a word (`phoneme`, through `grapheme`).
- **Near miss**: Saying /b/ for b: a letter's sound, the phonics use, not its name.

### `consonant-cluster`
- **Definition**: A consonant cluster is a run of two or three consonant phonemes side by side in a word, each still said.
- **Scope**: Includes initial clusters (st in *stop*, str in *strap*) and final clusters (nd in *hand*), read and spelled in CCVC and CVCC words. Excludes two letters that write one phoneme (`digraph`).
- **Near miss**: sh in *ship*: two letters for one phoneme, so a `digraph`.

### `sound-position`
- **Definition**: A sound position is a place in a spoken word where a phoneme falls: initial, medial or final.
- **Scope**: Includes hearing and picking out the first, middle and last sound of a word. Excludes splitting a whole word into its sounds (`segmenting`).
- **Near miss**: Saying all three sounds of *dog*: `segmenting`, not one position.

### `onset`
- **Definition**: An onset is a part of a syllable: the sounds that come before its vowel sound.
- **Scope**: Includes one consonant sound (the *m* in *mat*) or a cluster of them (the *str* in *strap*), and none at all in a syllable that starts with its vowel (*at*). Excludes the rest of the syllable from the vowel on (`rime`), a single sound (`phoneme`) and the start of a musical note.
- **Near miss**: The -at in *mat*: it comes after the onset and is the `rime`.

### `syllable`
- **Definition**: A syllable is a unit of a spoken word built round one vowel sound.
- **Scope**: Includes hearing, clapping and counting syllables before splitting a word into phonemes, and splitting a longer written word into syllables to read or spell it. Excludes a single sound (`phoneme`).
- **Near miss**: Splitting *cat* into c-a-t: three phonemes, one syllable (`segmenting`).

### `rime`
- **Definition**: A rime is a part of a syllable that runs from its vowel sound to its end.
- **Scope**: Includes the shared ending that makes words rhyme and word families built on one rime (-at: cat, hat, flat), used in rhyme and early reading skills. Excludes the consonant sounds before the vowel (the onset, *c* in *cat*) and the pair of rhyming words itself (`rhyme`).
- **Near miss**: *cat* and *hat*: two words that share a rime, which is a `rhyme`; the rime is only their -at.

### `grapheme-phoneme-correspondence`
- **Definition**: A grapheme-phoneme correspondence is a match between a grapheme and the phoneme it writes.
- **Scope**: Includes the correspondences a phonics programme teaches in order, which learning-research's skills name `gpc_*`. Excludes the phoneme or grapheme alone (`phoneme`, `grapheme`).
- **Near miss**: The letter name "aitch": a name, not a correspondence (`letter-name`).

### `grapheme`
- **Definition**: A grapheme is a written unit of one or more letters that writes one phoneme.
- **Scope**: Includes single letters (s), digraphs (ch), trigraphs (igh) and split digraphs (a-e); the unit a phonics skill teaches a learner to read and spell. Excludes the sound (`phoneme`) and a letter's name (`letter-name`).
- **Near miss**: The letter name "aitch": it names the letter h, it is not a grapheme's sound or the grapheme itself (`letter-name`).

### `schwa`
- **Definition**: A schwa is a weak, unstressed vowel sound, the "uh" heard at the end of *ladder* and the start of *about*.
- **Scope**: Includes the sound a learner wrongly adds after a consonant when saying it alone (saying "buh" for /b/), which phonics teaching avoids by keeping consonant sounds short and pure. Excludes the other vowel phonemes, which are stressed or full (`phoneme`), and the letters that write it, which vary (*er*, *a*, *o*).
- **Near miss**: The /u/ in *cup*: a full short vowel, not a schwa.

### `phoneme`
- **Definition**: A phoneme is a unit of sound in a spoken language that tells one word from another, which a grapheme writes down.
- **Scope**: Includes the 44 or so phonemes of English that phonics programmes teach, written between slashes (/k/, /sh/). Excludes the letters that write it (`grapheme`) and a beat of a word (`syllable`).
- **Near miss**: The letter c: it is a `grapheme`, which can write /k/ or /s/.

### `alternative-spelling`
- **Definition**: An alternative spelling is a grapheme that writes a phoneme which other graphemes also write.
- **Scope**: Includes the Phase 5 sets of Letters and Sounds and the same teaching in validated programmes (ai, ay, a-e for /ai/). Excludes one grapheme with several sounds (`alternative-pronunciation`).
- **Near miss**: ow in *cow* and *blow*: one grapheme, two sounds (`alternative-pronunciation`).

### `digraph`
- **Definition**: A digraph is a grapheme of two letters that writes one phoneme.
- **Scope**: Includes consonant digraphs (ch, sh, th, ng), vowel digraphs (ai, oa, ee) and split digraphs whose letters are apart in the word (a-e in *cake*). A trigraph (igh, ear) is its three-letter form and is covered here too. Excludes two letters that write two phonemes (an adjacent consonant blend such as st).
- **Near miss**: st in *stop*: two letters for two phonemes (/s/ /t/), so not a digraph.

## Items

pho044: Compare the printed letter group 'ea' inside 'bread' and 'bead': the letters remain identical on the page, yet they encode two contrasting vowel sounds when spoken.
pho024: I wrote '-ock' in blue on the magnetic board so children could slide different starting consonants in front of that fixed vowel-to-finish syllable chunk.
pho016: When spelling 'was' aloud from the board, I asked the class to use the formal alphabet titles—'double-u, ay, ess'—so we could discuss the irregular letters clearly.
pho052: Our school follows a structured, systematic literacy teaching approach that introduces letter-sound links in a fixed sequence alongside blending for decoding and segmenting for writing.
pho039: I will say 'sun', 'bus' and 'messy'; place a counter in the opening, central or closing square on your card to show where /s/ appears.
pho042: Our Year 1 display chart now groups 'igh', 'ie' and 'i-e' in one column so pupils can choose which letter pattern best fits the /igh/ sound in 'night', 'pie' and 'time'.
pho040: Ask the learner to pull the whole spoken word 'pig' completely apart, tapping a finger for every sound in sequence from beginning to end rather than isolating just one spot.
pho004: Learners recognise printed spelling units of varying lengths, from solitary letters like 'p' to multi-letter groups like 'th', 'igh' and 'o-e', as discrete visual chunks.
pho033: Ask the learner to listen to the two spoken words 'bed' and 'leg' and tell them apart, noticing that two separate sounds differ between them.
pho031: To help Samir hear final voicing, I read out contrasted two-word sets like 'coat' and 'code' where every sound stays identical except a single consonant.
pho021: Say 'train' aloud and strip away everything from the vowel onwards so you are left solely with the spoken consonant opening prior to the vowel.
pho002: Close your eyes while I whisper /sh/ and /s/; raise a hand whenever you hear the spoken speech unit switch from one distinct English sound to another.
pho032: I am going to say two spoken words—'ship' and 'sheep'—that match everywhere apart from one single sound; point to the picture showing the one I repeat.
pho055: Teach Year 2 pupils that attaching the prefix 're-' before a root verb such as 'build' or 'paint' alters its meaning to doing the action once again.
pho008: Children spot pairs of letters working as a unified team, such as 'sh', 'oo' and the separated 'i-e' in 'kite', understanding that both letters jointly encode a single sound.
pho020: We sorted spoken one-beat words by the consonant material arriving before the vowel, grouping 'frog' with 'frame' and noting that 'ant' starts straight on its vowel with nothing ahead of it.
pho023: Pupils recognise the tail section of a beat beginning at its vowel, such as '-ing' in 'sing', 'bring' and 'wing', to decode whole word families by analogy.
pho017: Sing the alphabet rhyme slowly with your partner, pointing to each capital and small character on the strip as you call it 'cee', 'dee', 'ee' and onwards.
pho050: Draw a line matching each printed card on the left—'m', 'sh' and 'ee'—to the picture whose spoken sound provides the exact match for that written unit.
pho038: Today's oral warm-up asked children to listen exclusively for the medial vowel inside three-sound words, ignoring the opening and closing slots altogether.
pho018: Point to the tile marked 'k' and ask pupils not to say 'kay', but instead to pair that printed character directly with the spoken sound /k/ it represents.
pho012: Pupils break longer words such as 'elephant' and 'umbrella' into rhythmic spoken beats centred on one vowel sound, using those larger chunks to organise tricky spelling.
pho043: Read 'phone', 'puff' and 'frog', then underline the three distinct letter patterns that all represent the exact same /f/ sound.
pho037: Pupils identify whether a target spoken sound such as /t/ occurs initially, medially or finally across everyday words like 'tap', 'butter' and 'hat'.
pho046: Sort these cards containing 'ch'—'chin', 'chef' and 'school'—into three piles according to which spoken sound that identical letter pair produces in each word.
pho006: Use a highlighter to box each separate letter chunk in 'bright'—one box for 'b', one for 'r', one for 'igh' and one for 't'—marking every printed unit that carries one sound.
pho049: During our brisk flashcard review, every child checked the exact pairing between each displayed symbol or letter pair and the spoken sound it stands for, including our newly introduced link 'qu' to /kw/.
pho048: Reception pupils master the first sequenced set of links pairing printed symbols with their spoken sounds—starting with 's' for /s/, 'a' for /a/, 't' for /t/ and 'p' for /p/.
pho054: Use the letter-and-sound method we practise each morning: match the printed clues to their sounds, push them together smoothly to decode 'bench', and break 'chest' apart to spell it.
pho045: In today's lesson we explored the letter 'y' across 'yellow', 'sky' and 'very', observing how the very same character maps onto a different spoken sound in each word.
pho051: When reviewing the wooden tiles 'f', 'l' and 'x', ask pupils to call out 'eff', 'ell' and 'eks' rather than pairing each tile with the speech sound it encodes in words.
pho036: Inspect the two consonant letters 'th' opening 'thin' and 'ng' closing 'ring': instead of keeping two separate sounds, each pair joins forces to stand for a single sound.
pho007: Hold up the flashcard showing 'w' and ask pupils to call out 'double-u', checking they recall what the character is titled during alphabet recitation.
pho030: Pupils sharpen auditory discrimination by comparing spoken word couples separated by just one sound, such as 'fan' and 'van', 'big' and 'bag', or 'cap' and 'cab'.
pho047: Group 'boat', 'snow', 'toe' and 'home' together on your sheet, circling the four different written forms that all spell the same /oa/ sound.
pho015: Children accurately recite all twenty-six alphabetical labels from 'ay' to 'zed', pairing every spoken title with both its capital and lowercase printed shape.
pho013: During circle time, each child clapped the beats of their own name—two claps for 'Hannah', three for 'Oliver'—before anyone attempted to separate words into tiny individual sounds.
pho025: In each word of the family 'cake', 'bake' and 'snake', circle only the shared ending chunk starting on the vowel sound and completing the beat.
pho027: Teachers model crisp, clipped consonant articulation so learners do not tack an unwanted, relaxed 'uh' onto sounds like /p/ or /d/.
pho034: Several pupils spelt 'went' as 'wet' because they dropped the first of the two touching final consonant sounds when stretching out the ending.
pho009: Before reading the story, we drew a neat line underneath 'wh' and 'ee' in our shared text so pupils saw two letters acting as one sound unit, alongside a three-letter example with 'air'.
pho053: In our daily twenty-minute early-reading session, Reception pupils revisit previously taught letter-sound links, learn a new one, then immediately practise blending decodable words and segmenting them onto whiteboards.
pho028: Several children spelt 'sofa' with 'er' because its final unstressed, hushed 'uh' vowel sounds identical to the ending of 'water' and 'doctor'.
pho035: Say 'drum' and 'desk' slowly and listen closely to the consecutive consonant sounds—/d/ /r/ and /s/ /k/—ensuring both individual sounds stay audible.
pho003: Draw a button beneath each letter or letter group on your board that stands in print for a single spoken sound, concentrating on the written marks on the page rather than saying them aloud.
pho019: Learners isolate the opening consonant portion preceding a spoken beat's vowel—whether a single sound as in 'sun', several together as in 'splash', or nothing whatsoever in 'up'.
pho041: Learners compare different written representations of the same vowel sound, sorting 'tree', 'leaf', 'theme' and 'donkey' under the single spoken sound /ee/.
pho022: Say 'black' aloud, drop the opening consonants preceding the vowel, and keep only the remaining chunk '-ack' stretching from the vowel through to the finish of the beat.
pho005: On our classroom wall, each laminated card displays one written letter unit, whether a solitary 'f' or a three-letter chunk like 'ear', ready for pupils to spot inside unfamiliar print.
pho014: Rest your hand gently beneath your chin while saying 'hippopotamus' aloud, counting how many times your jaw drops for each separate vowel-centred beat.
pho010: Underline the letter pair in 'rain' that combines to represent a single vowel sound, then draw an arc linking the divided pair doing the same kind of job in 'flute'.
pho026: Take the group 'pin', 'spin' and 'chin', and highlight solely the consonant sound or sounds coming prior to the vowel inside each spoken beat.
pho029: Say 'banana' naturally and listen for the quiet, relaxed 'uh' vowel tucked inside the unstressed opening and closing beats.
pho011: Look closely at 'pl' beginning 'plum' and 'mp' finishing 'lamp': the two consonant letters sit next to each other, yet you still pronounce both individual sounds clearly.
pho001: Today we introduced /z/ and /v/ purely orally, letting children feel their throats vibrate to notice how each tiny spoken sound alters a word's meaning.
