# Code-generation plan — U8 The Burning Altar

## Steps

- [ ] 1. Tests first — files: `test/stages/seraphiel.test.js` (definition validity, fire-jet timing,
  Seraphiel's seeded pattern order). AC8.6, BR8.2.
- [ ] 2. Tiles and backdrop — files: `src/stages/seraphiel/altar-tileset.js`,
  `src/stages/seraphiel/altar-backdrop.js`. *The trial*, BR8.4.
- [ ] 3. Rooms and hazards — files: `src/stages/seraphiel/burning-altar.js`,
  `src/stages/seraphiel/fire-jet.js`, `src/stages/seraphiel/coal-platform.js`,
  `src/stages/seraphiel/censer-swing.js`. BR8.1, BR8.2.
- [ ] 4. Enemies — files: `src/stages/seraphiel/ember-wisp.js`,
  `src/stages/seraphiel/censer-keeper.js`, `src/stages/seraphiel/coal-hopper.js`. *Enemies*.
- [ ] 5. Seraphiel — files: `src/stages/seraphiel/seraphiel.js`,
  `src/stages/seraphiel/seraphiel-sheet.js`. BR8.3, AC8.2, AC8.3.
- [ ] 6. Song and registration — files: `src/audio/songs/the-burning-altar.js`,
  `src/audio/songs/index.js`, `src/stages/index.js`. AC8.4.
- [ ] 7. Run `node --test`, play through, and capture AC8.1 and AC8.5.
