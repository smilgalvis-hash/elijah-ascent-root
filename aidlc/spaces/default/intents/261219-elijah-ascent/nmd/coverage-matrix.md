# Coverage matrix — programme (streams seeded: foundation, hero, trials, ascent)

| Requirement | Owning unit(s) | Cited line | Seam owner | Status |
|---|---|---|---|---|
| FR1 (ascent) | U10 | U10 W1, AC10.1 | — | settled |
| FR2 (ascent) | U10 | U10 W2, BR10.5, BR10.6, AC10.2, AC10.3 | U1 C9 progress | settled, cross-stream (Q1 A, R1 A) |
| FR3 (hero) | U4 | U4 BR4.1 movement, BR4.2 jump | — | settled |
| FR4 (hero) | U4 | U4 AC4.3, AC4.4 | — | settled |
| FR5 (hero) | U3, U4 | U3 BR3.4 "Death and retry"; U4 BR4.4 "Hurt" | U3 owns retry | settled multi-owner |
| FR6 (hero) | U3, U4 (+ trials) | U3 BR3.1, BR3.2, BR3.3a; U4 AC4.8 | U3 publishes C5, C6 | settled multi-owner, cross-stream |
| FR6 (trials) | U7, U8, U9 (+ U3) | AC7.1, AC8.1, AC9.1 written route; each spec's W1 "Play the trial" | U3 C5, C6 (platforms, push, launch, backdrop, `down` exits) | settled multi-owner, cross-stream (Q1, Q2, Q4, R1, R2 A) |
| FR7 (hero) | U6 (+ trials) | U6 W1 "Fight an angel" | U6 publishes C8 | settled, cross-stream |
| FR7 (trials) | U7, U8, U9 (+ U6) | AC7.2, AC8.2, AC9.2 | U6 C8 | settled, cross-stream |
| FR8 (hero) | U5, U6 | U5 BR5.2; U6 W1.6 | — | settled multi-owner |
| FR9 (hero) | U5 | U5 BR5.3 "Energy is counted" | — | settled |
| FR10 (hero) | U5, U6 | U5 C7 damage table; U6 BR6.4 "Immunity shows" | U5 publishes C7 | settled multi-owner |
| FR10 (trials) | U7, U8, U9 (+ U5, U6) | AC7.3, AC8.3, AC9.3 | U5 C7, U6 reaction patterns | settled (Q3 A) |
| FR11 (hero) | U5 | U5 W1.2, BR5.4 | — | settled (ducking dropped, Q2 A) |
| FR12 (ascent) | U10 | U10 W3, AC10.4 | — | settled |
| FR13 (foundation) | U2 (engine, jingles) | U2 BR2.3, BR2.4, BR2.8 | songs per screen: U6–U10 | settled multi-owner, cross-stream |
| FR13 (hero) | U3, U6 (+ U2) | U3 BR3.4 stage song and `death`; U6 W1.2, W1.7 battle song | U3 stage, U6 chamber | settled multi-owner (Q1 A, R2 A) |
| FR13 (trials) | U7, U8, U9 (+ U3) | AC7.4, AC8.4, AC9.4 | U3 BR3.4 plays the C5 song | settled multi-owner, cross-stream |
| FR13 (ascent) | U10 (+ U2) | U10 BR10.3 "Three songs" | U2 C4 | settled, cross-stream |
| FR14 (foundation) | U2 (synthesis) | U2 BR2.5 "Effects are synthesised" | triggers: U4, U5 | settled multi-owner, cross-stream |
| FR14 (hero) | U3, U4, U5, U6 (+ U2) | U3 BR3.5 `hit-enemy`; U4 BR4.5; U5 W1.2, W1.3; U6 W1.3 `hit-angel` | U2 synthesises | settled multi-owner (Q4 A) |
| NFR1 (foundation) | U1 (rendering) | U1 BR1.2 "the canvas is scaled only by integers"; BR1.3 "Sprites are data" | — | settled; art owned by later streams |
| NFR1 (hero) | U3, U4 | U3 AC3.5; U4 AC4.5 | — | settled |
| NFR1 (trials) | U7, U8, U9 | each spec's Look and screenshots in AC7.1, AC8.1, AC9.1 | — | settled |
| NFR1 (ascent) | U10 | U10 BR10.4, AC10.5 | — | settled |
| NFR2 (foundation) | U1, U2 | U1 BR1.7 "No dependencies"; U2 AC2.6 | each owns its modules | settled multi-owner |
| NFR3 (foundation) | U1 | U1 BR1.1 "Fixed timestep" | — | settled |
| NFR4 (foundation) | U1, U2 | U1 BR1.6 "Pure where it can be"; U2 BR2.7 "Pure parsing and timing" | each owns its modules | settled multi-owner |
| NFR4 (hero) | U3, U5 | U3 BR3.8; U5 BR5.5 | — | settled |
| NFR5 (hero) | U4 | U4 AC4.5 | — | settled |
| NFR5 (trials) | U7, U8, U9 | each spec's Music "original" | — | settled |
| NFR6 (foundation) | U1 | U1 BR1.4 "The bindings are those of NFR6: keyboard only" (as amended) | — | settled; gamepad out of scope in NFR6 (Q3 A), Q/E-only cycling (Q2 A) |
| NFR6 (hero) | U4 (+ U1) | U4 BR4.1 bindings per C2 | U1 C2 | settled, cross-stream |
| NFR7 (foundation) | U2 | U2 BR2.6 "Autoplay respected" | U1 C2 maps `mute`; U2 acts on it | settled |
| NFR7 (ascent) | U10 (+ U2) | U10 AC10.1 | U2 BR2.6 | settled, cross-stream |

Every requirement FR1–FR14 and NFR1–NFR7 has an owner with a cited line. Per-stream pre-screens: each `<stream>-coverage-matrix.md`.
