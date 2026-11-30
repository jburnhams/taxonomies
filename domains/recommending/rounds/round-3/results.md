# Recommending stage 1, round 3: probe results

**In one line**: `records` now has enough items: 5 new probes landed on it, so it has 8 across rounds 1-3.
`small-study` is still one short, at 4 of the 5 it needs. Its two shortlisted targets landed. The other two failed the
judges on faithfulness, so I fixed and resent them (round 4).

**How it was run**:
- On omarchy on 2026-11-30, answers `0b82090`.
- Raters as in round 2, with Gemini 3.8 Flash through strata-models. The paid Gemini key cost $0.43, including one
  run that hit its token cap and produced no answers.
- Agreement on the 24 items, for reference only: Fleiss' κ is 0.90 for area, 0.84 for use and 1.00 for evidence
  ([kappa.txt](./kappa.txt)).

## The judges' shortlist (rule fixed in advance; [`../../probes/judgements/`](../../probes/judgements/))

A draft made the shortlist when two of the three judges marked it both faithful and plain. 9 of the 16 drafts did:
`d01`-`d04`, `d06`-`d08`, `d10` and `d11`.

Seven drafts failed, most of them on faithfulness:
- `d05`, `d13`, `d14`, `d15`, `d16`: the draft carried a claim that is in the repo but not in the quoted passage.
- `d09`: it mentioned motivation, which the quoted passage leaves out.
- `d12`: it said "40-minute", where the passage says only "one session".

Claude drafted these. The fault is in which passages were quoted, not in the judges.

## Where the probes landed (majority, M5)

| Probe | Written for | Shortlisted | area | evidence | Result |
|---|---|---|---|---|---|
| `d01` KuaiRand's random exposures | records | yes | records (3/3) | offline-data | passes |
| `d02` xAPI statements | records | yes | records (3/3) | account | passes |
| `d03` Caliper's missing offer event | records | yes | records (3/3) | account | passes |
| `d04` what MovieLens holds | records | yes | records (3/3) | offline-data | passes |
| `q07` the nightly snapshot job (quoted) | (none) | quoted | records (3/3) | proposal | counts for records |
| `d06` click weighting (near miss) | next to records | yes | signals | formal argument (`theory`) | passes |
| `d07` ICO minimisation (near miss) | next to records | yes | governance | account | passes |
| `d08` uniform random slice (near miss) | next to records | yes | evaluation | proposal | passes |
| `d10` 38-person eye-tracking study | small-study | yes | signals | small-study (3/3) | passes |
| `d11` MMR's five-person pilot | small-study | yes | selection | small-study (3/3) | passes |

**Drafts that did not count**: the drafts off the shortlist also landed where they were written to, every time. The
targets `d09` and `d12` both came out as `small-study`. The near misses went to `offline-data`, `simulation` and
`live-test`, and `d15` went to `records` on `area`. None of these count, under the rule.

The seven other quoted items took `prediction`, `evaluation`, `exploration` and `selection`, all as `proposal`.

## Totals across rounds 1-3

| Value | Rounds 1-2 | Probes passed | Total |
|---|---|---|---|
| `records` | 3 | 5 | **8**: filled |
| `small-study` | 2 | 2 | **4**: one short |

## Next

Round 4 sends four fixed drafts back through the judges and the raters:
- `d09` and `d12`, the two `small-study` targets, each now with a fuller passage or without the extra detail;
- `d13` and `d14`, two of the near misses, to keep half the set as near misses.

`small-study` is filled if one of the two targets makes the shortlist and lands on it.
