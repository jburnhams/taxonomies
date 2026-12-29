# Stanford Vision and Learning Lab, OmniGibson documentation, "Object states"

- **Source**: Stanford Vision and Learning Lab, *OmniGibson* documentation, "Object states", read 2026-12-29.
- **Type**: Software documentation
- **Access**: open (licence not checked)
- **URL**: https://behavior.stanford.edu/omnigibson/object_states.html
- **Read**: Read 2026-12-29 in part, through a web tool that summarises the page and quotes little: the page, through a stored copy of 2026-12-07. Check wording against the page before quoting it.
- **Stored**: no copy kept; the version read is given above.
- **Used in**: [`domains/world/standards.csv`](../../domains/world/standards.csv), [`domains/world/matches.sssom.tsv`](../../domains/world/matches.sssom.tsv)

## What is distinctive

Says in code what "inside", "on top of" and "open" mean for household tasks.

## Notes

- Inside is tested by rays in at least two axes; OnTop by touch and by what lies below.
- Open is true once one joint has passed a threshold. Contains is about particles such as water, not objects.
