# Proposed amendment — `foundation` seed gate

From answers Q1 B, Q2 A, Q3 A (Q4 A amends nothing). Not applied: land it, then re-run `/nmd:seed --stream foundation`.

```diff
--- construction/u1-engine-core/functional-design/functional-spec.md
+++ construction/u1-engine-core/functional-design/functional-spec.md
@@ -34,8 +34,7 @@
   length differs from `frameWidth`, or a pixel character outside the palette, throws when the sheet
   is first validated, naming the sheet, frame and row (`NFR1`).
 - **BR1.4** **Input is edge-aware**: `pressed` and `released` are true for exactly one step. The
-  bindings are those of `NFR6`, and the standard gamepad layout is read when one is connected
-  (`NFR6`).
+  bindings are those of `NFR6`: keyboard only, with no gamepad read (`NFR6`).
 - **BR1.5** **Progress survives a reload in the same tab** through `sessionStorage`, and a corrupt
   stored value falls back to a fresh progress (C9).
 - **BR1.6** **Pure where it can be**: the timestep accumulator, input edge detection, sheet
--- construction/u2-chiptune-audio/code-generation/code-generation-plan.md
+++ construction/u2-chiptune-audio/code-generation/code-generation-plan.md
@@ -3,7 +3,7 @@
 ## Steps
 
 - [ ] 1. Tests first — files: `test/audio/note-parser.test.js`, `test/audio/schedule.test.js`.
-  AC2.1, BR2.2, BR2.7.
+  AC2.1–AC2.3, BR2.2, BR2.4, BR2.7.
 - [ ] 2. Parser and schedule — files: `src/audio/note-parser.js`, `src/audio/schedule.js`. BR2.2,
   BR2.3.
 - [ ] 3. Synthesiser and voices — files: `src/audio/synthesiser.js`, `src/audio/voices.js`. BR2.1.
@@ -12,5 +12,5 @@
 - [ ] 5. Jingles and test song — files: `src/audio/songs/jingles.js`, `src/audio/songs/test-song.js`,
   `src/audio/songs/index.js`. BR2.8.
 - [ ] 6. Jukebox — files: `src/screens/jukebox.js`, and its registration in `src/main.js`. W2,
-  AC2.2–AC2.4.
+  AC2.4.
 - [ ] 7. Run `node --test` until it passes. AC2.6.
--- construction/u2-chiptune-audio/functional-design/functional-spec.md
+++ construction/u2-chiptune-audio/functional-design/functional-spec.md
@@ -33,7 +33,8 @@
   look-ahead window, never with `setTimeout` per note, and loop from `loopFromBar` without a gap
   (`FR13`).
 - **BR2.4** **Jingles interrupt and return**: `playJingle` pauses the song, plays the jingle once and
-  resumes the song from where it paused (`FR13`).
+  resumes the song from where it paused. The pause position is computed in the pure schedule
+  module, not in the WebAudio code (`FR13`).
 - **BR2.5** **Effects are synthesised**: each C4 effect is a short parameterised sweep or noise
   burst, and effects never cut the music off (`FR14`).
 - **BR2.6** **Autoplay respected**: no AudioContext is resumed before the first user gesture
@@ -47,8 +48,11 @@
 
 - **AC2.1** `parseNotes("C4:8 r:4 G#3:4.")` returns three events with correct durations at 120 bpm ·
   `NFR4`
-- **AC2.2** A 4-bar test song loops seamlessly in the jukebox · `FR13`
-- **AC2.3** A jingle played over the test song resumes the song at the point it paused · `FR13`
-- **AC2.4** Every C4 effect name plays a distinct sound in the jukebox · `FR14`
+- **AC2.2** The schedule of a 4-bar test song starts each loop exactly one loop length after the
+  previous one, with no gap and no overlap · `FR13`
+- **AC2.3** The schedule resumes a song interrupted by a jingle at exactly the position it paused ·
+  `FR13`
+- **AC2.4** Every C4 effect name plays in the jukebox; that they sound distinct is judged by ear at
+  human review · `FR14`
 - **AC2.5** Nothing plays before the first key press, and M toggles mute · `NFR7`
 - **AC2.6** `node --test` passes · `NFR2`, `NFR4`
--- construction/u5-powers-and-menu/functional-design/functional-spec.md
+++ construction/u5-powers-and-menu/functional-design/functional-spec.md
@@ -35,7 +35,7 @@
 
 ### W1 — Switch power
 
-1. With powers owned, A/S (Q/E) cycles through owned weapons in table order, playing
+1. With powers owned, Q/E cycles through owned weapons in table order, playing
    `weapon-switch`. Elijah's tunic and mantle recolour, and the HUD shows the energy bar.
 2. Enter pauses. A menu panel lists owned weapons with their icon, name and energy bar, and the
    current one is marked. Up and down choose, Enter equips and resumes, Escape resumes unchanged.
--- inception/contract-design/contract-summary.md
+++ inception/contract-design/contract-summary.md
@@ -22,8 +22,7 @@
 
 `input.held(action)`, `input.pressed(action)` (true only on the step it went down) and
 `input.released(action)`. The actions are `left`, `right`, `up`, `down`, `jump`, `fire`,
-`previous-weapon`, `next-weapon`, `start`, `back` and `mute`. Keys and buttons are mapped per
-`NFR6`.
+`previous-weapon`, `next-weapon`, `start`, `back` and `mute`. Keys are mapped per `NFR6`.
 
 ## C3 — Screen and sprites (owner: U1)
 
--- inception/requirements-analysis/requirements.md
+++ inception/requirements-analysis/requirements.md
@@ -74,7 +74,8 @@
   existing game. Elijah is recognisably his own hero: a crimson mantle, white-and-gold tunic and
   glowing hands, never a helmet or an arm cannon.
 - **NFR6** **Controls**: the keyboard is required. Arrows or WASD move, Z or J jumps, X or K fires,
-  A/S or Q/E cycle weapons, Enter starts or pauses and Escape backs out. A standard gamepad is
-  optional.
+  Q/E cycle weapons in both layouts, Enter starts or pauses and Escape backs out. A gamepad is
+  out of scope for this release: the keyboard covers every action, and C2's action layer lets one
+  be added later without changing any unit.
 - **NFR7** **Audio respects the browser**: no sound plays before the player's first key press or
   click, and a mute toggle (M) is always available.
```
