# Functional Specification — U8 The Burning Altar, Seraphiel's trial

`elijah-ascent`. `FR6`, `FR7`, `FR10`, `FR13`, `NFR1`, `NFR5`. Stage id `seraphiel`.

## The trial

A seraph is "a burning one". **The Burning Altar** descends into a temple of fire to the great altar
where coals never go out. Seraphiel's test is one of **timing and nerve**.

- **Look**: deep crimson and black halls, columns of carved gold, censers swinging on chains, rivers
  of molten light below, and embers drifting upward in the parallax. Palette: dark `#1c0c14`
  `#401824`, crimson `#8c1c24`, flame `#e85020` `#f8a030` `#fff0a0`, gold `#d8a838` `#8a6420`.
- **Hazards**: **fire jets** from the floor and ceiling on a visible 3-beat rhythm, with a flicker
  for 30 steps before each burst. **Coal platforms** sink slowly while stood on and rise back when
  left. **Molten light** below (`~`). **Swinging censers** are platforms on pendulums.
- **Rooms** (about 12): 1–2 jets on safe floor; 3 a drop down a shaft between jets; 4 sinking coal
  platforms over molten light; 5 the checkpoint before the inner sanctum; 6–7 censer swings; 8 a
  rhythm corridor of alternating jets; 9 a climb up sinking coals; 10–11 enemies with jets; 12 the
  chamber gate.

## Workflows

### W1 — Play the trial

1. The player chooses Seraphiel on the stage select, or the engineer opens `?stage=seraphiel`.
2. The Burning Altar begins in room 1 and its stage song plays.
3. The player crosses the rooms in order: flame jets, sinking coal platforms over molten light and swinging censers, each hazard first met over safe ground.
4. Dying restarts at the stage start, or at the room-5 checkpoint once passed.
5. The player touches the chamber gate in room 12.
6. Seraphiel descends and the battle runs (U6); winning grants Living Coal (`living-coal`) and clears the trial.

## Enemies

| Type | Health | Behaviour |
|---|---|---|
| `ember-wisp` | 1 | A tiny flame with eyes that drifts in a sine wave toward Elijah. |
| `censer-keeper` | 3 | A small robed figure swinging a censer that throws a falling spark every 120 steps. |
| `coal-hopper` | 2 | A coal that hops toward Elijah in arcs and leaves a burning spot for 60 steps where it lands. |

## Seraphiel, the Seraph

- **Look**: a 40×48 chibi seraph wreathed in flame, with **six wings**: two cover the face (only
  glowing white eyes show between their feathers), two cover the feet, and two spread to fly.
  Feathers shade from gold to orange to crimson. Palette: flame `#fff0a0` `#f8a030` `#e85020`
  `#a01c20`, robe `#f8f0e8` `#d0c4b0`, eyes `#ffffff`, outline `#2c0c10`.
- **Power granted**: `living-coal`. **Weakness**: `whirlwind`.
- **Patterns**:
  - `coal-rain`: the face-wings part, showing a brighter glow for 24 steps, then five coals fall from
    the ceiling at marked positions, with a gap Elijah can stand in.
  - `wing-sweep`: Seraphiel hovers to one side and flares for 20 steps, then sweeps across the room
    at head height and at floor height alternately, and Elijah jumps or stays low accordingly.
  - `holy-cry`: Seraphiel rises to the top centre, the six wings open in a burst, and two expanding
    rings of fire with a gap in each roll outward along the floor.
  - Seraphiel always flies. Contact with the flames hurts.
- **Weakness reaction** (`wings-folded`, 120 steps): the whirlwind blows the flames out. The fire
  dies to smoke, the wings fold, Seraphiel drops to the floor, grey and dim, and cannot attack, then
  flares back to life.

## Music

`the-burning-altar`: an original, driving theme in D minor at 156 bpm with a `sawtooth` lead,
`pulse50` power chords, a pulsing octave `triangle` bass and heavy drums. It has a 16-bar loop with a
half-time bridge.

## Rules

- **BR8.1** The stage is a C5 definition registered as `seraphiel`, playable through
  `?stage=seraphiel` (`FR6`).
- **BR8.2** Fire jets are deterministic, and their rhythm is readable from the flicker alone,
  without sound (`FR6`).
- **BR8.3** Seraphiel is a C8 definition using U6's framework, with the damage values from U5's
  table (`FR7`, `FR10`).
- **BR8.4** All art, the song and the names are original (`NFR5`). Sprites keep within 15 colours
  plus transparency (`NFR1`).

## Acceptance criteria

- **AC8.1** `?stage=seraphiel` plays from the first room to Seraphiel with every room passable by
  the written room-by-room route in the playthrough note and every hazard first met over safe ground
  (fairness judged at human review), as recorded in that note with screenshots of rooms 1, 4, 5, 8 and 12 ·
  `FR6`
- **AC8.2** Defeating Seraphiel grants `living-coal` and marks the trial cleared · `FR7`
- **AC8.3** With `powers=all`, Whirlwind deals 4 and triggers `wings-folded`, and Living Coal deals 0
  with a ping · `FR10`
- **AC8.4** The stage song plays in the stage and loops cleanly · `FR13`
- **AC8.5** Screenshots of Seraphiel's introduction banner and of each of the patterns · `FR7`,
  `NFR1`
- **AC8.6** `node --test` passes, including the stage-definition validity test of AC7.6 · `FR6`
