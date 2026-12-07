# Visual stage 1, round 3: probe results

**In one line**: probe items filled four of the five thin values; `real-photos` reached only 3 of 5, because the
judges rejected five of its drafts for claims their quoted passages did not hold (fixed in [round 4](../round-4/results.md)).
Name tests: "unmeasured claim", "mathematical proof" and "face observation" pass; "proof" failed.

**How it was run**: on omarchy on 2026-12-07, kit `8cf1d17`. Raters and judges: Claude Opus 5.5 (`claude -p`, effort
high), GPT-6.2-Astra (`codex exec`, effort high; the user's `~/.codex/AGENTS.md` is still loaded) and Gemini 3.8 Flash
(Google AI Studio, no settings sent, paid key by Jonathan's choice). Run records in `runs/` and
[`../../probes/runs/`](../../probes/runs/). Judges saw the drafts and passages, never the facets.

## Totals (rule: a probe counts if two of three judges passed it as faithful and plain, and two of three raters gave its value)

| Value | Rounds 1-2 | Probes passed here | Total |
|---|---|---|---|
| `detection` | 2 | 4 | **6**: filled |
| `same-capture` | 4 | 3 | **7**: filled |
| `population-only` | 0 | 6 | **6**: filled |
| `theory` | 1 | 4 | **5**: filled |
| `real-photos` | 0 | 3 | 3: round 4 |

44 of 60 drafts made the shortlist. Agreement on the 60 items, for reference: Fleiss' κ `task` 0.82, `grounding` 0.86,
`evidence` 0.85 ([kappa.txt](./kappa.txt)).

Two probes did not land where written. `d16` (a near miss: do not average portraits taken decades apart) took
`same-capture` from two raters, who read the burst finding it opens with. `d24` (a target: growth norms not fetched)
took `single-image` from all three, as the rule for Open notes says. Neither calls for a new rule.

## Name tests (T9), no definitions shown

Readers: GPT-6.2-Astra and Gemini 3.8 Flash. Scored by the drafting agent (Claude).

| Label | Reading | Result |
|---|---|---|
| unmeasured claim | both: an assertion not checked by measurement | pass |
| proof | both: any evidence that settles a claim, such as a dated original | **fail**, relabelled "mathematical proof" |
| mathematical proof | both: a formal demonstration | pass |
| face observation (single-label) | both: one instance of a face in one photo with what is measured from it | pass |

With rounds 1 and 2's results, every current label has now passed a name test or was watched and kept
(`inferred detail`, round 2).
