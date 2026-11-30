# Recommending stage 1, round 4: revised probes (M9)

**In one line**: four probe drafts that failed round 3's judges on faithfulness are fixed and sent through again, to
fill `small-study`, which is one item short.

**The four items** ([`../../probes/revised.csv`](../../probes/revised.csv)):
- two `small-study` targets, `w09` and `w12`;
- two near misses, `w13` and `w14`.

They are shuffled (seed 114) as `v01`-`v04`, and raters never see [`../../probes/round-4-key.csv`](../../probes/round-4-key.csv).

**How it runs**: the judges' second pass uses [`../../probes/judge-prompt-2.md`](../../probes/judge-prompt-2.md) (seed
122) and writes `probes/judgements/<judge>-2.csv`. Then the raters sort the four items, with seeds 141-143 and the
same commands and rules as round 3.

**Scoring** uses round 3's rule, fixed in advance:
- the shortlist is the drafts that two of the three judges mark faithful and plain;
- `small-study` is filled if a shortlisted target gets it from two of the three raters.
