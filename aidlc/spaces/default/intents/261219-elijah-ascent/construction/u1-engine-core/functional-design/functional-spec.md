# Functional Specification — U1 Engine core

`elijah-ascent`. `NFR1`, `NFR2`, `NFR3`, `NFR4`, `NFR6`. Owns contracts C1, C2, C3 and C9.

## How it works now

The repository is empty.

## Workflows

### W1 — Open the game

1. The player opens `index.html` from a static server.
2. A black page shows a centred canvas at the largest integer multiple of 256×224 that fits the
   window, with crisp, unblurred pixels. It rescales when the window is resized.
3. The `title` scene starts, which until U10 exists is a placeholder that draws "ELIJAH: THE ASCENT"
   in the pixel font and an 8×8 test sprite that moves with the arrow keys.

### W2 — Boot into a scene

1. The engineer opens `index.html?scene=<id>` or `index.html?stage=<stageId>`.
2. The engine changes to that scene, passing `{ stageId }` for a stage (C1). An unknown id shows
   "UNKNOWN SCENE: <id>" instead of failing silently.

## Rules

- **BR1.1** **Fixed timestep**: `update` runs at exactly 60 steps per simulated second, accumulating
  real time and running at most 4 catch-up steps per frame, so a slow tab slows down rather than
  spiralling. `draw` runs once per animation frame (`NFR3`).
- **BR1.2** **Integer scaling**: the canvas is scaled only by integers, with
  `image-rendering: pixelated` and image smoothing disabled (`NFR1`).
- **BR1.3** **Sprites are data**: `drawSprite` renders C3 sheets by caching each frame and palette
  pair as an offscreen bitmap on first use and flipping horizontally on request. A frame row whose
  length differs from `frameWidth`, or a pixel character outside the palette, throws when the sheet
  is first validated, naming the sheet, frame and row (`NFR1`).
- **BR1.4** **Input is edge-aware**: `pressed` and `released` are true for exactly one step. The
  bindings are those of `NFR6`, and the standard gamepad layout is read when one is connected
  (`NFR6`).
- **BR1.5** **Progress survives a reload in the same tab** through `sessionStorage`, and a corrupt
  stored value falls back to a fresh progress (C9).
- **BR1.6** **Pure where it can be**: the timestep accumulator, input edge detection, sheet
  validation and progress take no DOM and are tested with `node --test` (`NFR4`).
- **BR1.7** **No dependencies**: no package is installed. `package.json` exists only to declare
  `"type": "module"` (`NFR2`).

## Acceptance criteria

- **AC1.1** Opening `index.html` shows the placeholder title, crisp at 2×, 3× and 4× · `NFR1`
- **AC1.2** The test sprite moves while an arrow key is held, and `pressed("jump")` fires once per
  press · `NFR6`
- **AC1.3** With a simulated 250 ms frame, the loop runs 4 steps, not 15 · `NFR3`
- **AC1.4** A malformed sheet throws an error naming the sheet, frame and row · `NFR1`
- **AC1.5** `?scene=unknown` shows the unknown-scene message · `NFR2`
- **AC1.6** `node --test` passes with nothing installed · `NFR4`
