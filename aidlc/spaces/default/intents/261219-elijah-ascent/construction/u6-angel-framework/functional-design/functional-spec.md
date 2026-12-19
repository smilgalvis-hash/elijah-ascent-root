# Functional Specification — U6 Angel battle framework

`elijah-ascent`. `FR7`, `FR8`, `FR10`. Owns contract C8.

## How it works now

U3's chamber gate leads into an empty room. Weapons and the damage table exist (U5).

## Workflows

### W1 — Fight an angel

1. Elijah passes the chamber gate. The stage song stops.
2. **Introduction**: light gathers at the chamber's centre, the angel descends into it and strikes a
   pose. Its name and title type out in a banner ("KERUBIEL — CHERUB OF THE GARDEN GATE"). Its health
   bar fills segment by segment. The battle song starts. Elijah cannot move during
   the introduction (about 3 s).
3. **Battle**: the angel's health bar (28) stands beside Elijah's. The angel runs its patterns,
   flashes white for 4 steps and plays `hit-angel` when hit, and is invulnerable for 30 steps after any hit.
4. **Weakness**: a weakness hit (C7 `reaction`) plays the angel's `weaknessReaction` pattern for its
   duration.
5. **Defeat**: at 0 health the angel freezes, flashes, and its light bursts outward in rings while
   `angel-defeated` plays. Elijah vanishes in light, and the `power-received` scene starts.
6. **Power received**: on a starry gold background, Elijah stands in the new power's palette while
   "ELIJAH RECEIVED <POWER>!" types out and `power-received` plays. A one-line hint follows, such as
   "THE WIND THAT SCATTERS FLAME." Progress records the trial cleared and the power granted (C9).
   Pressing Start, or waiting 6 s, returns to the stage select (U10), or to the title until U10 is
   built.
7. **Dying** in the chamber restarts at the chamber gate with the angel at full health, and W1 replays
   from step 1: the stage song stops, the introduction runs and the battle song starts again.

### W2 — Fight a placeholder angel

1. `?stage=test` ends in a chamber with **Testiel**, a placeholder angel (a 32×32 winged figure in
   grey) that alternates between hopping and firing one slow orb. Testiel grants nothing.

## Rules

- **BR6.1** **Patterns are states** (C8): exactly one pattern runs at a time. Each pattern's `update`
  returns the next pattern id or `null` to continue, and `choosePattern` picks the next pattern when a
  pattern ends. Randomness uses a seeded generator so fights can be tested (`FR7`).
- **BR6.2** **Readable telegraphs**: every attack that can hurt Elijah is preceded by at least 20
  steps of a distinct wind-up pose or flash (`FR7`).
- **BR6.3** **Fairness**: an angel's contact damage is 4 and its projectiles' damage is 2–4, so
  Elijah survives at least 7 hits (`FR7`).
- **BR6.4** **Immunity shows**: a hit dealing 0 shows a small "ping" spark
  (`FR10`).
- **BR6.5** **Defeat is recorded once**: clearing a trial already cleared grants nothing new and
  shows the same power screen (`FR8`).
- **BR6.6** **The battle song**: U6 ships `before-the-throne`, an original, urgent battle theme
  (D minor, 168 bpm, six channels, an 8-bar loop) shared by all three angels (`FR7`).

## Acceptance criteria

- **AC6.1** A seeded test fight against Testiel runs a known pattern sequence for 600 steps · `FR7`
- **AC6.2** A weakness hit triggers `weaknessReaction` for exactly its duration · `FR10`
- **AC6.3** Defeating an angel records the trial and the power in progress · `FR8`
- **AC6.4** Screenshots of the introduction banner, a mid-battle frame with both health bars, and
  the power-received screen · `FR7`, `FR8`
- **AC6.5** `node --test` passes · `FR7`
