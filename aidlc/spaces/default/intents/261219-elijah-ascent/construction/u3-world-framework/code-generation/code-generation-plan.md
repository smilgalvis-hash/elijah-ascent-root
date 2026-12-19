# Code-generation plan — U3 World framework

## Steps

- [ ] 1. Tests first — files: `test/world/collision.test.js`, `test/world/rooms.test.js`. AC3.1,
  AC3.2, AC3.3, BR3.8.
- [ ] 2. Tile maps and collision — files: `src/world/tile-map.js`, `src/world/collision.js`. BR3.1,
  BR3.3.
- [ ] 3. Camera and rooms — files: `src/world/camera.js`, `src/world/rooms.js`. BR3.2.
- [ ] 4. Entities and enemies — files: `src/world/entity.js`, `src/world/enemy.js`,
  `src/world/pickups.js`, `src/world/sparks.js`, `src/world/platform.js`. BR3.3a, BR3.5, AC3.7.
- [ ] 5. Stage scene, death, checkpoint and gate — files: `src/world/stage-scene.js`,
  `src/world/chamber-gate.js`, `src/world/hud.js`. BR3.4, BR3.6, BR3.7, AC3.4, AC3.8.
- [ ] 6. Test stage and registry — files: `src/stages/index.js`, `src/stages/test/test-stage.js`,
  `src/stages/test/test-tileset.js`. BR3.9, AC3.5.
- [ ] 7. Run `node --test` until it passes. AC3.6.
