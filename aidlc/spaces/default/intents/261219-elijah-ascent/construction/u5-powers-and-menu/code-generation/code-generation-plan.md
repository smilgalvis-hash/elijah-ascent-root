# Code-generation plan — U5 Powers, weakness cycle and weapon menu

## Steps

- [ ] 1. Tests first — files: `test/combat/damage-table.test.js`, `test/combat/energy.test.js`,
  `test/combat/weapon-cycle.test.js`. AC5.1–AC5.3, BR5.5.
- [ ] 2. Table, energy and cycling — files: `src/combat/damage-table.js`, `src/combat/energy.js`,
  `src/combat/weapons.js`. BR5.1, BR5.3.
- [ ] 3. The three powers — files: `src/combat/whirlwind.js`, `src/combat/living-coal.js`,
  `src/combat/trumpet-call.js`, `src/combat/power-sprites.js`. *The powers*.
- [ ] 4. Palettes and HUD — files: `src/player/elijah.js`, `src/player/elijah-sheet.js`,
  `src/world/hud.js`. BR5.2.
- [ ] 5. Pause menu — files: `src/combat/weapon-menu.js`, `src/world/stage-scene.js`. W1, BR5.4.
- [ ] 6. Training dummy and the `powers=all` parameter — files: `src/stages/test/training-dummy.js`,
  `src/stages/test/test-stage.js`, `src/engine/boot-parameters.js`. W2, AC5.5.
- [ ] 7. Run `node --test` until it passes, and capture AC5.4. AC5.6.
