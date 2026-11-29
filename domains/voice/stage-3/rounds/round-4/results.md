# Voice stage 3, round 4 (probes for `mixed-data`): results

**In one line**: indicative (M9). All 9 probes are in the area, and the 3 about mixing data
(`gp05`, `gp06`, `gp09`) are unanimous `mixed-data`, which brings it to 6 test items.
Fleiss' κ on the 9: `method` 0.88, `origin` 0.77 (openai-gemini 0.82, 0.83).

Run on omarchy on 2026-11-29 from kit `f7ebf5f`, with answers merged in `b0b5183`.

## Disagreements (claude / openai / gemini → majority)

- `gp02` method: input / preference / input → input (W-D12: each edit becomes a
  preference sentence retrieved beside the examples, so it is given at run time).
- `gp03` origin: real-data / synthetic-data / synthetic-data → synthetic-data (D12: his
  A/B choices on generated clips kept as preference data). To Unsorted in `facets.md`.
- `gp04` origin: real-data / real-data / synthetic-data → real-data (S10: DPO on his
  A/B choices).

`gp03` and `gp04` show an edge the rule does not settle: his choices between two model
outputs. The proposed answer is `real-data` (the `preference-data` entry calls them his),
to be written into the rule and retested in the next round on this facet.
