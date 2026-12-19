# Code-generation plan — U4 Elijah and the Light Bolt

## Steps

- [ ] 1. Tests first — files: `test/player/movement.test.js`, `test/player/light-bolt.test.js`,
  `test/player/hurt.test.js`. AC4.1–AC4.4, BR4.6.
- [ ] 2. Physics — files: `src/player/movement.js`, `src/player/constants.js`. BR4.1, BR4.2.
- [ ] 3. Sprite sheet — files: `src/player/elijah-sheet.js`, every frame and animation of *Frames
  and animations* in the palette of *Who Elijah is*. BR4.7, AC4.5.
- [ ] 4. Player entity — files: `src/player/elijah.js`, `src/player/hurt.js`. BR4.4, BR4.5, AC4.6.
- [ ] 5. Light Bolt — files: `src/player/light-bolt.js`, `src/player/charge.js`. BR4.3.
- [ ] 6. Replace the placeholder box — files: `src/world/stage-scene.js`. W1.
- [ ] 7. Run `node --test` until it passes, and capture the AC4.5 screenshots. AC4.7.
