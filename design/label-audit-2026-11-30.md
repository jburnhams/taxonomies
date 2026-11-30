# Label audit against J35, 2026-11-30

**In one line**: of the 452 labels in the six glossaries, 6 look like the "pin" case
(clear only in context, or kept on warrant after readers misread them) and are worth
relabelling, 13 are worth a second look, and the rest hold up.

**In plain words**: on 2026-11-30 Jonathan settled that how often our own docs use a word
does not make it a good label (J35, spec N2). Jonathan asked for every taxonomy to be checked
for labels chosen that way. This file is that check. Each label was read with its
definition and set against the homonyms each domain's harvest already recorded, its
sibling labels in the same glossary, and the plain-English and wider-field senses of the
word. Nothing here is changed yet: the relabels are proposals, and Jonathan picks which
to apply.

**Status**: group A tested and applied 2026-11-30 (Jonathan chose to name-test first and apply the winners): five renamed, `envelope` kept, see [`label-audit-name-test/results.md`](./label-audit-name-test/results.md). Group B is a proposal. **Evidence**: the domain files at `main` `fa5d187`
(harvest homonym lists, glossary entries) were read. A few counts were taken in the domain repos where noted.
"Established term" claims for the wider field are prior knowledge unless a source is
named, marked ⚠ for checking.

## How a label was judged

A label was flagged when one of these held (spec N1, N2 as amended by J35, N5):

1. **Homonym in its own domain**: the harvest lists the word with other senses, or another
   label in the same glossary uses the word for something else.
2. **Clear only in context**: a reader who has not seen the facet or the glossary would
   guess a different meaning. Facet values get some slack, since they are always read
   with their facet, but a bare value word that is also a common noun still counts.
3. **An established term exists**: the wider field has a clear word for the concept and
   the glossary uses an invented one instead (the inverse of the pin case, same rule).

Each flag was then set against the domain's name-test results (T9): a label that fresh
readers misread counts against it, and one they read right counts for it, since readers
are better evidence than either warrant or this audit.

A cross-domain homonym alone (voice `take` and prompts `turn` are fine) is not a flag,
since each domain is its own bounded context (spec C1), unless one domain links to the other.

## A. Relabel recommended (6)

| Domain | Label now (ID) | Problem | Proposed label | Old label becomes |
|---|---|---|---|---|
| prompts | envelope (`envelope`) | Harvest homonym (stage-2 harvest 2): the wrapper round loaded content *and* Keel's run input. prompts has "task envelope" 22 and "review envelope" 12 times, which are the other sense | **context envelope** (already an alias) | alias |
| ux | mode (`mode`) | Same glossary has `dark-mode`; "mode" alone is the word prompts refused an entry (J8 item 8). The round-1 name test read `any mode` as light/dark | **screen mode** (already an alias) | alias |
| ux | code (`code`, detection value, candidate) | "code" alone is the commonest homonym in the repo (source code, the stack, code review); the round-1 name test read it as "the code layer" | **source check** (already an alias) | alias |
| ux | treatment (`treatment`) | The round-1 name test got it **wrong** ("how one element is styled"), and it was kept *because* the repo uses it (9 uses): the J35 case exactly | **decoration level** | alias |
| ux | wave (`wave`) | Also **wrong** in that name test and kept on warrant (31 uses) | **tell wave** | alias |
| voice | preference (`preference`, method value) | Same glossary has `preference-data`; the value is the *training method*, not the data | **preference training** (already an alias) | alias |

Every proposal keeps the ID (N6) and makes the old label an alias, so `term.py lookup`
still finds it. All six are renames in `in use` domains (prompts, ux, voice), so each
needs a `Breaking:` line and the domain repo switches words at its next pass (R5, R6).
Before applying, each should pass a paired name test (old label against new, fresh
readers from two model families), so the change rests on readers, not on this audit.

**Corrected 2026-11-30** (review of PR #55): the first version also proposed four
recommending relabels. Two were wrong: "uniform random slice" and "confidence weight"
were the *original* labels, and the round-1 name test
([`results.md`](../domains/recommending/rounds/round-1/name-test/results.md)) found readers
took them for their near misses, which is why they became "measurement slice" and
"evidence weight". That is J35 working (reader evidence over the field's word), so
they stay. `values` and `records` passed the same test, so they move to B.

**Superseded 2026-11-30** (recommending round 2, [`results.md`](../domains/recommending/rounds/round-2/name-test/results.md)):
"measurement slice" and "evidence weight" missed with both readers in round 2, where the originals
had missed with one in round 1, so both were reverted to "uniform random slice" and "confidence
weight". "compliance" was reverted to "governance" on the same evidence.

## B. Worth a second look (13)

These are weaker cases: the label is understandable, or it is a facet value that is always
read with its facet, or the better word is not obvious. Each would be tested in the next
round's name test (T9) as a paired label rather than changed now, unless Jonathan prefers otherwise.

| Domain | Label (ID) | Concern | Option |
|---|---|---|---|
| prompts | learning (`learning`) | "a learning" is business jargon and collides with the `learning` domain and machine learning, though the prompts docs say "learnings" often (exactly the J35 trap) | "lesson" (alias) |
| prompts | recording (`recording`, operation) | Reads as recording a trace or transcript, both prompts terms | "memory write" (alias) |
| prompts | supply (operation value) | Invented; "context assembly" is what the field says. (`framing` passed the stage-2 round-2 name test, so it stays) | "context assembly" (alias) |
| prompts | gate (`gate`, response) | Four kinds of gate have entries; the bare value is the shared response | "allow or refuse" (alias) |
| prompts | run course (`run-course`, target) | Invented; read as "a course of runs" | "run continuation" |
| ux | direction (`direction`) | Bare word reads as layout or text direction, and voice now has `delivery direction`; but the name test got it right | "visual direction" (alias) |
| ux | moment (`moment`) | Bare word; partly right in the name test | "delight moment" |
| ux | ground (`ground`) | Figure/ground jargon | "page background" |
| ux | drift (`drift`) | Model drift, data drift | "design drift" (alias) |
| voice | data, input (method values) | Bare common nouns; `data` sits beside `real-data`, `synthetic-data`, `others-data`. (`use` passed for one reader of two in the stage-2 name test) | "data mixing", "conditioning" (alias) |
| voice | calibration (`calibration`) | Defined as checking a metric on his data; in ML it usually means probability calibration (recommending has two such terms). voice-research uses its own sense consistently ("calibrated on his data" 8, "metric calibration" 5, the ML sense once) | "metric calibration" (alias) |
| learning | grown-up (`grown-up`) | Sits beside population value `adult`; both mean an adult person | "supporting adult" |
| recommending | values, records (areas) | Plural labels (N4), and "value" has four senses there (harvest 1); both passed the round-1 name test as bare words | "objectives", "logging" (aliases) |
| taxonomies | neighbours (`boundary`, part) | Clear only with the facet | "boundary" (alias) |
| prompts | envelope (`envelope`) | Moved here from A: in the paired test "context envelope" read as the whole context (1 of 6 against 3 of 6), so the old label stays | "content wrapper" |
| ux | screen mode (`mode`) | Applied from A on a tie broken by choice, but neither "mode" nor "screen mode" was guessed right by any reader | "screen purpose" |

## C. Checked and kept

The rest pass. Some that were checked because they looked risky:

- **Established in the field, so kept** even though short or borrowed: prompts `steer`,
  `harness`, `turn`, `trace`, `replay`, `content-bound approval`; ux `tell`, `slop`,
  `token`, `surface` (Material's sense, J8 veto already); voice `take`, `teacher`,
  `student`, `stance`, `prosody`, `vocoder`; learning `skill`, `item`, `attempt`,
  `interleaving`; recommending `slate`, `propensity`, `examination`, `behaviour policy`,
  `candidate` (the field's word for the scored set, though it shares a spelling with
  the status `candidate`), and "start mode" and "single pick", which replaced field terms that readers misread (round-1 name test;
  "measurement slice" and "evidence weight" were reverted after round 2).
- **Facet values that read clearly with their facet**: voice `both`, `alone`, `Jonathan`;
  learning `unstated`, `cross-subject`; taxonomies kinds (`thing`, `role`, `happening`)
  and stages; prompts moments.
- **Relabels already made for this reason**: prompts `rule` → "fixed logic" and model
  calling (name test, 2026-11-26), voice `coaching` → "delivery direction" (2026-11-29),
  prompts `pin` → "content-bound approval" (J35).

## What happens next

On Jonathan's choice: apply group A (or a subset) as **rename** operations, one commit per domain
with the domain changelog's `Breaking:` lines, then the renames in prompts, ux-research
and voice-research at their next pass. Group B goes into each domain's next name test
as paired labels (current against option), so readers rather than this audit decide.
