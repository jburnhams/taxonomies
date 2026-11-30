# Paired name test for the label audit's group A

**In one line**: six old labels and their proposed replacements, each guessed blind by fresh
readers from three model families, to decide which relabels in
[`../label-audit-2026-11-30.md`](../label-audit-2026-11-30.md) group A are applied.

**Why**: Jonathan chose (2026-11-30, decision card) to name-test the six relabels and apply
only those that win, after review showed the audit's own judgement had proposed two labels
readers had already misread.

## Kit

- [`prompt-old.md`](./prompt-old.md): the six current labels, with one line on each repo
  (facet values carry their question, since raters always see them with it).
- [`prompt-new.md`](./prompt-new.md): the six proposed labels, same layout.
- [`prompt-choice.md`](./prompt-choice.md): each definition with both labels in a seeded
  random order (seed 20261130); the reader picks the one a newcomer would understand.

Each reader family (Claude Opus 5.5 by `claude -p`, GPT-6.2-Astra by `codex exec`, a Gemini
model) answers each prompt in its own fresh session, with no tools and no files, as in
the domains' earlier name tests.

## Rule

Each guess is graded **right** (2), **partly** (1) or **wrong** (0) against the term's
definition and near miss. A new label **wins** if its total over the three readers is
higher than the old label's. On a tie, it wins if at least two of three readers pick it
in the choice prompt. Otherwise the old label stays. The choice prompt is a tie-breaker
only, because readers tend to prefer the longer, more explicit label whatever it says
(reasoning). Grading is by the building agent (Claude), so it is one model's call; each
grade gives its reason in `results.md`.
