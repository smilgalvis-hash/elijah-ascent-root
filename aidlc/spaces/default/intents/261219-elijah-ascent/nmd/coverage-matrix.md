# Coverage matrix — programme (streams seeded so far: foundation)

| Requirement | Owning unit(s) | Cited line | Seam owner | Status |
|---|---|---|---|---|
| NFR1 | U1 (rendering) | U1 BR1.2 "the canvas is scaled only by integers"; BR1.3 "Sprites are data" | — | settled; art owned by later streams |
| NFR2 | U1, U2 | U1 BR1.7 "No dependencies"; U2 AC2.6 | each owns its modules | settled multi-owner |
| NFR3 | U1 | U1 BR1.1 "Fixed timestep" | — | settled |
| NFR4 | U1, U2 | U1 BR1.6 "Pure where it can be"; U2 BR2.7 "Pure parsing and timing" | each owns its modules | settled multi-owner |
| NFR6 | U1 | U1 BR1.4 "The bindings are those of NFR6: keyboard only" (as amended) | — | settled; gamepad out of scope in NFR6 (Q3 A), Q/E-only cycling (Q2 A) |
| NFR7 | U2 | U2 BR2.6 "Autoplay respected" | U1 C2 maps `mute`; U2 acts on it | settled |
| FR13 | U2 (engine, jingles) | U2 BR2.3, BR2.4, BR2.8 | songs per screen: U6–U10 | settled multi-owner, cross-stream |
| FR14 | U2 (synthesis) | U2 BR2.5 "Effects are synthesised" | triggers: U4, U5 | settled multi-owner, cross-stream |

Every other requirement is owned by a later stream (unit-of-work-story-map); not checked here.

## Pre-screen

TypeSafe jev-1.14.0, run `20261219T184553Z-6d8850b4`. Uncheckable above 0.5: contracts 0.64, U1 plan 0.75,
U2 spec 0.51, U2 plan 0.68. Vague (soft, not asked): requirements 0.65, U2 spec 0.53. Contradiction ≤ 0.13.

## Undefined answers

none — `run.prescreen_sweeps` is off.
