# Functional Specification — U2 Chiptune audio

`elijah-ascent`. `FR13`, `FR14`, `NFR2`, `NFR4`, `NFR7`. Owns contract C4.

## How it works now

The game is silent. U1 provides the loop, input and scenes.

## Workflows

### W1 — Hear the music

1. The player opens the game, and nothing plays.
2. The player presses any key or clicks. Audio unlocks, and the current scene's song starts.
3. The player presses M. All sound stops, "MUTE" shows for one second in the corner, and pressing M
   again restores it.

### W2 — Audition songs and effects

1. The engineer opens `index.html?scene=jukebox`.
2. A list of every registered song and effect is shown. Up and down choose, Z plays and X stops.

## Rules

- **BR2.1** **A 16-bit-flavoured chip voice set**: each song has up to six channels with waves
  `pulse12`, `pulse25`, `pulse50`, `triangle`, `sawtooth` and `noise`. Every voice has a short
  attack-decay envelope, and the lead has gentle vibrato after its first 120 ms. A light
  feedback-delay echo on the lead gives the warmer 16-bit feel (`FR13`).
- **BR2.2** **Notes are text** (C4): `C4:8` is a C in octave 4 for an eighth note, `C#4:4.` is
  dotted, `r:4` is a rest and `~` ties into the next note. Drums use `k`, `s` and `h`. A parse error
  names the song, channel and token (`NFR4`).
- **BR2.3** **Sample-accurate scheduling**: notes are scheduled ahead on the AudioContext clock in a
  look-ahead window, never with `setTimeout` per note, and loop from `loopFromBar` without a gap
  (`FR13`).
- **BR2.4** **Jingles interrupt and return**: `playJingle` pauses the song, plays the jingle once and
  resumes the song from where it paused. The pause position is computed in the pure schedule
  module, not in the WebAudio code (`FR13`).
- **BR2.5** **Effects are synthesised**: each C4 effect is a short parameterised sweep or noise
  burst, and effects never cut the music off (`FR14`).
- **BR2.6** **Autoplay respected**: no AudioContext is resumed before the first user gesture
  (`NFR7`).
- **BR2.7** **Pure parsing and timing**: the note parser and the schedule computation (note to start
  time and frequency) take no WebAudio and are tested with `node --test` (`NFR4`).
- **BR2.8** **Jingles shipped here**: `stage-start` (2 bars), `death` (1 bar, falling),
  `power-received` (4 bars, rising) and `angel-defeated` (2 bars). They are original compositions.

## Acceptance criteria

- **AC2.1** `parseNotes("C4:8 r:4 G#3:4.")` returns three events with correct durations at 120 bpm ·
  `NFR4`
- **AC2.2** The schedule of a 4-bar test song starts each loop exactly one loop length after the
  previous one, with no gap and no overlap · `FR13`
- **AC2.3** The schedule resumes a song interrupted by a jingle at exactly the position it paused ·
  `FR13`
- **AC2.4** Every C4 effect name plays in the jukebox; that they sound distinct is judged by ear at
  human review · `FR14`
- **AC2.5** Nothing plays before the first key press, and M toggles mute · `NFR7`
- **AC2.6** `node --test` passes · `NFR2`, `NFR4`
