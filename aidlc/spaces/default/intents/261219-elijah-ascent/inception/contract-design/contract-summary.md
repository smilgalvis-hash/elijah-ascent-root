# Contract Summary — `261219-elijah-ascent`

The seams between components. A unit that owns a contract implements it, and every other unit may
rely on it without reading the owner's internals.

## C1 — Scene (owner: U1)

```js
// A scene is a plain object or class instance with these methods.
enter(parameters)          // called once when the scene becomes current
update(input)              // called every fixed 1/60 s step; input is the Input snapshot (C2)
draw(screen)               // draws one frame on the Screen (C3)
exit()                     // called once when another scene replaces it
```

`scenes.register(id, factory)` and `scenes.change(id, parameters)` live in `src/engine/scenes.js`.
Scene ids are `title`, `stage-select`, `stage`, `power-received` and `heaven`. On boot, `index.html`
reads `?scene=<id>` (default `title`) and `?stage=<stageId>`, which changes to `stage` with
`{ stageId }`. These boot parameters let any unit be screenshotted directly.

## C2 — Input snapshot (owner: U1)

`input.held(action)`, `input.pressed(action)` (true only on the step it went down) and
`input.released(action)`. The actions are `left`, `right`, `up`, `down`, `jump`, `fire`,
`previous-weapon`, `next-weapon`, `start`, `back` and `mute`. Keys are mapped per `NFR6`.

## C3 — Screen and sprites (owner: U1)

The `Screen` is a 256×224 logical canvas. It offers `screen.drawSprite(sheet, frameName, x, y,
{ flipped, palette })`, `screen.drawTile(tileset, index, x, y)`, `screen.fillRectangle(x, y, width,
height, colour)` and `screen.drawText(text, x, y, colour)`, the last in the built-in 8×8 pixel font.

A sprite sheet is data:

```js
export const elijahSheet = {
  palette: ["transparent", "#2a1830", /* … up to 15 colours … */],
  frameWidth: 24, frameHeight: 32,
  frames: {
    "idle-1": [                       // one string per row, one character per pixel:
      "........1111........",       // "." is transparent, "1"–"f" index the palette
      /* … */
    ],
  },
  animations: { idle: { frames: ["idle-1", "idle-2"], ticksPerFrame: 30, loop: true } },
};
```

Tilesets use the same format, with 16×16 frames.

## C4 — Song and sound effect data (owner: U2)

```js
export const gardenGateSong = {
  title: "The Garden Gate", tempo: 140, loopFromBar: 1,
  channels: {
    lead:    { wave: "pulse25", notes: "G4:8 B4:8 D5:4 …" },  // note:duration (1, 2, 4, 8, 16, dotted with ".")
    harmony: { wave: "pulse50", notes: "…" },
    bass:    { wave: "triangle", notes: "…" },
    drums:   { wave: "noise",    notes: "k:8 h:8 s:8 h:8 …" }, // k kick, s snare, h hat, r rest
  },
};
```

`audio.playSong(song)`, `audio.stopSong()`, `audio.playJingle(song)` (plays once, then resumes the
song that was playing), `audio.playEffect(effectName)` and `audio.toggleMute()`. Effect names:
`fire`, `charge`, `charged-fire`, `hit-enemy`, `hit-angel`, `hurt`, `land`, `die`, `select`,
`weapon-switch`, `whirlwind`, `living-coal`, `trumpet-call`, `gate-open`, `power-received`.

## C5 — Stage definition (owner: U3)

```js
export const gardenGate = {
  id: "kerubiel", title: "The Garden Gate", angelId: "kerubiel",
  tileset, palette, song, backdrop,         // C3 tileset, C4 song; optional backdrop: draw(screen, camera)
  rooms: [ { tiles: ["....", …], exits: { right: 1 } }, … ],  // 16×14-tile screens; see U3
  spawns: [ { room: 0, x: 4, y: 10, type: "wheeling" }, … ],
  checkpoint: { room: 4, x: 2, y: 10 },
  enemyTypes: { wheeling: WheelingFactory, … },  // C6
  angel: kerubielDefinition,                // C8
};
```

`src/stages/index.js` exports `stages`, a map from stage id to stage definition, which U7–U9 each add
one entry to.

## C6 — Entity (owner: U3)

Every enemy, projectile and pickup is an entity with `x`, `y`, `width`, `height`, `update(world)`,
`draw(screen, camera)`, `isAlive` and an optional `takeHit(weaponId, damage)`, which returns whether
the hit was absorbed. `world.player`, `world.spawn(entity)`, `world.isSolidAt(x, y)`,
`world.pushPlayer(dx, dy)` and `world.launchPlayer(vy)` are available to entities. An entity with
`solidTop: true` is a platform: solid from above, carrying whatever stands on it.

## C7 — Weapons and damage (owner: U5)

Weapon ids: `light-bolt`, `whirlwind`, `living-coal` and `trumpet-call`. `damageAgainst(weaponId,
targetId)` returns the damage dealt. Ordinary enemies take each weapon's base damage, and the angels
use the weakness table in U5's specification. `progress.ownsPower(weaponId)` says whether Elijah
may equip a power.

## C8 — Angel definition (owner: U6)

```js
export const kerubielDefinition = {
  id: "kerubiel", name: "Kerubiel", title: "Cherub of the Garden Gate",
  sheet, power: "whirlwind", weakness: "trumpet-call",
  maximumHealth: 28,
  patterns: { idle, whirlwindDash, wheelThrow, gale },  // each a state: { enter(angel), update(angel, world) → next pattern id | null }
  choosePattern(angel, world),              // picks the next pattern
  weaknessReaction: { pattern: "grounded", durationTicks: 120 },
};
```

## C9 — Progress (owner: U1)

`progress.clearTrial(angelId)`, `progress.isCleared(angelId)`, `progress.allTrialsCleared()`,
`progress.grantPower(weaponId)` and `progress.ownsPower(weaponId)`. Progress is kept in memory and
mirrored to `sessionStorage`. Light Bolt is always owned.
