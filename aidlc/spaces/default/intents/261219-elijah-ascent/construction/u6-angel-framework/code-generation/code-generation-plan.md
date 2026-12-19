# Code-generation plan — U6 Angel battle framework

## Steps

- [ ] 1. Tests first — files: `test/angels/angel.test.js`, `test/angels/seeded-random.test.js`.
  AC6.1–AC6.3.
- [ ] 2. Angel entity and pattern machine — files: `src/angels/angel.js`,
  `src/angels/seeded-random.js`. BR6.1, BR6.3, BR6.4.
- [ ] 3. Chamber flow — files: `src/angels/chamber.js` (introduction, battle, defeat, retry at the
  gate), `src/angels/angel-health-bar.js`, `src/world/stage-scene.js`. W1, BR6.2.
- [ ] 4. Power-received scene — files: `src/angels/power-received-scene.js`, `src/main.js`.
  W1.6, BR6.5.
- [ ] 5. Battle song — files: `src/audio/songs/before-the-throne.js`,
  `src/audio/songs/index.js`. BR6.6.
- [ ] 6. Testiel — files: `src/stages/test/testiel.js`, `src/stages/test/test-stage.js`. W2.
- [ ] 7. Run `node --test` until it passes, and capture AC6.4. AC6.5.
