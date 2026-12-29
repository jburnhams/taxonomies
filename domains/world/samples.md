# World taxonomy: samples

**In one line**: the 172 items stage 1 is built from and will be tested on, drawn before any was sorted (process step 2, M2).

**In plain words**: an *item* is one sentence that a description of a game world has to be able to hold, such as "a
footpath 4 m wide joins the square to the clock" or "Ceramic Mug is on top of table-4201". The build items are sorted to
find the questions; the rest stay unread until a round.

Drawn by [`sample.py`](./sample.py) (seed 20261229) into [`items-all.csv`](./items-all.csv) from public files only, with
this repo at `3948d78`, strata-game at `facaae0` and strata-python at `8cda177`:

| Pool | Items | What |
|---|---|---|
| `data` | 83 | Market World as strata-game builds it ([`market-world.json`](./market-world.json)), one sentence for each kind of record |
| `kind` | 319 | typical facts from `data/world/`: parts, and things with a recorded use |
| `design` | 98 | points of `design/strataville.md` and strata-game's `docs/world-plan.md`, and docstrings of the shared code |
| `standard` | 58 | terms of seven outside standards, in our words ([`standards.csv`](./standards.csv)) |

The pools are dealt in turn, so each set takes a quarter from each. Sets: build `b01`-`b60`, bare-facet test `t01`-`t12`,
round 1 `r01`-`r50`, held out `h01`-`h50`. Fifty is over five for each of the eight values of the largest facet (M3).

**The draw was changed twice before any item was sorted**, after reading the build and `t` items: sections about building
the software were cut, the picture words with only a size (a sneeze, a black square) were dropped, and OpenStreetMap's road
classes were added so that the large end is covered. The `r` and `h` items were
not read as drawn, though the drafter wrote the sentences of the `standard` pool and so had seen those.

**What the draw is short of**: nothing in the build items is a playthrough fact or a state, because our public text says
little about play yet. Those values need probe items (M9) after round 1.

**Private notes**: learning-research's StrataVille notes are counted in the [harvest](./harvest.md) and never quoted.
