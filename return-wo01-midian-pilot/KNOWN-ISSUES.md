# Known issues

## Already in live #76, not changed here

**Sheep routing error.** `ch1NavPath` can add an empty waypoint at the end of a route: in its last loop, `bi=ai+1` can equal `pts.length`, so `out.push(pts[bi])` pushes `undefined`. `ex3StepFollower` then throws. The game catches it, but chapter updates are cut short for that frame.
- Seen on 30 of 1,564 frames while leading the flock between the two south houses, identically before and after.
- The game's own `debugSimFollowers` check fails with the same error on both builds.
- Likely fix: push `pts[Math.min(bi,pts.length-1)]`. Not tested. It is gameplay code, so it needs its own go-ahead.

**Two film shots** (`openingCine` shot 1, `assuranceCine` shot 0) are flagged as blocked by the game's own audit, on both builds.

## This pilot

- Phone and Quest results are unproven.
- `exKitHouse` supports flat and thatched houses only. Other regions may need more variants.
- Soft mud-wash patches on the brick blur the joints in places. This is intended as wear; Isaac may want less.
- Door leaves were not replaced or proposed.
