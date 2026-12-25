# Sounds taxonomy: glossary

**In one line**: four design terms for storing sounds beside visual assets and animations, and the seven values of the `sound-family` facet.

**In plain words**: use these heading words when talking about Etch's sound library and `strata-game`'s audio triggers. Everything is `candidate` until stage 1 passes its rounds (spec G3), and the entry format is [`design/spec.md` §4](../../design/spec.md#4-glossarymd).

**Status**: started 2026-12-25; 11 `candidate` entries; no agreement rounds yet.

## Core terms

### sound (`sound`)

- **Definition**: A sound is a recorded audio file stored in Etch for a concept and an event.
- **Scope**: Includes sound effects and animal calls linked to a concept, an optional visual asset, an animation clip and a timing offset. Excludes spoken lessons and TTS research takes in `voice`.
- **Example**: `cow` with action `moo` stored as a SHA-256 WAV file in Etch.
- **Near miss**: A `voice` `take`: a take is a recording of a person reading a `recording-prompt` for speech research.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: `strata-etch` `sounds` table design (2026-12-25), separated from the visual `assets` table.
- **History**: 2026-12-25 added (`candidate`).

### sound action (`sound-action`)

- **Definition**: A sound action is an event name that says when a sound plays for a concept.
- **Scope**: Includes canonical entries in `wordlists/sound-actions.csv` such as `moo`, `bounce`, `pop`, `walk` and `death`. Excludes the concept name itself (`cow`, `apple`) and arbitrary file names.
- **Example**: `bounce` on a ball or `quack` on a duck.
- **Near miss**: A `clip`: a clip is an animation stored inside a model or sprite sheet, whereas one sound action can fire during different clips or with no clip at all.
- **Kind**: happening
- **Status**: candidate
- **Warrant**: `strata-etch` sound action vocabulary replacing Quake 2's fixed eight-action list.
- **History**: 2026-12-25 added (`candidate`).

### take (`take`)

- **Definition**: A take is a sound stored as an alternative recording for the same concept and event.
- **Scope**: Includes multiple approved WAV recordings of one action so games can rotate or pick among them. Excludes separate actions or different timing offsets.
- **Example**: Two different approved `moo` recordings for `cow`, one marked preferred.
- **Near miss**: A `sound-action`: two takes share the same action rather than introducing a second action name.
- **Kind**: thing
- **Broader**: `sound`
- **Status**: candidate
- **Warrant**: `strata-etch` `solid/sounds.py` `takes()` rotating alternatives at the same timestamp.
- **History**: 2026-12-25 added (`candidate`).

### clip (`clip`)

- **Definition**: A clip is a named animation sequence on a visual asset that a sound can be timed against.
- **Scope**: Includes 3D skeletal or morph animation names in a glTF file (such as `Gallop`) and 2D sprite animation clip names. Excludes the audio file itself.
- **Example**: Attaching a hoofbeat sound at `at: 0.2` seconds inside the `Gallop` clip on a horse model.
- **Near miss**: A `sound`: a clip belongs to the visual animation and can trigger zero, one or several sounds.
- **Kind**: thing
- **Status**: candidate
- **Warrant**: `strata-etch` `sounds.clip` link matching animations to audio offsets.
- **History**: 2026-12-25 added (`candidate`).

## Sound family facet values

### vocalisation (`vocalisation`)

- **Definition**: A vocalisation is a sound action made by the voice, mouth or breath of a living creature.
- **Scope**: Includes animal calls (`moo`, `quack`, `bark`, `roar`), insect buzzes, human laughter, cheers, cries, coughs, sneezes, chewing and expressive reactions (`pain`, `death`). Excludes footsteps and mechanical horns.
- **Example**: `moo` for a cow, `quack` for a duck, `laugh` for a character.
- **Near miss**: `locomotion`: footsteps and flapping wings belong to `locomotion`, not `vocalisation`.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Human sounds` (`/m/0dgw9r`) and `Animal` (`/m/0jbk`) branches.
- **History**: 2026-12-25 added (`candidate`).

### locomotion (`locomotion`)

- **Definition**: A locomotion is a sound action produced by a body or object moving across ground, water or air.
- **Scope**: Includes `idle`, `walk`, `run`, `jump`, `land`, `crouch`, `swim`, `flap`, `roll` and `slide`. Excludes vocal calls made while moving.
- **Example**: `walk` footsteps, `flap` wings, `roll` across a wooden floor.
- **Near miss**: `impact`: a sudden collision or rebound (`bounce`, `thud`, `crash`) belongs to `impact` rather than continuous travel.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Human locomotion` (`/m/0bpl036`) and movement classes.
- **History**: 2026-12-25 added (`candidate`).

### impact (`impact`)

- **Definition**: An impact is a sound action caused by a collision, burst, break or surface contact event.
- **Scope**: Includes `bounce`, `pop`, `thud`, `tap`, `knock`, `slap`, `clink`, `clatter`, `crash`, `shatter`, `break`, `snap`, `crunch`, `squish`, `splash`, `explode` and `whoosh`. Excludes continuous vehicle engines and musical chimes.
- **Example**: A fruit bouncing off a playpen wall (`bounce`) or popping into the next tier (`pop`).
- **Near miss**: `interaction`: intentional gameplay verbs such as `merge`, `pickup` or `open` belong to `interaction`, even when accompanied by a short cue.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Generic impact sounds` (`/t/dd00099`), `Explosion` (`/m/014zdl`) and `Liquid` (`/m/04k94`).
- **History**: 2026-12-25 added (`candidate`).

### interaction (`interaction`)

- **Definition**: An interaction is a sound action triggered by an intentional tool use, object handling or gameplay event.
- **Scope**: Includes `merge`, `drop`, `pickup`, `throw`, `open`, `close`, `creak`, `scratch`, `scrape`, `shake`, `spin`, `pour`, `stir`, `chop`, `attack`, `hit`, `block`, `fire` and `reload`. Excludes purely involuntary vocalisations and ambient weather.
- **Example**: `merge` when two matching toys combine, or `open` on a wooden door.
- **Near miss**: `impact`: a passive bounce against a wall is `impact`, whereas a player-initiated `throw`, `pickup` or `merge` is `interaction`.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: Gameplay and interaction events needed across `strata-etch` and `strata-game`.
- **History**: 2026-12-25 added (`candidate`).

### mechanism (`mechanism`)

- **Definition**: A mechanism is a sound action generated by a machine, vehicle, alarm or mechanical device.
- **Scope**: Includes `engine`, `rev`, `brake`, `horn`, `siren`, `bell`, `click`, `tick`, `ratchet`, `whir`, `beep` and `buzzer`. Excludes musical instruments and animal calls.
- **Example**: A car `horn`, a clock `tick`, a bicycle `bell`.
- **Near miss**: `music`: a melodic `chime` or `jingle` used as a score cue belongs to `music`.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Vehicle` (`/m/07yv9`), `Engine` (`/m/02mk9`), `Alarm` (`/m/07pp_mv`) and `Mechanisms` (`/t/dd00077`).
- **History**: 2026-12-25 added (`candidate`).

### music (`music`)

- **Definition**: A music is a sound action made of pitched tones, instruments or celebratory musical cues.
- **Scope**: Includes `chime`, `note`, `drum`, `sing`, `jingle`, `celebrate` and `fanfare`. Excludes mechanical alarms and animal vocalisations.
- **Example**: A bright `chime` on a match or a short `fanfare` when reaching the biggest animal.
- **Near miss**: `mechanism`: a non-musical `buzzer` or `siren` warning belongs to `mechanism`.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Music` (`/m/04rlf`) branch.
- **History**: 2026-12-25 added (`candidate`).

### nature (`nature`)

- **Definition**: A nature is a sound action produced by weather, water, fire or the acoustic environment.
- **Scope**: Includes `wind`, `rain`, `thunder`, `drip`, `sizzle`, `crackle`, `rustle`, `rumble` and `hum`. Excludes animal calls (`vocalisation`).
- **Example**: Soft `rain` or a `drip` from a tap.
- **Near miss**: `vocalisation`: an animal calling outdoors is `vocalisation`, not `nature`.
- **Kind**: happening
- **Facet**: `sound-family`
- **Broader**: `sound-action`
- **Status**: candidate
- **Warrant**: AudioSet Ontology `Natural sounds` (`/m/059j3w`) branch.
- **History**: 2026-12-25 added (`candidate`).
