# Normandy audit

## Run 20261219T201022Z-ca51d99c — all-streams
- #1 U1: ready-for-construction → in-progress (claim, Sir Gawain); in-progress → blocked (build-failure: GitHub has no upload). Human unblocked: MR !1 opened by hand with evidence on `nmd-evidence`; blocked → agentic-review.

## Run 20261220T002351Z-2a2ba8e1 — all-streams
- Start 2026-12-20T00:23:51Z, scope all-streams, orchestrator Sir Kay.
- #1 U1: !1 merged by the human from agentic-review; issue reopened, agentic-review → human-review by hand, human-review → done (row 17), rollup sealed.
- #2 U2: ready-for-construction → in-progress (Sir Gareth); → agentic-review (!2); panel round 1 PASS (Sir Galahad, Sir Percival) → human-review; !2 merged on the human's standing instruction → done (row 17), rollup sealed.
- #3 U3: ready-for-construction → in-progress (Sir Tristan); → agentic-review (!3); panel round 1 (four reviewers) → changes-requested (row 12): F1 blocking, F2 advisory applied.
- End 2026-12-20T01:27:01Z.

## Run 20261220T012709Z-cee21d0d — all-streams
- #3 U3: changes-requested → in-progress (rework round 2, Sir Tristan); → agentic-review; panel round 2 PASS (four reviewers, F1 and F2 resolved) → human-review; !3 merged on the human's standing instruction → done (row 17), rollup sealed.
- #4 U4: ready-for-construction → in-progress (Sir Lancelot); → agentic-review (!4); panel round 1 → changes-requested (row 12): F1 blocking (fire during knockback); F2 dropped as its duplicate.
- End 2026-12-20T02:06:41Z.

## Run 20261220T020652Z-11e75632 — all-streams
- #4 U4: changes-requested → in-progress (rework round 2, Sir Lancelot); → agentic-review; panel round 2 PASS (F1 resolved) → human-review; !4 merged on the human's standing instruction → done (row 17), rollup sealed.
- #5 U5: ready-for-construction → in-progress (Sir Gawain; paused by a host usage limit, resumed); → agentic-review (!5); a host-killed panel start was retried after its stale note lock; panel round 1 → changes-requested (row 13): F1 advisory applied.
- End 2026-12-20T05:35:02Z.

## Run 20261220T053504Z-98960ed0 — all-streams
- #5 U5: changes-requested → in-progress (rework round 2, Sir Gawain); → agentic-review; panel round 2 PASS (F1 resolved) → human-review; !5 merged on the human's standing instruction → done (row 17), rollup sealed.
- #6 U6: ready-for-construction → in-progress (Sir Gareth); → agentic-review (!6); panel round 1 → changes-requested (row 12): F1 blocking.
- End 2026-12-20T06:13:13Z.

## Run 20261220T061315Z-4259d48d — all-streams
- #6 U6: changes-requested → in-progress (rework round 2, Sir Gareth); → agentic-review; panel round 2 PASS (F1 resolved) → human-review; !6 merged on the human's standing instruction → done (row 17), rollup sealed.
- #7 U7: ready-for-construction → in-progress (Sir Tristan; paused by a host usage limit, resumed); → agentic-review (!7); panel round 1 PASS → human-review; !7 merged → done (row 17), rollup sealed.
- #8 U8: ready-for-construction → in-progress (Sir Lancelot, concurrently); → agentic-review (!8); both reviewers found the branch conflicting after !7 merged → panel aborted as conflicted → changes-requested, no round spent.
- #9 U9: ready-for-construction → in-progress (Sir Gawain, concurrently); → agentic-review (!9); conflicting after !7 merged → panel aborted as conflicted → changes-requested, no round spent.
- End 2026-12-20T10:38:39Z.

## Run 20261220T103842Z-8e463bde — all-streams
- #8 U8: minorconflict classify → code conflict (two registries), so a builder rebase; changes-requested → in-progress (Sir Lancelot, rework round 2 — the plan's round 1 was refused by build start); → agentic-review; panel round 1 → changes-requested (row 12): F1 blocking, F3 advisory applied, F2 dropped as F1's duplicate. Pre-screen unreachable.
- #9 U9: conflicted rework planned; held back by the orchestrator so it rebases once, after U8 merges into the same two registries.
- End 2026-12-20T10:51:44Z.

## Run 20261220T105146Z-186c1166 — all-streams
- #8 U8: changes-requested → in-progress (rework round 2, Sir Lancelot); → agentic-review; panel round 2 PASS (F1, F3 resolved) → human-review; !8 merged on the human's standing instruction → done (row 17), rollup sealed.
- #9 U9: minorconflict classify → code conflict; changes-requested → in-progress (Sir Gawain, rebase rework, launched as round 2 — the plan's round 1 is refused by build start); → agentic-review (!9, rebased onto !7 and !8); panel round 1 → changes-requested (row 12): F1 blocking.
- End 2026-12-20T11:13:58Z.

## Run 20261220T111400Z-a983c257 — all-streams
- #9 U9: changes-requested → in-progress (rework round 2, Sir Gawain); → agentic-review; panel round 2 PASS (F1 resolved) → human-review; !9 merged on the human's standing instruction → done (row 17), rollup sealed.
- #10 U10: ready-for-construction → in-progress (Sir Gareth); → agentic-review (!10); panel round 1 PASS (one reviewer, Sir Galahad, all four lenses) → human-review; !10 merged on the human's standing instruction → done (row 17), rollup sealed.
- End 2026-12-20T15:49:30Z.
