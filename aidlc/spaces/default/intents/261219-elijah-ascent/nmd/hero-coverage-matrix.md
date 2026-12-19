# Coverage matrix — `hero`

| Requirement | Owning unit(s) | Cited line | Seam owner | Status |
|---|---|---|---|---|
| FR3 | U4 | U4 BR4.1 movement, BR4.2 jump | — | settled |
| FR4 | U4 | U4 AC4.3, AC4.4 | — | settled |
| FR5 | U3, U4 | U3 BR3.4 "Death and retry"; U4 BR4.4 "Hurt" | U3 owns retry | settled multi-owner |
| FR6 | U3, U4 (+ trials) | U3 BR3.1, BR3.2, BR3.3a; U4 AC4.8 | U3 publishes C5, C6 | settled multi-owner, cross-stream |
| FR7 | U6 (+ trials) | U6 W1 "Fight an angel" | U6 publishes C8 | settled, cross-stream |
| FR8 | U5, U6 | U5 BR5.2; U6 W1.6 | — | settled multi-owner |
| FR9 | U5 | U5 BR5.3 "Energy is counted" | — | settled |
| FR10 | U5, U6 | U5 C7 damage table; U6 BR6.4 "Immunity shows" | U5 publishes C7 | settled multi-owner |
| FR11 | U5 | U5 W1.2, BR5.4 | — | settled (ducking dropped, Q2 A) |
| FR13 | U3, U6 (+ U2) | U3 BR3.4 stage song and `death`; U6 W1.2, W1.7 battle song | U3 stage, U6 chamber | settled multi-owner (Q1 A, R2 A) |
| FR14 | U3, U4, U5, U6 (+ U2) | U3 BR3.5 `hit-enemy`; U4 BR4.5; U5 W1.2, W1.3; U6 W1.3 `hit-angel` | U2 synthesises | settled multi-owner (Q4 A) |
| NFR1 | U3, U4 | U3 AC3.5; U4 AC4.5 | — | settled |
| NFR4 | U3, U5 | U3 BR3.8; U5 BR5.5 | — | settled |
| NFR5 | U4 | U4 AC4.5 | — | settled |
| NFR6 | U4 (+ U1) | U4 BR4.1 bindings per C2 | U1 C2 | settled, cross-stream |

## Pre-screen

TypeSafe jev-1.14.0, re-sweep run `20261219T190956Z-ee175041`. Every functional spec: uncheckable ≤ 0.33, contradiction ≤ 0.26. Vague (soft, not asked): U3 0.52.

## Undefined answers

none — `run.prescreen_sweeps` is off.
