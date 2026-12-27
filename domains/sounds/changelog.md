# Sounds taxonomy: changelog

## 2026-12-27 (add `burp`)

**Add `burp` to `wordlists/sound-actions.csv`** (branch `claude/project-thread-jrxoyv`). **add**, nothing breaking.
In `vocalisation`, matched to "Burping, eructation" in the pinned Google AudioSet Ontology (`d417d32`, `audioset:m/03q5_w`, read there), alias `belch`.
Asked for by strata-game's Potion Shop, whose sound for it Etch refused. Its other refused sounds were given words already in the list.

## 2026-12-26 (add `boo` and `snore`)

**Add `boo` and `snore` to `wordlists/sound-actions.csv`** (branch `feat/sound-actions-boo-snore`). **add**, nothing breaking.
Both sit in `vocalisation` with pinned Google AudioSet Ontology (`d417d32`) matches: `boo` (`audioset:m/04v5dt`, aliases `booing`, `jeer`)
and `snore` (`audioset:m/01d3sd`, alias `snoring`).

## 2026-12-25 (initial sounds domain)

**New `sounds` domain and starter `sound-actions.csv` wordlist** (branch `feat/sounds-domain`). **add**, nothing breaking.
`scope.md`, `facets.md` (`sound-family`, 7 values), `glossary.md` (11 `candidate` entries), `matches.sssom.tsv` (matched against
Google AudioSet Ontology `d417d32`), and `wordlists/sound-actions.csv` (covering all 8 Quake 2 animation actions plus animal calls,
locomotion, physics impacts, interactions, mechanisms, music cues and nature sounds). No agreement rounds yet. Proposed by: Antigravity.
