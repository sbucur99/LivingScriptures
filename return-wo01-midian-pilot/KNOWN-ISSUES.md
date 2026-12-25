# Known issues

- Phone and Quest results are unproven.
- **Fixed this round:** `ch1NavPath` pushed an undefined waypoint when one point was left, and `ex3StepFollower` then threw.
- **Already in #76, not changed:** the game's own film audit flags `openingCine` shot 1 and `assuranceCine` shot 0 as blocked. Fixing them would change film framing, which is a stop-and-ask item. Nobody has confirmed by eye that they look wrong.
- On the lowest thatched house the header post sits partly behind the eave.
