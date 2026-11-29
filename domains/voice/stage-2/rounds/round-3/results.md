# Voice stage 2, round 3 (quoted probes for `jonathan`): results

**In one line**: indicative (M9). The raters put `jonathan` unanimously on 5 of 12 items, and
on none where the item does not say he judges, but only 2 of those 5 are in the area: most
experiment rows were read as being about generation or elicitation. So written probes follow
([`../../probes/`](../../probes/README.md)).

Run on omarchy on 2026-11-29 from kit `5214abd`, with answers merged in `b334485`. Antigravity
updated itself from 1.5.19 to 1.5.20 at the start of the Gemini run (noted in its raw file).

## Scores (all 12 items, `tools/kappa.py`)

| Facet | Unanimous | Fleiss κ | openai-gemini |
|---|---|---|---|
| in_area | 58% | 0.40 | 0.17 |
| component | 92% | 0.90 | 0.85 |
| judge | 75% | 0.74 | 0.62 |
| reference | 83% | 0.83 | 0.87 |

`in_area` is low because OpenAI put every experiment row in the area and the other two put
the ones that choose a teacher, a data amount or an example strategy in `generation` or
`elicitation` (`ep01`, `ep03`, `ep04`, `ep08`, `ep11`), as the prompt's rule says (a method
that produces the voice is generation, even when its paper reports scores). In the area by
majority: `ep05`, `ep06`, `ep07`, `ep09`, `ep10`, `ep12`.

## `jonathan`

- Unanimous: `ep02` (S1), `ep03` (S2), `ep05` (W-D10), `ep11` (W1), `ep12` (D10).
- `ep01`, `ep04`, `ep08` judge: any-judge / any-judge / jonathan → any-judge. These rows
  say "pairwise vs real take" without saying who chooses; Gemini filled in "his" from the
  rest of the design. Not a fault in the value.

## `use`

In the area by majority: `ep05`, `ep09`, `ep12` (with rounds 1-2, 6 items, enough for M3).
