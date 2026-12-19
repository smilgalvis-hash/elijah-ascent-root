# Requirements — `261219-elijah-ascent`

**Elijah: The Ascent** is a browser action-platformer in a 16-bit style. Elijah, a short, cheerful
young prophet who fires bolts of light from his hands, must pass three trials before heaven's gates
open to him. An angel designed each trial and waits at its end. Elijah wins the angel's power when he
beats it. The angels are Kerubiel the Cherub, Seraphiel the Seraph and Gabriel the Archangel, and
each power is the weakness of one other angel.

The genre, a run-and-gun platformer with selectable stages, bosses and earned powers, is a familiar
one. **Every character, sprite, tune, stage and name in this game is original** (`NFR5`).

## The cast

| Who | Order | Trial (stage) | Power he grants | Weak to |
|---|---|---|---|---|
| **Elijah** | the hero | — | (main weapon) **Light Bolt** | — |
| **Kerubiel** | Cherub, keeper of the garden gate | *The Garden Gate* | **Whirlwind** | Trumpet Call |
| **Seraphiel** | Seraph, the burning one of the altar | *The Burning Altar* | **Living Coal** | Whirlwind |
| **Gabriel** | Archangel, herald of the throne | *The Herald's Tower* | **Trumpet Call** | Living Coal |

The cycle: **Whirlwind blows out fire → Living Coal sears the trumpet → Trumpet Call shatters the
whirlwind.**

## Functional requirements

- **FR1** **Title screen**: the game opens on a title screen showing the game's name, Elijah and a
  "Press Start" prompt. Pressing Start opens the stage select.
- **FR2** **Stage select**: the three trials are chosen in any order from a screen with each angel's
  portrait and trial name, and Elijah's portrait at the centre. A cleared trial shows that it is
  cleared, and choosing it again replays it.
- **FR3** **Elijah moves like a platformer hero**: he runs, jumps with height set by how long the
  button is held, falls, lands, is knocked back when hurt and blinks while briefly invulnerable.
- **FR4** **Light Bolt, the main weapon**: Elijah fires energy bolts from his hands, with up to three
  on screen. Holding the fire button charges a Great Bolt, which is larger, stronger and passes
  through weak enemies.
- **FR5** **Health and retry**: Elijah has a health bar. He loses a life's progress when it empties or
  when he falls into a pit, and restarts from the stage's start or its checkpoint, with no game over.
- **FR6** **Three trials**: each stage has its own setting, tiles, enemies, hazards and music, a
  checkpoint midway and a gate to the angel's chamber.
- **FR7** **Angel battles**: each trial ends in a fight with its angel. The fight has an introduction,
  health bars for both fighters, attack patterns that a player can learn, and a defeat sequence.
- **FR8** **Powers are earned**: beating an angel grants its power, announced on a power-received
  screen. Elijah can then switch to it at any time.
- **FR9** **Weapon energy**: each power has its own energy bar, which its shots drain. Light Bolt
  never drains. Energy refills to full when a stage starts.
- **FR10** **The weakness cycle**: each power deals heavy damage to exactly one other angel and makes
  that angel react visibly. The cycle is Whirlwind beats Seraphiel, Living Coal beats Gabriel and
  Trumpet Call beats Kerubiel. An angel is immune to its own power.
- **FR11** **Pause and weapon menu**: pausing freezes play and shows the weapons Elijah has, with
  their energy. Choosing one equips it.
- **FR12** **Heaven's gates**: once all three trials are cleared, the stage select shows the Gates of
  Heaven open. Entering them plays the ending: Elijah is taken up in a whirlwind beside a chariot of
  fire, the gates open, and the credits roll.
- **FR13** **Music**: the title, the stage select, each of the three stages, the angel battles and
  the ending each have their own original chiptune music. Short jingles mark stage start, power
  received and death.
- **FR14** **Sound effects**: firing, charging, hitting, getting hurt, landing, dying, selecting a
  menu item and each power have their own sound.

## Non-functional requirements

- **NFR1** **A 16-bit look**: the game renders at a logical 256×224 resolution and is scaled up by
  integer factors with nearest-neighbour sampling. Each sprite uses at most 15 colours plus
  transparency, drawn from palettes declared in code. Sprites are chibi and anime-styled, with big
  heads and expressive eyes.
- **NFR2** **No dependencies, no build**: the game is vanilla JavaScript ES modules, HTML and CSS.
  Art and music are data in source files, with no binary assets. It runs in current Chrome and
  Firefox from any static file server.
- **NFR3** **Smooth play**: the simulation runs on a fixed 60 Hz timestep independent of the
  display's refresh rate, and holds 60 frames per second on an ordinary laptop.
- **NFR4** **Testable logic**: physics, collision, damage, weapon energy, progress and music
  sequencing are pure modules testable by `node --test`, with nothing installed.
- **NFR5** **Original work**: no sprite, tune, character, stage layout or name is copied from an
  existing game. Elijah is recognisably his own hero: a crimson mantle, white-and-gold tunic and
  glowing hands, never a helmet or an arm cannon.
- **NFR6** **Controls**: the keyboard is required. Arrows or WASD move, Z or J jumps, X or K fires,
  Q/E cycle weapons in both layouts, Enter starts or pauses and Escape backs out. A gamepad is
  out of scope for this release: the keyboard covers every action, and C2's action layer lets one
  be added later without changing any unit.
- **NFR7** **Audio respects the browser**: no sound plays before the player's first key press or
  click, and a mute toggle (M) is always available.
