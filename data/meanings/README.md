# Meanings

**In one line**: which meaning each of our words, pictures and places has, as an id in Open English WordNet, so that a
word, its picture and a country's name can be joined by what they mean instead of by how they are spelt.

**Status**: first pass, 2026-12-24, by Claude models; the doubtful rows and a sample of the rest were read again by OpenAI and Gemini on 2026-12-25
([How often it is wrong](#how-often-it-is-wrong)). No person has checked the rows.

**In plain words**: "bat" is an animal and a thing you hit a ball with. WordNet has already listed the meanings of
English words, written a definition for each and said what each is a kind of. We pick from its list, and do not write our own.

## Tables

| File | One row is | Edited by hand? |
|---|---|---|
| `links.csv` | a word, picture or place, and one meaning of it | no, generated |
| `meanings.csv` | a meaning: its words, definition, topic, what it is a kind of, and its Wikidata item | no, generated |
| `picture-places.csv` | a picture tied to a place or its money | yes |
| `readings.csv` | what each reader chose | only to add a word or picture |
| `overrides.csv` | our correction, with the reason | yes |
| `snapshot/wikidata.json` | what Wikidata answered, dated | no |

- **`list`** in `links.csv`: `word` (joined by the word itself: every word in [`wordlists/`](../../domains/learning/wordlists/README.md) except `priority-words.csv`, which needs no rows of its own because it follows the next clause,
  and the 5,000 words of learning-research's `design/priority-words.csv` by their `lemma`), `picture` (the `id` in
  [`concepts.csv`](../../domains/pictures/concepts.csv); variants take their concept's) or `place` (the `id` in [`data/places/`](../places/README.md)).
- An inflected form has its own row only where it has a meaning of its own ("left", "felt"). `none` there means it is only a form of its lemma.
- **`relation`**: `exact`; `broad`, the picture is one kind of that meaning (a red circle is a circle); `close`; or `none`.
- **`use`**: `main` is the meaning a UK child of about 4 to 9 meets most; `also` is another that they commonly meet.
- **`settled_by`**: `all` readers agreed, the `majority`, the `third reader` alone (three different answers: look at these first),
  an `override`, `wikidata`, or `not in WordNet`.
- **`kind_of`** can be followed to the top: every parent has a row.

To find the pictures for a word, take the word's `main` meaning and look for `picture` rows with the same one. For a
wider set ("show me any animal"), follow `kind_of`.

## How the meanings were chosen

1. Each of the words and pictures was listed with every meaning WordNet gives it, in WordNet's order.
2. Two models (Claude Sonnet and Claude Haiku) chose separately, without seeing each other's answers. On items with a
   WordNet entry they chose the same main meaning for 83% of the words and, relation included, 81% of the pictures.
3. A third (Claude Opus) read the 861 they disagreed on, without seeing their answers. Two votes win.
4. It also read 160 on which they had agreed. It chose the same meaning for 146; most of the 14 others are near neighbours
   (two senses of "forest"). All three are Claude models, so they can share a mistake.
5. Places come from Wikidata's own link to WordNet, for the 420 places it names as places.

A Wikidata item is kept only if it links to that meaning, shares a name with it and is the only one that does. That
leaves out wrong links (dolphin to the fish mahi-mahi) and some right ones. Verbs and adjectives rarely have one.

## How often it is wrong

Two readers from other families (`gpt-6.1-sol` and `gemini-helium-high`) were given the word and every meaning WordNet has for it, and not our choice
([`check/`](check/)). We count a row as wrong when both of them chose the same other meaning.

| Rows | Read again | Both agree with us | Wrong |
|---|---|---|---|
| words all our readers agreed on (2,961) | 100 drawn at random | 88 | 3 |
| words settled by a majority (509) | all 481 with a choice to make | 280 | 18 |
| words settled by the third reader alone (76) | all 74 with a choice to make | 27 | 14 |
| pictures (841) | 55 drawn at random | 47 | 2 |

- So the words we were sure of are wrong about 3 times in 100 (the sample allows anything from 1 to 9). That would be some 75 of the 2,413
  that nobody has read again.
- In the rest, the readers split or called two meanings equally good. Many are near neighbours, or a noun and its verb.
- **31 words are corrected** in `overrides.csv`. Six rows were kept: `sunset`, whose picture shows the sky; `make`, `form` and `wedge`, where ours is the
  commoner sense for a child; and the pictures of a ribbon and of spaghetti with its sauce, which the readers could not see.
- `check/sample.csv` is the draw as it was made. Running `sample.py` again draws from the corrected rows, so it gives a different one.

## Rebuild

```bash
pip install wn==1.1.1
python3 tools/build_meanings.py             # --refresh also takes a new Wikidata snapshot
python3 tools/check_meanings.py
```

A new word or picture fails the check until it has a row in `readings.csv` (`unlisted` in `reader_1` if WordNet has no entry).

**Known gaps**: 617 words have no meaning here, mostly words like "the" and "with" and forms like "asked". WordNet is
American and lacks some British senses (the shopping "trolley"). Pictures of two things (fork and knife) mostly have none.
In `picture-places.csv` the source `judgement` marks general knowledge with no published statement found; things with several or
disputed homes (fireworks, kite, waffle) are left out.

**Sources**: [Open English WordNet 2024](../../sources/open-english-wordnet/) (CC BY 4.0; the words, definitions and kinds in
`meanings.csv` are its own), Princeton WordNet 3.1 ids through the Open Multilingual Wordnet, and
[Wikidata](../../sources/wikidata/) (CC0, not checked on the site).
