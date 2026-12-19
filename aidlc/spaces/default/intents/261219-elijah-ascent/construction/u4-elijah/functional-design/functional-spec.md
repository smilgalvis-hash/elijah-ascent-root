# Functional Specification — U4 Elijah and the Light Bolt

`elijah-ascent`. `FR3`, `FR4`, `FR5`, `FR14`, `NFR1`, `NFR5`, `NFR6`.

## How it works now

U3's test stage is played by a placeholder box.

## Who Elijah is

A young prophet, about 2½ heads tall: a chibi, anime-styled 16-bit sprite on a 24×32 frame, of which
the body fills about 20×24. He is drawn by hand as C3 pixel data.

- **Head**: big, about 12 pixels tall. Tousled auburn hair with one cowlick that bounces when he
  lands. Large blue anime eyes with a white highlight, and a small determined smile.
- **Body**: a white tunic with gold trim at the collar and hem, and a short **crimson mantle**
  (cloak) that trails behind him when running and lifts when jumping. A brown sash, and wrapped
  sandal-boots.
- **Hands**: bare, and they **glow gold** while he charges and when a bolt leaves them. He fires from
  an outstretched open palm, never from a cannon or a gun. He wears no helmet (`NFR5`).
- **Palette** (15 colours plus transparency): outline `#2a1830`; skin `#f6cca4` and `#d8946c`; hair
  `#b4502c` and `#6c2818`; eyes `#3a6ad0` and `#ffffff`; tunic `#f8f2e4` and `#c4b49c`; gold `#f2c440`
  and `#b08020`; mantle `#c02c40` and `#741a2c`; sash and boots `#7a4a2a`; glow `#fff6a8`.
- **When he wears a power**, the tunic and mantle colours swap to that power's palette (U5).

## Frames and animations

`idle` (2 frames: one with a blink once every 3 s), `run` (4 frames, mantle flowing), `jump-up`,
`fall`, `land` (1 frame, 4 steps, cowlick bounce), `climb` (2 frames), `hurt`, and a `-fire` variant
of `idle`, `run`, `jump-up`, `fall` and `climb` with the palm outstretched. `appear`: a 12-step flash
of golden light in which he takes form at the start of a stage and after a retry. `vanish`: the same,
reversed, after an angel is defeated.

## Workflows

### W1 — Run, jump and shoot

1. The engineer opens `?stage=test`. Elijah appears in a flash of light.
2. Left and right run, and he turns instantly. Z jumps: a tap is a short hop and holding it is a
   full jump. Up and down on a ladder climb.
3. X fires a Light Bolt from his hand in the direction he faces, with the `-fire` pose held 15 steps.
4. Holding X for 40 steps glows his hands and plays `charge`. At 80 steps the glow pulses brighter.
   Releasing fires a medium or a Great Bolt with `charged-fire`.
5. An enemy touching him knocks him back, flashes him for 90 steps and removes health.

## Rules

- **BR4.1** **Movement in pixels per step**: run speed 1.5, with no acceleration and no slide. Jump
  speed −5.0, gravity 0.25 and maximum fall speed 7.0. Releasing jump while rising sets vertical speed
  to −1.0 if it is faster upward than that. Climb speed 1.0 (`FR3`).
- **BR4.2** **A forgiving jump**: a jump pressed up to 4 steps before landing is buffered, and a jump
  up to 4 steps after walking off a ledge still works (`FR3`, `NFR6`).
- **BR4.3** **Light Bolt** (`light-bolt`): a 8×6 gold-white orb at 4.5 pixels per step, at most
  three on screen, and 1 damage. A medium bolt (charged 40 steps) is 12×10 for 2 damage. A Great
  Bolt (charged 80 steps) is 20×16 for 3 damage and passes through any enemy it kills. Bolts leave
  the screen and disappear (`FR4`).
- **BR4.4** **Hurt**: contact or a projectile removes its damage from 28 health, knocks him back 1.0
  pixels per step for 18 steps with control lost, then gives 90 steps of blinking invulnerability.
  At 0 health he bursts into 8 glowing orbs flying outwards, `die` plays, and U3's retry runs (`FR5`).
- **BR4.5** **Sounds**: `fire`, `charge`, `charged-fire`, `hurt`, `land` and `die` at their moments
  (`FR14`).
- **BR4.6** **Pure physics**: the movement step, jump buffer and coyote time, charge timing and hurt
  state are pure functions of state and input, tested with `node --test` (`FR3`).
- **BR4.7** **The look is his own**: the sprite follows *Who Elijah is*. Each frame reads clearly as
  Elijah at 1× scale against both a light and a dark tile background (`NFR1`, `NFR5`).

## Acceptance criteria

- **AC4.1** A tapped jump peaks lower than a held jump, and a full jump clears 3 tiles (48 px) but
  not 4 · `FR3`
- **AC4.2** A jump pressed 3 steps before landing happens on landing · `FR3`
- **AC4.3** A fourth bolt cannot be fired while three are on screen · `FR4`
- **AC4.4** Holding fire 80 steps and releasing fires a Great Bolt that kills a 2-health enemy and
  continues · `FR4`
- **AC4.5** Screenshots at 3× show Elijah idle, running, jumping-and-firing and charging on the test
  stage, legible as a short, cute, anime-styled hero with a crimson mantle and glowing hands · `NFR1`,
  `NFR5`
- **AC4.6** Losing all health plays the burst and restarts at the checkpoint · `FR5`
- **AC4.7** `node --test` passes · `FR3`
- **AC4.8** On `?stage=test`, Elijah lands on, rides and jumps from the moving platform, and the push
  zone and launch pad move him without passing through a wall · `FR6`
