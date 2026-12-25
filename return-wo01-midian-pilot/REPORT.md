# WO01 Midian — report, round 2

Status: **built and rig-verified. Waiting for Isaac's phone.** Not published, not deployed, not merged.

## Isaac's verdict on round 1 (2026-12-25)

1. New walls: **no.** He prefers the old shape and style.
2. Packed-earth roof: he was not sure what the change was. The old roof is back with the old houses.
3. Doorstone and header post: **keep both.**
4. Small triangle increase: he thought it should be fine. It is now smaller still.
5. Sheep-routing bug: **fix it.**

Round 1 is parked in git history (commit "WO01: Midian architecture kit pilot"), not deleted.

## 1. What changed from #76

1. **Header post** over the door of all six Midian houses and the Good Shepherd hut.
2. **Flat doorstone** at the same seven doors, in the game's existing stone.
3. **Sheep-routing bug fixed.** The flock no longer throws an error when routing round a house.

Walls, corners, roofs, windows, door leaves and colours are the #76 originals.

## 2. Screenshots

`screenshots/side-by-side/` (before on top, after below); full size in `before/` and `after/`. Same camera, light and chapter state.

## 3. Numbers (#76 → now)

"With shadows" is the full frame. "View only" leaves out the shadow pass.

| Viewpoint | Draw calls, with shadows | Triangles, with shadows | Draw calls, view only | Triangles, view only |
|---|---|---|---|---|
| 1-street-gameplay | 1,205 → 1,207 (+2) | 305,825 → 306,113 (+288) | 480 → 481 (+1) | 149,575 → 149,719 (+144) |
| 1-street-close | 1,296 → 1,298 (+2) | 339,637 → 339,925 (+288) | 581 → 582 (+1) | 184,263 → 184,407 (+144) |
| 2-corner-gameplay | 1,288 → 1,290 (+2) | 349,366 → 349,654 (+288) | 618 → 619 (+1) | 202,176 → 202,320 (+144) |
| 2-corner-close | 1,193 → 1,195 (+2) | 339,386 → 339,674 (+288) | 524 → 525 (+1) | 192,556 → 192,700 (+144) |
| 2-opening-close | 1,055 → 1,056 (+1) | 277,070 → 277,218 (+148) | 385 → 385 (+0) | 129,880 → 129,884 (+4) |
| 3-sheepfold-gameplay | 1,466 → 1,468 (+2) | 373,575 → 373,863 (+288) | 758 → 759 (+1) | 233,231 → 233,375 (+144) |
| 3-sheepfold-close | 1,148 → 1,150 (+2) | 289,517 → 289,805 (+288) | 427 → 428 (+1) | 133,969 → 134,113 (+144) |
| 4-jethro-gameplay | 976 → 978 (+2) | 251,616 → 251,904 (+288) | 264 → 265 (+1) | 97,322 → 97,466 (+144) |
| 4-jethro-close | 844 → 846 (+2) | 228,122 → 228,410 (+288) | 176 → 177 (+1) | 81,652 → 81,796 (+144) |
| 5-interior | 888 → 890 (+2) | 298,006 → 298,294 (+288) | 282 → 283 (+1) | 162,444 → 162,588 (+144) |
| 6-side-stone | 1,028 → 1,030 (+2) | 255,672 → 255,960 (+288) | 315 → 316 (+1) | 101,018 → 101,162 (+144) |
| 6-back | 1,902 → 1,904 (+2) | 443,546 → 443,834 (+288) | 1,335 → 1,336 (+1) | 314,376 → 314,520 (+144) |
| 6-thatch | 829 → 831 (+2) | 231,338 → 231,626 (+288) | 114 → 115 (+1) | 75,964 → 76,108 (+144) |
| 6-thatch2 | 811 → 813 (+2) | 255,391 → 255,679 (+288) | 96 → 97 (+1) | 100,017 → 100,161 (+144) |
| 6-above | 1,278 → 1,280 (+2) | 319,271 → 319,559 (+288) | 563 → 564 (+1) | 163,897 → 164,041 (+144) |
| 6-hut | 649 → 653 (+4) | 181,085 → 181,277 (+192) | 287 → 289 (+2) | 118,517 → 118,613 (+96) |
| 6-inside-brick | 1,831 → 1,835 (+4) | 426,381 → 426,693 (+312) | 1,193 → 1,196 (+3) | 287,783 → 287,951 (+168) |
| 6-below | 723 → 725 (+2) | 263,020 → 263,308 (+288) | 55 → 56 (+1) | 116,550 → 116,694 (+144) |
| 1-flock-lead | 1,301 → 1,303 (+2) | 330,383 → 330,671 (+288) | 581 → 582 (+1) | 174,875 → 175,019 (+144) |

**The trade:** 1 to 4 more draw calls and 148 to 312 more triangles per frame (about 0.1% of triangles).
**Download:** 5,701,303 → 5,702,314 B, **+0.001 MB**. No new textures or files.

## 4. Verified vs assumed

**Verified (headless Chromium, software rendering, against #76):**
- Syntax clean. No console errors in any check.
- Midian colliders, door positions and swing, prompts, ceilings and player stopping points are identical.
- Flock: exactly 7 gathered, no sheep in a wall. Routing errors on the test walk: **30 frames → 0 of 1,564**.
- The game's own flock self-check crashed in #76. Now 20 of 20 runs arrive, 0 stuck, 0 teleports.
- Ch.3 stages, film camera audit, and Good Shepherd (start, staff grab, camp, first 30 seconds of night) are identical.
- Egypt, route, wilderness and Sinai build identically. (Egypt compared alone; see BUILD-TEST-NOTES.md.)
- A Ch.3 save is not altered by loading. No save code touched.

**Checked on the new build only:** Ch.2 "Find the well" loads without errors.

**Assumed / not tested:** S25 and Quest 3 speed and look; a hands-on playthrough; the full Good Shepherd night; Sandbox, CONTINUE order and the old Ch.1 save (code unchanged); other chapters. The route function is shared with other followers in the game, who get the same fix; those scenes were not replayed.

## 5. Open point

The work order's main goal, better-looking walls, is **not met**: Isaac kept the originals. Any next attempt should keep their shape and style.

Verdict (keep / adjust / revert) and date: __________
