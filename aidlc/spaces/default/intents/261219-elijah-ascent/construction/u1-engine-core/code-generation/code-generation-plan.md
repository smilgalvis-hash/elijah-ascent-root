# Code-generation plan — U1 Engine core

## Steps

- [ ] 1. Tests first — files: `test/engine/timestep.test.js`, `test/engine/input.test.js`,
  `test/engine/sprite-sheet.test.js`, `test/engine/progress.test.js`. AC1.3, AC1.4, AC1.6, BR1.5.
- [ ] 2. Page and scaling — files: `index.html`, `style.css`, `package.json`, `src/main.js`,
  `src/engine/screen.js`. BR1.2, AC1.1.
- [ ] 3. Loop and scenes — files: `src/engine/timestep.js`, `src/engine/loop.js`,
  `src/engine/scenes.js`, `src/engine/boot-parameters.js`. BR1.1, W2, AC1.5.
- [ ] 4. Input — files: `src/engine/input.js`, `src/engine/key-bindings.js`. BR1.4, AC1.2.
- [ ] 5. Sprites and font — files: `src/engine/sprite-sheet.js`, `src/engine/pixel-font.js`. BR1.3.
- [ ] 6. Progress and placeholder title — files: `src/engine/progress.js`,
  `src/screens/placeholder-title.js`. BR1.5, W1.
- [ ] 7. Add a `README.md` with how to serve and play, then run `node --test` until it passes.
  BR1.6, BR1.7.
