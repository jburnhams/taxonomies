# Label audit against J35, 2026-11-30

**In one line**: of the 452 labels in the six glossaries, 9 look like the "pin" case
(clear only in context, or worse than an established term) and are worth relabelling,
14 are worth a second look, and the rest hold up.

**In plain words**: on 2026-11-30 Jonathan settled that how often our own docs use a word
does not make it a good label (J35, spec N2). Jonathan asked for every taxonomy to be checked
for labels chosen that way. This file is that check. Each label was read with its
definition and set against the homonyms each domain's harvest already recorded, its
sibling labels in the same glossary, and the plain-English and wider-field senses of the
word. Nothing here is changed yet: the relabels are proposals, and Jonathan picks which
to apply.

**Status**: proposal, for Jonathan. **Evidence**: the domain files at `main` `fa5d187`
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

A cross-domain homonym alone (voice `take` and prompts `turn` are fine) is not a flag,
since each domain is its own bounded context (spec C1), unless one domain links to the other.

## A. Relabel recommended (9)

| Domain | Label now (ID) | Problem | Proposed label | Old label becomes |
|---|---|---|---|---|
| prompts | envelope (`envelope`) | Harvest homonym (stage-2 harvest 2): the wrapper round loaded content *and* Keel's run input. prompts has "task envelope" 22 and "review envelope" 12 times, which are the other sense | **context envelope** (already an alias) | alias |
| ux | mode (`mode`) | Same glossary has `dark-mode`; "mode" alone is the word prompts refused an entry (J8 item 8). The facet is read as "dark/light" by anyone new | **screen mode** (already an alias) | alias |
| ux | direction (`direction`) | Bare word reads as layout or text direction; voice now has `delivery direction`. "visual direction" and "art direction" are the field's words | **visual direction** (already an alias) | alias |
| ux | code (`code`, detection value, candidate) | "code" alone is the commonest homonym in the repo (source code, the stack, code review) | **source check** (already an alias) | alias |
| voice | preference (`preference`, method value) | Same glossary has `preference-data`; the value is the *training method*, not the data | **preference training** (already an alias) | alias |
| recommending | values (`values`, area) | Harvest homonym 1 lists four senses of "value"; also a plural label (N4); the glossary has `state-value` too | **objectives** (already an alias) | alias |
| recommending | records (`records`, area) | Plural (N4); "records" also reads as a person's records or a database row | **logging** (already an alias) | alias |
| recommending | measurement slice (`uniform-random-slice`) | Invented label; the established term is the ID itself | **uniform random slice** | alias |
| recommending | evidence weight (`confidence-weight`) | "evidence" is harvest homonym 5; "confidence weight" is the implicit-feedback literature's term (Hu, Koren and Volinsky 2008 ⚠) and the ID | **confidence weight** | alias |

Every proposal keeps the ID (N6) and makes the old label an alias, so `term.py lookup`
still finds it. Five are renames in `in use` domains (prompts, ux, voice), so each needs
a `Breaking:` line and the domain repo switches words at its next pass (R5, R6). The
recommending ones are `candidate` in a `draft` domain, so nobody has to switch anything.

## B. Worth a second look (14)

These are weaker cases: the label is understandable, or it is a facet value that is always
read with its facet, or the better word is not obvious. Each would be tested in the next
round's name test (T9) rather than changed now, unless Jonathan prefers otherwise.

| Domain | Label (ID) | Concern | Option |
|---|---|---|---|
| prompts | learning (`learning`) | "a learning" is business jargon and collides with the `learning` domain and machine learning, though the prompts docs say "learnings" often (exactly the J35 trap) | "lesson" (alias) |
| prompts | recording (`recording`, operation) | Reads as recording a trace or transcript, both prompts terms | "memory write" (alias) |
| prompts | supply, framing (operation values) | Invented; "context assembly" and "placement" are what the field says | the aliases, as values |
| prompts | gate (`gate`, response) | Four kinds of gate have entries; the bare value is the shared response | "allow or refuse" (alias) |
| prompts | run course (`run-course`, target) | Invented; read as "a course of runs" | "run continuation" |
| ux | moment (`moment`) | Bare word; the concept is an earned moment of delight | "delight moment" |
| ux | ground (`ground`) | Figure/ground jargon | "page background" |
| ux | wave (`wave`) | Clear only in the catalogue | "tell wave" |
| ux | drift (`drift`) | Model drift, data drift | "design drift" (alias) |
| voice | data, input, use (method and component values) | Bare common nouns; `data` sits beside `real-data`, `synthetic-data`, `others-data` | "data mixing", "conditioning" (alias), "decision use" |
| voice | calibration (`calibration`) | Defined as checking a metric on his data; in ML it usually means probability calibration (recommending has two such terms). voice-research uses its own sense consistently ("calibrated on his data" 8, "metric calibration" 5, the ML sense once) | "metric calibration" (alias) |
| learning | grown-up (`grown-up`) | Sits beside population value `adult`; both mean an adult person | "supporting adult" |
| recommending | start mode, single pick, sequence mode | Invented and inconsistent (one "mode", one not); "mode" again | settle together while the domain is draft |
| taxonomies | neighbours (`boundary`, part) | Clear only with the facet | "boundary" (alias) |

## C. Checked and kept

The rest pass. Some that were checked because they looked risky:

- **Established in the field, so kept** even though short or borrowed: prompts `steer`,
  `harness`, `turn`, `trace`, `replay`, `content-bound approval`; ux `tell`, `slop`,
  `token`, `surface` (Material's sense, J8 veto already); voice `take`, `teacher`,
  `student`, `stance`, `prosody`, `vocoder`; learning `skill`, `item`, `attempt`,
  `interleaving`; recommending `slate`, `propensity`, `examination`, `behaviour policy`,
  `candidate` (the field's word for the scored set, though it shares a spelling with
  the status `candidate`).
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
