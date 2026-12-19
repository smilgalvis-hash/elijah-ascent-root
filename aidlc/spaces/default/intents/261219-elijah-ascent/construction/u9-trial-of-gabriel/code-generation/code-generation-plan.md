# Code-generation plan — U9 The Herald's Tower

## Steps

- [ ] 1. Tests first — files: `test/stages/gabriel.test.js` (definition validity, Gabriel's seeded
  pattern order, no `herald-call` while seared). AC9.3, AC9.6.
- [ ] 2. Tiles and backdrop — files: `src/stages/gabriel/tower-tileset.js`,
  `src/stages/gabriel/tower-backdrop.js`. *The trial*, BR9.4.
- [ ] 3. Rooms and hazards — files: `src/stages/gabriel/heralds-tower.js`,
  `src/stages/gabriel/cloud-platform.js`, `src/stages/gabriel/bell-ring.js`,
  `src/stages/gabriel/trumpet-spring.js`. BR9.1, BR9.2.
- [ ] 4. Enemies — files: `src/stages/gabriel/bell-toller.js`, `src/stages/gabriel/scroll-bearer.js`,
  `src/stages/gabriel/lyre-sentry.js`. *Enemies*.
- [ ] 5. Gabriel — files: `src/stages/gabriel/gabriel.js`, `src/stages/gabriel/gabriel-sheet.js`.
  BR9.3, AC9.2.
- [ ] 6. Song and registration — files: `src/audio/songs/the-heralds-tower.js`,
  `src/audio/songs/index.js`, `src/stages/index.js`. AC9.4.
- [ ] 7. Run `node --test`, play through, and capture AC9.1 and AC9.5.
