# Sounds taxonomy: scope

**In one line**: the names and families of sounds and sound actions that Etch stores beside concepts, visual assets and animations, and that apps such as `strata-game` play.

**In plain words**: `domains/pictures/` names *things* (`cow`, `apple`, `door`). This domain names *what a thing sounds like when something happens* (`moo`, `bounce`, `pop`, `walk`, `clink`), so Etch, `strata-game`, `strata-react` and coding agents share one vocabulary instead of inventing ad-hoc action strings.

**Status**: stage 1 started 2026-12-25 (`candidate` entries; no agreement rounds yet). Primary outside source: [Google AudioSet Ontology](https://github.com/audioset/ontology/blob/d417d32bf59c711abb5910fd2f76a0eb44697991/ontology.json) (`d417d32`, pinned in `strata-taxonomy`'s `src/taxonomy/outside.py`).

## Purpose and readers

- **Purpose**: give every stored sound a canonical `sound-action` identifier, a `sound-family` facet, aliases and a link to an outside ontology class where one exists, while keeping all 8 Quake 2 animation actions (`idle`, `walk`, `run`, `attack`, `pain`, `death`, `jump`, `crouch`) valid.
- **Readers**: `jburnhams/strata-etch`, `jburnhams/strata-game`, `jburnhams/strata-react`, `jburnhams/strata-taxonomy`, and coding agents working in them.
- **Owner**: Jonathan Burnhams.

## Stages

| Stage | Covers | Status |
|---|---|---|
| 1. Kernel and action list | the four design terms (`sound`, `sound-action`, `take`, `clip`), the `sound-family` facet (7 values), AudioSet matches, and the starter `wordlists/sound-actions.csv` | started 2026-12-25 (all `candidate`) |
| 2. Rounds and refinement | test `sound-family` on fresh sound requests across games and apps, run agreement and name tests, and adopt approved terms | not started |

## Sound actions list

[`wordlists/sound-actions.csv`](./wordlists/sound-actions.csv) is the machine-readable list that `strata-taxonomy` serves at `GET /api/v1/lists/sound-actions`. Etch reads it to validate and normalise sound actions instead of keeping a hardcoded list. Every non-empty `audioset_id` points at a class in the pinned AudioSet Ontology (`d417d32`).

## Competency questions (stage 1)

1. What is the difference between a `sound`, a `sound-action`, a `take` and a `clip`?
2. Which `sound-family` does an animal call, a footstep, a rubber bounce, a button click, a door creak, a celebratory chime or rain fall into?
3. How do the 8 Quake 2 animation actions (`idle`, `walk`, `run`, `attack`, `pain`, `death`, `jump`, `crouch`) sit inside the wider action list without colliding with animal or physics sounds?
4. When a sound matches an AudioSet Ontology class, which pinned ID is cited, and where AudioSet has no class (such as `merge` or `pickup`), how is that gap recorded?

## Out of scope

- **Speech, voices and TTS evaluation** (`recording-prompt`, `reference-clip`, `diarisation`, `style`): `voice`.
- **Visual assets** (`picture`, `model`, `look`, `subject-group`): `pictures`.
- **Which sound a specific game event chooses**: the calling app (`strata-game`, `strata-react`).

## Neighbours

- **pictures**: concepts (`cow`, `duck`, `apple`, `door`) and visual assets that sounds attach to.
- **voice**: human speech synthesis and recording research; kept separate from object and game sound effects.

## Ending conditions (each stage)

As the other domains (J23 and method v1.1): T1-T6 clean; T7 on a fresh sample of five per value of `sound-family` with at most 3 items Unsorted; T8 Fleiss' κ ≥ 0.6 on `sound-family` across three raters from three model families; T9 at least 80% of preferred labels guessed right; T10 every competency question answered in `changelog.md`; T11 no unmarked synonym or missing facet; no facet added, split or merged in the last round.
