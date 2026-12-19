# Code-generation plan — U10 Title, stage select and heaven's gates

## Steps

- [ ] 1. Tests first — files: `test/screens/select-cursor.test.js`. AC10.2, AC10.3, AC10.6, BR10.2.
- [ ] 2. Title — files: `src/screens/title-scene.js`, `src/screens/title-art.js`, replacing
  `src/screens/placeholder-title.js` in `src/main.js`. W1, AC10.1.
- [ ] 3. Stage select and trial card — files: `src/screens/stage-select-scene.js`,
  `src/screens/select-cursor.js`, `src/screens/portraits.js`, `src/screens/trial-card.js`.
  W2, BR10.1, BR10.4, BR10.5, BR10.6.
- [ ] 4. Heaven's gates and ending — files: `src/screens/heaven-scene.js`,
  `src/screens/heaven-art.js`, `src/screens/credits.js`. W3.
- [ ] 5. Songs — files: `src/audio/songs/a-prophet-waits.js`, `src/audio/songs/three-trials.js`,
  `src/audio/songs/the-gates-of-pearl.js`, `src/audio/songs/index.js`. BR10.3.
- [ ] 6. Return the power-received screen to the select — files:
  `src/angels/power-received-scene.js`. W2.
- [ ] 7. Run `node --test` until it passes, and capture AC10.5.
