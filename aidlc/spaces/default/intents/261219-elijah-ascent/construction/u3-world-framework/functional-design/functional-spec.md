# Functional Specification — U3 World framework

`elijah-ascent`. `FR5`, `FR6`, `FR13`, `FR14`, `NFR1`, `NFR4`. Owns contracts C5 and C6.

## How it works now

U1 gives scenes, input and sprite rendering. There is no world to stand in.

## Workflows

### W1 — Walk a test stage

1. The engineer opens `index.html?stage=test`.
2. A five-room test stage loads with a placeholder 16×16 box as the player. The arrows move it
   with simple gravity until U4 replaces it with Elijah.
3. Walking off a room's right edge scrolls the camera smoothly to the next room. A room that exits
   upward scrolls vertically while the box climbs a ladder.
4. Touching spikes or falling below a room with no `down` exit kills the box. The screen fades, and play restarts at
   the stage start, or at the checkpoint once it has been passed.
5. A health bar of 28 segments is drawn at the top-left.

## Rules

- **BR3.1** **Rooms of tiles**: a stage is a chain of rooms, each 16×14 tiles of 16×16 pixels,
  written as rows of characters. `.` is empty, `#` solid, `=` one-way platform (solid from above),
  `H` ladder, `^` spikes and `~` a pit-of-light floor that kills. A stage may define more tile
  characters, and each maps to a tileset frame and to one of these behaviours (`FR6`).
- **BR3.2** **Room transitions**: a room's `exits` name the next room by side, `down` included. Crossing an exit,
  including falling through a `down` exit instead of dying, scrolls the camera over 60 steps with entities frozen, then resumes. Rooms wider than one screen
  (`widthInScreens`) scroll horizontally, and the camera follows the player with a dead zone of 32
  pixels (`FR6`).
- **BR3.3** **Collision is per axis**: an entity box moves on x and then y, and is pushed out of
  solid tiles on each. One-way platforms stop downward movement only when the box's bottom was above
  the platform's top on the previous step (`NFR4`).
- **BR3.3a** **Riding and pushing**: a platform entity (C6 `solidTop`) is solid from above and carries
  the entity standing on it by its own movement each step. `world.pushPlayer(dx, dy)` and
  `world.launchPlayer(vy)` move the player through the same per-axis collision. A stage may set a C5
  `backdrop`, a `draw(screen, camera)` function U3 calls before the tiles, so each stage draws its
  own parallax (`FR6`).
- **BR3.4** **Death and retry**: spikes, pits and zero health kill. After 90 steps the stage restarts
  at the start or the last checkpoint passed, with health refilled, enemies respawned and progress
  untouched. There are no lives and no game over (`FR5`). The stage scene plays the stage's C5 `song`
  on entry and after each retry, and the `death` jingle when Elijah dies (`FR13`).
- **BR3.5** **Enemies are entities** (C6): the base class handles gravity, tile collision,
  contact damage to the player, flashing for 6 steps and playing `hit-enemy` when hit (`FR14`), an explosion of 4 sparks on death and
  a 1-in-8 drop of a small health orb (2 segments) or a small energy orb (2 units). Spawns appear
  when their room is entered and do not respawn until the room is re-entered (`FR6`).
- **BR3.6** **The chamber gate**: a stage's last room before the angel has a gate tile. Touching it
  opens it over 30 steps and scrolls into the angel's chamber, then closes it behind the player. The
  chamber is handed to U6 through the stage's `angel` (C5, C8) (`FR6`).
- **BR3.7** **HUD**: Elijah's health bar is drawn as 28 vertical segments at the top-left, and a
  second bar for the equipped power's energy is drawn beside it when the equipped weapon is not the
  Light Bolt (U5 fills it in) (`FR5`).
- **BR3.8** **Pure physics**: tile lookup, per-axis collision and room transitions are pure and
  tested with `node --test` (`NFR4`).
- **BR3.9** **A test stage**: `src/stages/test/` holds a five-room stage exercising every tile
  behaviour, one moving platform, one push zone, one launch pad, a backdrop, one exit up that
  can be fallen back down, one checkpoint and a gate. It stays registered as `test` for later units
  (`NFR1`).

## Acceptance criteria

- **AC3.1** An entity falling onto a one-way platform lands, and one jumping up through it passes ·
  `NFR4`
- **AC3.2** A box running into a wall at 7 px per step stops flush against it, without tunnelling ·
  `NFR4`
- **AC3.3** Crossing a room exit, or falling back down the exit up, scrolls for 60 steps and resumes
  in the next room · `FR6`
- **AC3.4** Dying after the checkpoint restarts there with full health · `FR5`
- **AC3.5** A screenshot of `?stage=test` shows the backdrop, tiles, the box and the health bar at 256×224 ·
  `NFR1`
- **AC3.6** `node --test` passes · `NFR4`
- **AC3.7** On the test stage, the player box standing on the moving platform is carried with it, and
  the push zone and launch pad move it without passing through a wall · `FR6`
- **AC3.8** The test stage's song plays on entry and again after a retry, and `death` plays on death
  · `FR13`
