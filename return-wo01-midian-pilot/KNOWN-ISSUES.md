# Known issues

- Phone and Quest results are unproven.
- **For Muse's audit, left alone on Isaac's word:** the game's own film audit flags `openingCine` shot 1 and `assuranceCine` shot 0 as blocked, in #76 and here. See `screenshots/side-by-side/film-*`.
- Buttresses, corner stones and doorstones have no colliders, so footprints stay unchanged. They overhang by 0.14 m, 0.11 m and 0.32 m at most.
- **Fixed in round 2:** `ch1NavPath` pushed an undefined waypoint when one point was left, and `ex3StepFollower` then threw.
