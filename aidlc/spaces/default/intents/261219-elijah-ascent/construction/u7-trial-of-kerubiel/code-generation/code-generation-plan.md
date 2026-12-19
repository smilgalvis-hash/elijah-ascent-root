# Code-generation plan — U7 The Garden Gate

## Steps

- [ ] 1. Tests first — files: `test/stages/kerubiel.test.js` (definition validity, Kerubiel's
  seeded pattern order). AC7.6.
- [ ] 2. Tiles and backdrop — files: `src/stages/kerubiel/garden-tileset.js`,
  `src/stages/kerubiel/garden-backdrop.js`. *The trial*, BR7.4.
- [ ] 3. Rooms, hazards and checkpoint — files: `src/stages/kerubiel/garden-gate.js`,
  `src/stages/kerubiel/gust-zone.js`, `src/stages/kerubiel/wheel-platform.js`. BR7.1, BR7.2.
- [ ] 4. Enemies — files: `src/stages/kerubiel/wheeling.js`, `src/stages/kerubiel/thornsprite.js`,
  `src/stages/kerubiel/bellows-bloom.js`. *Enemies*.
- [ ] 5. Kerubiel — files: `src/stages/kerubiel/kerubiel.js`, `src/stages/kerubiel/kerubiel-sheet.js`.
  BR7.3, AC7.2, AC7.3.
- [ ] 6. Song and registration — files: `src/audio/songs/the-garden-gate.js`,
  `src/audio/songs/index.js`, `src/stages/index.js`. AC7.4.
- [ ] 7. Run `node --test`, play through, and capture AC7.1 and AC7.5.
