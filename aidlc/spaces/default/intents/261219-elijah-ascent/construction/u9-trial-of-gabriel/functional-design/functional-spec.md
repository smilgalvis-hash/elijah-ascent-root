# Functional Specification — U9 The Herald's Tower, Gabriel's trial

`elijah-ascent`. `FR6`, `FR7`, `FR10`, `FR13`, `NFR1`, `NFR5`. Stage id `gabriel`.

## The trial

The archangel Gabriel is the herald who brings the message. **The Herald's Tower** is a white and
gold tower rising through the clouds, from its belfries to the summit where Gabriel waits with his
trumpet. His test is one of **ascent and resolve**, and the stage climbs more than it runs.

- **Look**: a blue sky darkening to violet with stars as Elijah climbs, drifting cloud parallax, white
  marble with gold inlay, bronze bells and banners. Palette: sky `#5a8ad8` `#2c3a8c` `#1a1440`,
  marble `#f4f4f8` `#c0c4d4` `#8088a4`, gold `#f0c848` `#a07820`, bell bronze `#b8783a`.
- **Hazards**: **cloud platforms** that drift on fixed paths. **Bell rings**: great bells sound on a
  cycle and send a visible ripple that pushes Elijah 2 pixels outward. **Trumpet springs**:
  horn-shaped pads that launch him into a high jump. Falling past the bottom of a vertical room drops
  him to the previous room. Bells are first met over solid floor; the pit of light begins after.
- **Rooms** (about 12): 1–2 the tower's foot, introducing bells; 3–4 a vertical climb on ladders and
  clouds; 5 the checkpoint in a belfry; 6–7 trumpet springs up a shaft; 8 cloud paths across the open
  sky; 9–10 a vertical climb with bells on both sides; 11 the summit stairs with enemies; 12 the
  chamber gate under the stars.

## Workflows

### W1 — Play the trial

1. The player chooses Gabriel on the stage select, or the engineer opens `?stage=gabriel`.
2. The Herald's Tower begins in room 1 and its stage song plays.
3. The player crosses the rooms in order: bells, ladders and drifting clouds, trumpet springs and the open sky, each hazard first met over safe ground.
4. Dying restarts at the stage start, or at the room-5 checkpoint once passed.
5. The player touches the chamber gate in room 12.
6. Gabriel descends and the battle runs (U6); winning grants Trumpet Call (`trumpet-call`) and clears the trial.

## Enemies

| Type | Health | Behaviour |
|---|---|---|
| `bell-toller` | 3 | A small bell with arms that rings when Elijah is near, sending a short push wave. |
| `scroll-bearer` | 2 | A tiny winged messenger that flies above and drops unrolling scrolls that fall and slide. |
| `lyre-sentry` | 4 | A golden lyre on a stand that plucks three notes, each a slow homing orb, every 150 steps. |

## Gabriel, the Archangel

- **Look**: a 40×48 chibi archangel, taller and more regal than the other two, in white and gold
  armour over a royal-blue robe, with two great wings, a golden circlet over short pale hair, a calm
  stern face with violet eyes, and a **long golden trumpet**. Palette: armour `#f8f4e8` `#d0c8b0`,
  gold `#f0c848` `#a07820`, robe `#2a3c9c` `#18205c`, wings `#ffffff` `#c8d0e8`, eyes `#8a5ad0`,
  outline `#141028`.
- **Power granted**: `trumpet-call`. **Weakness**: `living-coal`.
- **Patterns**:
  - `herald-call`: he lifts the trumpet for 24 steps, the bell of it glowing, then a sonic wave rolls
    along the floor at 3 pixels per step. It is tall, but Elijah can jump it.
  - `spear-of-light`: he rises off screen, a marker shines on the floor for 30 steps, and he plunges
    down at the marker as a spear of light. This happens twice in a row below half health.
  - `summon-heralds`: he raises his hand for 20 steps and two `scroll-bearer`s appear. There are
    never more than two alive.
  - He walks between patterns, always facing Elijah.
- **Weakness reaction** (`trumpet-seared`, 180 steps): the living coal sears the trumpet's mouth.
  It is a reaction pattern like the others': the trumpet smokes and he shakes his stung hand,
  attacking with nothing for the duration.

## Music

`the-heralds-tower`: an original, heroic fanfare theme in E-flat major at 132 bpm with a bright
brass-like `pulse50` lead, `pulse25` harmonies in thirds, a marching `triangle` bass and snare rolls.
It has a 16-bar loop that modulates up a step for its last 4 bars.

## Rules

- **BR9.1** The stage is a C5 definition registered as `gabriel`, playable through `?stage=gabriel`
  (`FR6`).
- **BR9.2** Vertical rooms scroll up (U3) and never require a blind jump: every landing is on screen
  before the jump that reaches it (`FR6`).
- **BR9.3** Gabriel is a C8 definition using U6's framework, with the damage values from U5's
  table (`FR7`, `FR10`).
- **BR9.4** All art, the song and the names are original. Gabriel is the traditional archangel's
  name, and his design here is this game's own (`NFR5`). Sprites keep within 15 colours plus
  transparency (`NFR1`).

## Acceptance criteria

- **AC9.1** `?stage=gabriel` plays from the first room to Gabriel with every room passable by the
  written room-by-room route in the playthrough note and every hazard first met over safe ground
  (fairness judged at human review), as recorded in that note with screenshots of rooms 1, 3, 5, 8 and 12 · `FR6`
- **AC9.2** Defeating Gabriel grants `trumpet-call` and marks the trial cleared · `FR7`
- **AC9.3** With `powers=all`, Living Coal deals 4 and triggers `trumpet-seared`, during which
  he attacks with nothing, and Trumpet Call deals 0 with a ping · `FR10`
- **AC9.4** The stage song plays in the stage and loops cleanly · `FR13`
- **AC9.5** Screenshots of Gabriel's introduction banner and of each of his patterns · `FR7`,
  `NFR1`
- **AC9.6** `node --test` passes, including the stage-definition validity test of AC7.6 · `FR6`
