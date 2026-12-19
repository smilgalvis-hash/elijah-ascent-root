# Functional Specification — U7 The Garden Gate, Kerubiel's trial

`elijah-ascent`. `FR6`, `FR7`, `FR10`, `FR13`, `NFR1`, `NFR5`. Stage id `kerubiel`.

## The trial

East of a garden that no one has entered for ages stands a gate kept by a cherub. **The Garden
Gate** climbs through overgrown golden terraces, wind-swept hedges and great turning wheels of light
to the gate itself. Kerubiel's test is one of **wind and footing**.

- **Look**: a dawn sky from peach to pale gold with layered parallax hills. Tiles are golden-green
  hedges, white stone terraces with moss, fruit trees, and great bronze wheels.
  Palette: greens `#2e6a3a` `#5ea24a` `#a8d860`, gold `#e8c050`, stone `#e8e4d8` `#a8a090`, sky
  `#f8c8a0` `#fde8b8`.
- **Hazards**: **gust zones**, marked by drifting leaves, push Elijah 0.75 pixels per step
  sideways. **Wheel platforms** rotate along a circle, carrying him. **Thorn hedges** (`^`) and gaps
  above the pit of light.
- **Rooms** (about 12): 1–3 terraces introducing gusts over safe ground; 4 a ladder up through a
  hedge; 5 the checkpoint, under the first great wheel; 6–8 wheel platforms over gaps, with gusts
  from the right; 9 a vertical hedge climb against downward wind; 10–11 a gauntlet of all three
  enemies; 12 the chamber gate.

## Workflows

### W1 — Play the trial

1. The player chooses Kerubiel on the stage select, or the engineer opens `?stage=kerubiel`.
2. The Garden Gate begins in room 1 and its stage song plays.
3. The player crosses the rooms in order: terraces of gusts, wheel platforms over gaps and a hedge climb against the wind, each hazard first met over safe ground.
4. Dying restarts at the stage start, or at the room-5 checkpoint once passed.
5. The player touches the chamber gate in room 12.
6. Kerubiel descends and the battle runs (U6); winning grants Whirlwind (`whirlwind`) and clears the trial.

## Enemies

| Type | Health | Behaviour |
|---|---|---|
| `wheeling` | 2 | A small bronze ring with one friendly eye that rolls along the floor, reversing at walls and ledges, and hops a 16-pixel step. |
| `thornsprite` | 1 | A bud in a hedge that opens every 90 steps and spits three thorns in a fan. |
| `bellows-bloom` | 3 | A huge flower that inhales (pulling Elijah 0.5 pixels per step toward it for 60 steps), then exhales a gust that pushes him away. |

## Kerubiel, the Cherub

- **Look**: a 40×40 chibi cherub with four wings (two raised, two folded downward), a round, solemn
  face with gold eyes, bronze armour over a green robe, standing on **two spinning wheels of light**
  instead of feet. Palette: bronze `#b07830` `#e0a850`, robe `#3a8a4a`, wings `#f4f0e0` `#c8c0b0`,
  wheel light `#fff4a0`, outline `#24301c`.
- **Power granted**: `whirlwind`. **Weakness**: `trumpet-call`.
- **Patterns**:
  - `whirlwind-dash`: wheels rev for 24 steps with rising sparks, then he crosses the room at 4 pixels
    per step on the ground, rebounding off the wall once.
  - `wheel-throw`: he raises a wheel for 20 steps, then throws it in an arc toward Elijah's position.
    It bounces once and returns.
  - `gale`: he spreads all four wings for 30 steps, then a gust pushes Elijah toward the far wall for
    90 steps while three leaf-blades drift across at head, chest and foot height, with a gap to jump.
  - Below half health, `whirlwind-dash` is followed immediately by `wheel-throw`.
- **Weakness reaction** (`grounded`, 120 steps): the trumpet's sound stops his wheels. They crack
  and go dark, he drops to the floor, unable to dash, and his wings flap uselessly.

## Music

`the-garden-gate`: an original, bright, bouncy theme in G major at 140 bpm with a flute-like
`pulse25` lead and echo, a `pulse12` counter-melody, a walking `triangle` bass and light drums. It
has a 16-bar loop with a lifting B section.

## Rules

- **BR7.1** The stage is a C5 definition registered as `kerubiel`, playable through
  `?stage=kerubiel` (`FR6`).
- **BR7.2** Every hazard and enemy appears first where failing is safe, before it appears over a gap
  (`FR6`).
- **BR7.3** Kerubiel is a C8 definition using U6's framework, with the patterns, damage and reaction
  above, and the damage values from U5's table (`FR7`, `FR10`).
- **BR7.4** All art, the song and the names are original (`NFR5`). Sprites keep within 15 colours
  plus transparency (`NFR1`).

## Acceptance criteria

- **AC7.1** `?stage=kerubiel` plays from the first room to Kerubiel with every room passable by the
  written room-by-room route in the playthrough note and every hazard first met over safe ground
  (fairness judged at human review), as recorded in that note with screenshots of rooms 1, 5, 7, 9 and 12 · `FR6`
- **AC7.2** Defeating Kerubiel grants `whirlwind` and marks the trial cleared · `FR7`
- **AC7.3** With `?stage=kerubiel&powers=all`, Trumpet Call deals 4 and triggers `grounded`, and
  Whirlwind deals 0 with a ping · `FR10`
- **AC7.4** The stage song plays in the stage and loops cleanly · `FR13`
- **AC7.5** Screenshots of Kerubiel's introduction banner and of each of his patterns · `FR7`,
  `NFR1`
- **AC7.6** `node --test` passes, including a test that the stage definition is valid: every row 16
  characters wide, every room 14 rows tall, every exit naming an existing room and every spawn type
  defined · `FR6`
