# Probe round: phonics-units

Classify each item into **exactly one** of the 15 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `consonant-cluster`
- **Definition**: A consonant cluster is a run of two or three consonant phonemes side by side in a word, each still said.
- **Scope**: Includes initial clusters (st in *stop*, str in *strap*) and final clusters (nd in *hand*), read and spelled in CCVC and CVCC words. Excludes two letters that write one phoneme (`digraph`).
- **Near miss**: sh in *ship*: two letters for one phoneme, so a `digraph`.

### `grapheme`
- **Definition**: A grapheme is a written unit of one or more letters that writes one phoneme.
- **Scope**: Includes single letters (s), digraphs (ch), trigraphs (igh) and split digraphs (a-e); the unit a phonics skill teaches a learner to read and spell. Excludes the sound (`phoneme`) and a letter's name (`letter-name`).
- **Near miss**: The letter name "aitch": it names the letter h, it is not a grapheme's sound or the grapheme itself (`letter-name`).

### `minimal-pair`
- **Definition**: A minimal pair is a pair of spoken words that differ in one phoneme only.
- **Scope**: Includes pairs that differ in the first, middle or last sound (*pin* and *pen*, *pin* and *bin*, *pin* and *pit*), used to train a learner to hear the whole word. Excludes words that differ in more than one sound, and two people paired for work (`peer-pair`).
- **Near miss**: *seat* and *street*: they differ in more than one sound, so they are not a minimal pair.

### `alternative-pronunciation`
- **Definition**: An alternative pronunciation is a phoneme that a grapheme writes in some words, where the same grapheme writes a different phoneme in others.
- **Scope**: Includes the Phase 5 teaching of graphemes with more than one sound (i, ow, ea, c, g). Excludes one sound with several graphemes (`alternative-spelling`).
- **Near miss**: ai, ay and a-e for /ai/: one sound, several graphemes (`alternative-spelling`).

### `digraph`
- **Definition**: A digraph is a grapheme of two letters that writes one phoneme.
- **Scope**: Includes consonant digraphs (ch, sh, th, ng), vowel digraphs (ai, oa, ee) and split digraphs whose letters are apart in the word (a-e in *cake*). A trigraph (igh, ear) is its three-letter form and is covered here too. Excludes two letters that write two phonemes (an adjacent consonant blend such as st).
- **Near miss**: st in *stop*: two letters for two phonemes (/s/ /t/), so not a digraph.

### `rime`
- **Definition**: A rime is a part of a syllable that runs from its vowel sound to its end.
- **Scope**: Includes the shared ending that makes words rhyme and word families built on one rime (-at: cat, hat, flat), used in rhyme and early reading skills. Excludes the consonant sounds before the vowel (the onset, *c* in *cat*) and the pair of rhyming words itself (`rhyme`).
- **Near miss**: *cat* and *hat*: two words that share a rime, which is a `rhyme`; the rime is only their -at.

### `phoneme`
- **Definition**: A phoneme is a unit of sound in a spoken language that tells one word from another, which a grapheme writes down.
- **Scope**: Includes the 44 or so phonemes of English that phonics programmes teach, written between slashes (/k/, /sh/). Excludes the letters that write it (`grapheme`) and a beat of a word (`syllable`).
- **Near miss**: The letter c: it is a `grapheme`, which can write /k/ or /s/.

### `syllable`
- **Definition**: A syllable is a unit of a spoken word built round one vowel sound.
- **Scope**: Includes hearing, clapping and counting syllables before splitting a word into phonemes, and splitting a longer written word into syllables to read or spell it. Excludes a single sound (`phoneme`).
- **Near miss**: Splitting *cat* into c-a-t: three phonemes, one syllable (`segmenting`).

### `alternative-spelling`
- **Definition**: An alternative spelling is a grapheme that writes a phoneme which other graphemes also write.
- **Scope**: Includes the Phase 5 sets of Letters and Sounds and the same teaching in validated programmes (ai, ay, a-e for /ai/). Excludes one grapheme with several sounds (`alternative-pronunciation`).
- **Near miss**: ow in *cow* and *blow*: one grapheme, two sounds (`alternative-pronunciation`).

### `sound-position`
- **Definition**: A sound position is a place in a spoken word where a phoneme falls: initial, medial or final.
- **Scope**: Includes hearing and picking out the first, middle and last sound of a word. Excludes splitting a whole word into its sounds (`segmenting`).
- **Near miss**: Saying all three sounds of *dog*: `segmenting`, not one position.

### `onset`
- **Definition**: An onset is a part of a syllable: the sounds that come before its vowel sound.
- **Scope**: Includes one consonant sound (the *m* in *mat*) or a cluster of them (the *str* in *strap*), and none at all in a syllable that starts with its vowel (*at*). Excludes the rest of the syllable from the vowel on (`rime`), a single sound (`phoneme`) and the start of a musical note.
- **Near miss**: The -at in *mat*: it comes after the onset and is the `rime`.

### `grapheme-phoneme-correspondence`
- **Definition**: A grapheme-phoneme correspondence is a match between a grapheme and the phoneme it writes.
- **Scope**: Includes the correspondences a phonics programme teaches in order, which learning-research's skills name `gpc_*`. Excludes the phoneme or grapheme alone (`phoneme`, `grapheme`).
- **Near miss**: The letter name "aitch": a name, not a correspondence (`letter-name`).

### `letter-name`
- **Definition**: A letter name is a name that a letter is called by when the alphabet is said.
- **Scope**: Includes saying and matching the 26 letter names, in lower and upper case. Excludes the sound a letter writes in a word (`phoneme`, through `grapheme`).
- **Near miss**: Saying /b/ for b: a letter's sound, the phonics use, not its name.

### `phonics`
- **Definition**: Phonics is a teaching method for reading and spelling that teaches the grapheme-phoneme correspondences of a language and how to blend and segment with them.
- **Scope**: Includes systematic synthetic phonics programmes (Letters and Sounds and validated programmes) and their `phonics-phase` blocks. Excludes word parts that carry meaning (`morphology`) and spoken-only sound work (`phoneme-manipulation`).
- **Near miss**: Learning *un-* means not: `morphology`.

### `schwa`
- **Definition**: A schwa is a weak, unstressed vowel sound, the "uh" heard at the end of *ladder* and the start of *about*.
- **Scope**: Includes the sound a learner wrongly adds after a consonant when saying it alone (saying "buh" for /b/), which phonics teaching avoids by keeping consonant sounds short and pure. Excludes the other vowel phonemes, which are stressed or full (`phoneme`), and the letters that write it, which vary (*er*, *a*, *o*).
- **Near miss**: The /u/ in *cup*: a full short vowel, not a schwa.

## Items

pho051: Say the /ch/ sound on its own, with no card shown.
pho041: Learn that /ee/ can be written ee, ea, ey or y, and sort word cards.
pho040: Clap the first beat of 'butterfly' louder than the rest.
pho002: Circle the letter c wherever it appears in the sentence on your sheet.
pho030: Hold up the right picture when you hear 'pig' or 'big': which did I say?
pho016: Spell your surname aloud for the register: dee, oh, double-u...
pho021: Find the starting note of each bar and clap exactly on it.
pho008: In 'shop', which pair of letters works together to make just one sound?
pho025: Do 'rain' and 'lane' end the same way? Spot the two different spellings.
pho029: Find three ways the unstressed ending is spelt: doctor, sugar, letter.
pho017: Flash the b card and the class responds with its short sound, not 'bee'.
pho013: Split 'fantastic' into its spoken beats, then write it one beat at a time.
pho037: Listen to 'jam' and tell me the sound in the middle.
pho003: Clap the beats in 'elephant' before you say any of its sounds.
pho038: Sort picture cards by whether /s/ comes at the start or the end of the word.
pho039: Name the first letter of 'apple' the way it is said in the alphabet song.
pho020: Swap the opening consonant sound of 'mop' for t, then for sh.
pho022: Say the first sound you hear in 'fish', then the last.
pho033: Read CCVC words such as 'frog', 'plan' and 'skip', saying every sound.
pho024: Cover the first letter of 'pen', 'hen' and 'ten': what part stays the same?
pho043: Read 'head' and 'bead' and notice that ea is said two ways.
pho015: Recite the alphabet and match each capital to its small partner as you call it out.
pho018: Which letter in 'gem' is said differently from the g in 'go'?
pho036: Say only the 'gr' part of 'grin' that comes before the vowel.
pho023: Make a list of words ending in the same -ip chunk: lip, ship, drip.
pho004: Sort the cards into single letters, letter pairs and letter trios that each spell one sound.
pho045: Read 'giant' and 'goat' and explain why g sounds different in each.
pho035: Is the wh in 'whale' one sound or two? Explain to your partner.
pho005: Mark a dot or dash under each written chunk in 'spring' that stands for one sound.
pho019: Say only the bit of 'splash' that comes before the a.
pho027: Which vowel is barely heard in 'sofa' and 'banana'?
pho012: Clap the beats in your name and say how many there are.
pho011: Sort 'tree', 'leaf' and 'these' by how each one spells the long e.
pho044: Introduce igh and its sound for the first time in Phase 3.
pho026: Say /m/ as a short hum, not 'muh', when sounding out words.
pho009: Read words where the e at the end reaches back over one letter: cake, bike, rope.
pho048: Is the ow in 'cow' two letter sounds blended, or one sound from two letters?
pho006: Sing the alphabet song and point to each letter as you name it.
pho034: Spell 'tent', 'milk' and 'lamp', listening for both sounds at the end.
pho042: Which way of writing /oa/ fits 'b_t': oa, ow or o-e?
pho049: When I say a sound, hold up the letter card that writes it.
pho050: Say 'em', 'en', 'oh' as you trace along the alphabet strip.
pho052: Daily twenty-minute session: revisit, teach, practise and apply new sounds and blending.
pho053: Teach early reading through a validated, systematic scheme, with sound-to-letter work every day.
pho014: Split 'tin' into t-i-n by pushing a counter forward for each sound.
pho028: Say the short vowel in 'bus' clearly and stretch it out.
pho032: Are 'stamp' and 'tap' only one sound apart? Say both and listen.
pho047: List every way to write /or/: or, aw, au, ore.
pho007: Sort these words by whether ow sounds as in 'cow' or as in 'snow'.
pho031: Choose word pairs such as 'bed' and 'bad' to sharpen listening for the middle sound.
pho001: Recognise that the spoken word 'ship' is made of three separate sounds, not four.
pho046: Try the other sound if a word with ie doesn't make sense: 'field' or 'pie'?
pho010: Blend the first two letters of 'stop' quickly, keeping both sounds.
