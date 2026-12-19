# Functional Specification — U10 Title, stage select and heaven's gates

`elijah-ascent`. `FR1`, `FR2`, `FR12`, `FR13`, `NFR1`, `NFR7`.

## How it works now

The three trials are playable through `?stage=<id>`, and the power-received screen returns to a
placeholder title (U1). Nothing ties the game together.

## Workflows

### W1 — Title

1. The game opens on the title: a night sky with slowly falling motes of light. "ELIJAH'S" in large
   gold pixel letters, "ASCENT" beneath, and Elijah standing on a hill, his mantle stirring.
2. "PRESS START" blinks. Until the first key press the screen is silent, with a small "PRESS ANY KEY
   FOR SOUND" note under it. After it, the title song `a-prophet-waits` plays (`NFR7`).
3. Start fades to the stage select.

### W2 — Choose a trial

1. **Stage select**: a 3×3 grid of framed portraits on a starry blue background. Kerubiel is
   top-left, Seraphiel top-right and Gabriel bottom-centre, with Elijah's portrait at the centre and
   ornamental empty frames elsewhere. Each angel's frame shows its trial name beneath ("THE GARDEN
   GATE").
2. The cursor, a pulsing gold frame, moves only among the three angels. Each move plays `select`.
3. Choosing one shows a 2-second **trial card**: the angel in its pose against a band of colour,
   its name and title typing out, and `stage-start` playing. Then the stage starts.
4. A **cleared** trial's portrait shows the angel with eyes closed in peace and a gold "CLEARED"
   seal, and it can still be replayed. Elijah's centre portrait shows a small icon for every power he
   holds.
5. The stage select song `three-trials` plays throughout.

### W3 — Heaven's gates

1. Once all three trials are cleared, returning to the stage select plays `gate-open`. The centre
   frame becomes the **Gates of Heaven**: two tall pearl doors with light at their seam, and the
   cursor can now move to it.
2. Choosing them plays the ending, `the-gates-of-pearl`, an original, slow, luminous theme:
   1. Elijah stands on the hill from the title, now at dawn. A whirlwind gathers around him, and a
      chariot of fire with horses of flame sweeps down beside him.
   2. He rises with them through the clouds, passing glimpses of the three trials, while the three
      angels watch from their places and bow.
   3. The Gates of Pearl open in a wash of white light, and Elijah passes through.
   4. Credits scroll over a starfield: the game's title, "ELIJAH'S ASCENT", the three angels with their
      titles, "MUSIC: ORIGINAL CHIPTUNE", "BUILT WITH NORMANDY", and "THE END".
3. After the credits, Start returns to the title. Progress is kept for the session.

## Rules

- **BR10.1** **Progress drives the select**: cleared seals, power icons and the gates come only from
  C9 progress, never from scene-local flags (`FR2`, `FR12`).
- **BR10.2** **Gates only when earned**: the gates cannot be selected until `allTrialsCleared()`, and
  the cursor skips the centre until then (`FR12`).
- **BR10.3** **Three songs**: `a-prophet-waits` is a short, hopeful title theme in C major at
  100 bpm with an 8-bar loop. `three-trials` is a contemplative, rolling stage-select theme in A minor
  at 112 bpm that resolves to C major in its last bar, with a 12-bar loop. `the-gates-of-pearl` is a
  slow, luminous ending theme in F major at 84 bpm with arpeggios, played through once and then
  looped softly under the credits. All are original compositions (`FR13`, `NFR5`).
- **BR10.4** **Portraits and art**: the angel portraits are 48×48 busts in each angel's palette
  (U7–U9), and Elijah's is a 48×48 bust in his (U4). All new sprites keep within 15 colours plus
  transparency (`NFR1`).
- **BR10.5** **Back out**: Escape on the stage select returns to the title (`FR2`).
- **BR10.6** **Seeded progress**: `?cleared=<id,id>` clears those trials and grants their powers
  through C9 for the session only, never writing storage, so AC10.3 and AC10.5 can be captured
  from a URL (`FR2`, `FR12`).

## Acceptance criteria

- **AC10.1** The title is silent until the first key press, then plays `a-prophet-waits` · `FR1`,
  `NFR7`
- **AC10.2** With no trial cleared, the cursor visits only the three angels and the gates are shut ·
  `FR2`, `FR12`
- **AC10.3** With `?cleared=kerubiel,seraphiel`, those portraits show their seals and
  Elijah's portrait shows two power icons · `FR2`
- **AC10.4** With all three cleared, the gates open, and choosing them plays the ending through the
  credits back to the title · `FR12`
- **AC10.5** Screenshots of the title, the stage select with none, two and all trials cleared, a
  trial card, the chariot scene and the credits · `FR1`, `FR2`, `FR12`, `NFR1`
- **AC10.6** `node --test` passes, including select-cursor navigation as a pure function of progress
  · `FR2`
