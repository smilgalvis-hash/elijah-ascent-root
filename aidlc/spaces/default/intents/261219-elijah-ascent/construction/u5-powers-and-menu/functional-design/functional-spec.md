# Functional Specification — U5 Powers, weakness cycle and weapon menu

`elijah-ascent`. `FR8`, `FR9`, `FR10`, `FR11`, `FR14`, `NFR4`. Owns contract C7.

## How it works now

Elijah fires only the Light Bolt. Progress (C9) can record owned powers, but nothing uses them.

## The powers

| Weapon id | Name | Granted by | What it does | Energy per use |
|---|---|---|---|---|
| `light-bolt` | Light Bolt | (always) | U4's bolt and charge | 0 |
| `whirlwind` | Whirlwind | Kerubiel | First press: a ring of four wind spirals orbits Elijah at a 20-pixel radius, blocking projectiles and hurting touching enemies. Second press: the ring flies forward at 3 pixels per step, spreading. | 3 |
| `living-coal` | Living Coal | Seraphiel | Lobs a glowing coal in an arc (vertical speed −4, horizontal 2). On touching ground it bursts into three small flames that run along the floor for 40 steps. Up to two at a time. | 1 |
| `trumpet-call` | Trumpet Call | Gabriel | Elijah lifts a golden horn of light. A tall sonic wave (16×64) travels forward at 3.5 pixels per step, passing through walls, and the screen shakes 2 pixels for 8 steps. One at a time. | 4 |

Each power has 28 energy, refilled at stage start and by energy orbs.

## The weakness cycle

`damageAgainst(weaponId, targetId)` for the angels:

| Weapon \ Angel | Kerubiel | Seraphiel | Gabriel |
|---|---|---|---|
| Light Bolt (medium, Great) | 1 (2, 3) | 1 (2, 3) | 1 (2, 3) |
| Whirlwind | **0** (immune) | **4** + reaction | 1 |
| Living Coal (per flame) | 1 | **0** (immune) | **4** + reaction |
| Trumpet Call | **4** + reaction | 1 | **0** (immune) |

Ordinary enemies take Light Bolt 1/2/3, Whirlwind 2, Living Coal 2 and Trumpet Call 3. A weakness
hit sets `reaction: true` in the hit result, and U6 plays the angel's reaction.

## Workflows

### W1 — Switch power

1. With powers owned, Q/E cycles through owned weapons in table order, playing
   `weapon-switch`. Elijah's tunic and mantle recolour, and the HUD shows the energy bar.
2. Enter pauses. A menu panel lists owned weapons with their icon, name and energy bar, and the
   current one is marked. Up and down choose, playing `select`, Enter equips and resumes, Escape resumes unchanged.
3. Firing a power plays its own effect (`whirlwind`, `living-coal`, `trumpet-call`) (`FR14`). Firing with
   too little energy fires nothing.

### W2 — Try every power without playing the trials

1. The engineer opens `?stage=test&powers=all`, which grants every power for that session only.
2. Each power can be fired at a training dummy in the test stage, which shows the damage it took
   against each angel id as floating numbers.

## Rules

- **BR5.1** **The table is the truth**: damage comes from one table in `src/combat/damage-table.js`,
  and no weapon or angel hard-codes damage (`FR10`).
- **BR5.2** **Power palettes**: Whirlwind is a sky-blue tunic with a silver mantle, Living Coal an
  ember-orange tunic with a dark red mantle, and Trumpet Call a gold tunic with a royal purple mantle
  (`FR8`).
- **BR5.3** **Energy is counted, not guessed**: energy never goes below 0 or above 28, a shot that
  costs more than is left does not fire, and the HUD bar shows the exact segments (`FR9`).
- **BR5.4** **Pause freezes everything**: no entity updates and no timers run while paused (`FR11`).
- **BR5.5** **Pure**: the damage table, energy accounting and weapon cycling are tested with
  `node --test` (`NFR4`).

## Acceptance criteria

- **AC5.1** Every cell of the weakness table is asserted by a test · `FR10`
- **AC5.2** With 2 energy left, Whirlwind does not fire and energy stays 2 · `FR9`
- **AC5.3** Cycling skips unowned powers and wraps around · `FR11`
- **AC5.4** Screenshots of the pause menu and of Elijah wearing each power's palette · `FR8`, `FR11`
- **AC5.5** The training dummy shows 4 for Trumpet Call against `kerubiel` · `FR10`
- **AC5.6** `node --test` passes · `NFR4`
