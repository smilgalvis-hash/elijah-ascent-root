# Unit Dependencies — `261219-elijah-ascent`

| Unit | Depends on |
|---|---|
| U1 | — |
| U2 | U1 |
| U3 | U1, U2 |
| U4 | U3 |
| U5 | U4 |
| U6 | U5 |
| U7 | U2, U6 |
| U8 | U2, U6 |
| U9 | U2, U6 |
| U10 | U7, U8, U9 |

U7, U8 and U9 are independent of each other and can be built in parallel.
