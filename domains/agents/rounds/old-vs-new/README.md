# Do the new entries help? The 44 agents terms, old against new

J40 says: test the old and new entries on fresh examples, and cut back if the new ones do not lead to fewer mistakes or
disagreements. This page was written before any reader saw the entries with the new fields.

## What differs

The definition, scope, aliases and near miss of all 44 terms are the same before (`7c31822`) and after (`e183608`). What was added is
**Category** and **Relations**; **Related** lost the links that Relations now carries; and **Kind** changed for `attendance` and
`harness-richness`. So this is a test of those fields. The matches to outside sources are in a table that readers of the glossary
do not see, so they get a version of their own.

| Version | What the reader gets |
|---|---|
| `old` | the 44 entries as they were |
| `new` | the 44 entries as they are, with the meaning of each category and relation |
| `matched` | `new`, and each term's outside matches with the note on what differs |

## The two tasks

- **Choose** (`choose.csv`, 68 cases): which of the 44 terms is this, or none of them?
- **Use** (`use.csv`, 88 sentences, half of them wrong): is the word in bold used as the glossary means it?

Claude wrote the cases and also the new fields, so two checkers from other model families go through the key first. They see only the text
that is the same in both versions. A case is dropped if either says that another answer is as good.

## Readers

One strong and one small model from each of three families (Claude, OpenAI, Gemini), each with every version, twice, with entries and cases in
a different order each time. A reader sees one version only and nothing else.

## What counts as a pass

- **Mistakes**: the share of answers that differ from the key, averaged over all readers, `new` against `old`, for both tasks together. The range comes from
  resampling cases (10,000 times), with all the answers to a case kept together.
- **Disagreements**: the share of pairs of readers who give different answers to a case, compared in the same way.
- **Carry on** if either falls, with its 95% range wholly below zero, and the other does not rise with its range wholly above zero.
- **Cut back** otherwise, "no difference" included: J40 asks for the new fields to earn their place.
- `matched` against `old` is reported in the same way, but does not decide.
- If the small readers get more than 95% right with `old` in the pilot, the cases are too easy to show anything. Harder ones are then written
  before any reader sees `new`.

What it cannot show: whether categories help the reasoner find contradictions (they did: eight, on 2026-12-24), or help other people's tools.
