# Components — `261219-elijah-ascent`

Everything lives in one delivery repository, `elijah-ascent`, as ES modules under `src/`, with tests
under `test/` mirroring `src/`.

| Component | Repository | Path | Purpose |
|---|---|---|---|
| `engine` | `elijah-ascent` | `src/engine/` | Fixed-timestep loop, canvas and scaling, input, scene manager, palette sprite and text rendering, boot parameters. |
| `progress` | `elijah-ascent` | `src/engine/progress.js` | Which trials are cleared and which powers are owned, for the session. |
| `audio` | `elijah-ascent` | `src/audio/` | WebAudio chiptune synthesiser, song sequencer, sound effects, mute. Songs live in `src/audio/songs/`. |
| `world` | `elijah-ascent` | `src/world/` | Tile maps, tile collision, camera and screen transitions, hazards, checkpoints, the enemy base and the stage scene that hosts them, the HUD. |
| `player` | `elijah-ascent` | `src/player/` | Elijah: sprite sheet, animation, movement physics, health, the Light Bolt. |
| `combat` | `elijah-ascent` | `src/combat/` | Weapon definitions, projectiles of the three powers, weapon energy, the damage table, the pause and weapon menu. |
| `angels` | `elijah-ascent` | `src/angels/` | The angel battle: chamber gate, introduction, health bar, pattern state machine, weakness reactions, defeat and power-received screen. |
| `stages` | `elijah-ascent` | `src/stages/<angel>/` | One directory per trial: map, tiles, palette, enemies, hazards, the angel and its song. Registered in `src/stages/index.js`. |
| `screens` | `elijah-ascent` | `src/screens/` | Title, stage select, and the heaven's-gates ending with credits. |
