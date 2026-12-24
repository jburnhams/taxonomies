# Taxonomies taxonomy: changelog

Every change as a named operation (spec G4), newest day first. The approving agent is
named on each line (G1); Jonathan can reverse any of them.

## 2026-12-24

- **redefine** (clarified, non-breaking) six terms whose definitions named another of our terms in its everyday sense (T4).
  Five gain no parent, because "an owner is a role" is a statement about its Kind, which the entry already records:
  `owner` ("a person"), `rater` ("a participant, either a model or a person"), `revision-pass` ("a pass"), `status`
  ("a state") and `alias-drift` ("a tendency"). `adoption` is now "an operation", with that parent recorded: `operation`
  already lists adopt, and `change` here is a part of a taxonomy. Proposed by: Claude. Approved by: Claude (J8).

## 2026-11-27

- **redefine** `request`: a `term-request` issue in this repo, not a record in a domain repo's file (Jonathan chose issues for J27). Approved by: Claude (G1).
- **add** `term-backlog` and `revision-pass` as `candidate` terms, for method v1.1 M8
  (proposed, J33): each stage keeps a backlog of opened concepts and revises earlier
  entries by named operations. Proposed by: Claude, after Jonathan asked for it.
- **add** `request` and `breaking-operation` as `candidate` (concepts of the proposed
  growth flow, `design/growth.md`; the Vocabulary rule asks for an entry rather than a new
  word). Proposed by: Claude; approval waits for J27-J30.

## 2026-11-26

- **adopt** the domain (process step 10): all 57 terms `approved`, `scope.md` status
  `in use`, after round 3 passed `check` (Fleiss' κ 0.73, non-Claude pair 0.75) and the
  ending conditions held (table in `scope.md`). Approved by: Claude (G1), on Jonathan's
  choice to adopt on the retest; Jonathan can veto.
- **record** Jonathan's choice of facet set A (`part`, `stage`, `check`) on the decision card, process step 4. By: Jonathan.
- **redefine** `script`: Related `mechanical-check` added (T11 review). Approved by: Claude (G1).
- **redefine** `script` (a closed list of what the repo's scripts check today) and
  `judgement` (whatever no stored script checks), after round 2 failed on `check`.
  **rename** `boundary` to "neighbours" (ID kept, N6) after the name test. Approved by:
  Claude (G1); T1-T6 clean apart from two listed plural flags.
- **redefine** `script`, `judgement`, `owner-decision` after round 1 (all four splits
  were on `check`): every condition must be testable for `script`, a purpose clause is
  not a condition, and a decision adding a step Jonathan decides takes the check of the
  work. Approved by: Claude (G1); T1-T6 clean apart from the listed `alias` flag.
- **redefine** `framing`, `building`, `testing`, `governing` (scope notes say which
  items take each stage, after the bare-facet test); **add** the seven values of facet
  `part` (`purpose`, `boundary`, `structure`, `naming`, `meaning`, `evidence`, `change`)
  and the three of facet `check` (`script`, `judgement`, `owner-decision`), all
  `candidate`; **move** `thing`, `property`, `role`, `happening` out of the facets (facet
  `kind` retired: it sorted concepts, and this domain's items are rules). Facet set A is
  proposed to Jonathan with two alternatives in `facets.md`. Approved by: Claude (G1),
  T1-T6 clean apart from the listed `alias` flag.
- **add** `scope.md` rewritten for the full process (items are the method's rules,
  steps, fields and decisions; twelve competency questions; ending conditions), 106
  items drawn by `sample.py` into `samples.md`, `harvest.md`, and the round-1 kit.
  Proposed by: Claude, at Jonathan's request ("put the taxonomies taxonomy through full
  process").
- **add** the domain: `scope.md` (status `draft`), facets `kind` and `stage`, and 47
  candidate terms drafted from `design/spec.md` and `design/process.md`, so the method's
  own words are written down the way it asks of every domain, and the explorer site has
  the method as its first taxonomy. No sample, harvest or round yet. Proposed by: Claude.
