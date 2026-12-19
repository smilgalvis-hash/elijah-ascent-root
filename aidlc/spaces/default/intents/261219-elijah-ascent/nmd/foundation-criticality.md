# Criticality — `foundation`

`trivial`: 1 reviewer (design-spec, standards, ux if tagged). `minor`: 1 (+ correctness-tests).
`standard`: 1 (+ security if tagged). `critical`: one reviewer per applicable lens, 4–5.

| Unit | Criticality | Lenses | Demo | Estimate | Why that criticality |
|---|---|---|---|---|---|
| U1 Engine core | `critical` | `ux` | `interactive` | 5h | publishes C1, C2, C3 and C9, the contracts every later unit is built on |
| U2 Chiptune audio | `standard` | `ux` | `interactive` | 5h | publishes C4, but a wrong note costs a replay, not a rebuild |

`critical`: 1 of 2 · Pareto `ceil(units / 5)` = 1.

**[Answer]:** ok — "criticality ok." (carried: the re-derived table is unchanged)
