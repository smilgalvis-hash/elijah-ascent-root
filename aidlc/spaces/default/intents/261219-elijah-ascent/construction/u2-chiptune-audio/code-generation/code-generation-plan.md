# Code-generation plan — U2 Chiptune audio

## Steps

- [ ] 1. Tests first — files: `test/audio/note-parser.test.js`, `test/audio/schedule.test.js`.
  AC2.1–AC2.3, BR2.2, BR2.4, BR2.7.
- [ ] 2. Parser and schedule — files: `src/audio/note-parser.js`, `src/audio/schedule.js`. BR2.2,
  BR2.3.
- [ ] 3. Synthesiser and voices — files: `src/audio/synthesiser.js`, `src/audio/voices.js`. BR2.1.
- [ ] 4. Player API — files: `src/audio/audio.js` (playSong, stopSong, playJingle, playEffect,
  toggleMute), `src/audio/effects.js`. BR2.4, BR2.5, BR2.6, AC2.5.
- [ ] 5. Jingles and test song — files: `src/audio/songs/jingles.js`, `src/audio/songs/test-song.js`,
  `src/audio/songs/index.js`. BR2.8.
- [ ] 6. Jukebox — files: `src/screens/jukebox.js`, and its registration in `src/main.js`. W2,
  AC2.4.
- [ ] 7. Run `node --test` until it passes. AC2.6.
