# Coverage matrix — `trials`

| Requirement | Owning unit(s) | Cited line | Seam owner | Status |
|---|---|---|---|---|
| FR6 | U7, U8, U9 (+ U3) | AC7.1, AC8.1, AC9.1 written route; each spec's W1 "Play the trial" | U3 C5, C6 (platforms, push, launch, backdrop, `down` exits) | settled multi-owner, cross-stream (Q1, Q2, Q4, R1, R2 A) |
| FR7 | U7, U8, U9 (+ U6) | AC7.2, AC8.2, AC9.2 | U6 C8 | settled, cross-stream |
| FR10 | U7, U8, U9 (+ U5, U6) | AC7.3, AC8.3, AC9.3 | U5 C7, U6 reaction patterns | settled (Q3 A) |
| FR13 | U7, U8, U9 (+ U3) | AC7.4, AC8.4, AC9.4 | U3 BR3.4 plays the C5 song | settled multi-owner, cross-stream |
| NFR1 | U7, U8, U9 | each spec's Look and screenshots in AC7.1, AC8.1, AC9.1 | — | settled |
| NFR5 | U7, U8, U9 | each spec's Music "original" | — | settled |

## Pre-screen

TypeSafe jev-1.14.0, re-sweep run `20261219T190959Z-3667fc9c`. Every functional spec: uncheckable ≤ 0.40, contradiction ≤ 0.12. Vague (soft, not asked): U7 0.68, U8 0.69, U9 0.70, the trials' descriptive prose.

## Undefined answers

none — `run.prescreen_sweeps` is off.
