# WO01 Midian — report, round 4 (bold style)

Status: **built and rig-verified. Waiting for Muse's audit and Isaac's phone.** Not published, not deployed, not merged.
Branch: `claude/wo01-midian-bold`. "Before" always means #76.

## Isaac's feedback on round 3 (2026-12-25) and what was done

1. **Triangle band: keep, Midian only.** Kept. The code comment now says never to use it on Egyptian houses.
2. **Bricks above the door: remove.** Removed on every house.
3. **Corners too alike: vary them.** Each of the six houses and the hut now has its own corner stone: number of blocks, width, tone and wear. Worn houses have chipped edges, and some may miss a roof-corner cap.
4. **Wood posts sticking out at the top: remove.** Removed, on flat and thatched roofs.
5. **Buttresses: keep going.** Stepped stone piers now brace the blind walls of five houses, in each house's own stone. The house at 24,-6 has none, because a film camera stands beside it. The hut has none.

## 1. The style

Limewashed walls in four colours over a rough stone base, worn patches showing brick, dressed corner stones, stepped roof corners, thicker layered thatch, painted door surrounds. The band is on three houses and the hut. The header post and flat doorstone from round 2 stay.

It is visual only. Doors, windows, colliders and paths still come from the original code.

## 2. Screenshots

`screenshots/side-by-side/` (before on top, after below); full size in `before/` and `after/`. Same camera, light and chapter state. `7-*` shows the backs of the houses, where most buttresses are. `film-*` shows the two flagged film shots.

## 3. Numbers (#76 → now)

"With shadows" is the full frame. "View only" leaves out the shadow pass.

| Viewpoint | Draw calls, with shadows | Triangles, with shadows | Draw calls, view only | Triangles, view only |
|---|---|---|---|---|
| 1-street-gameplay | 1,205 → 1,189 (-16) | 305,825 → 311,677 (+5,852) | 480 → 466 (-14) | 149,575 → 152,501 (+2,926) |
| 1-street-close | 1,296 → 1,289 (-7) | 339,637 → 345,729 (+6,092) | 581 → 576 (-5) | 184,263 → 187,429 (+3,166) |
| 2-corner-gameplay | 1,288 → 1,278 (-10) | 349,366 → 355,218 (+5,852) | 618 → 610 (-8) | 202,176 → 205,102 (+2,926) |
| 2-corner-close | 1,193 → 1,184 (-9) | 339,386 → 345,454 (+6,068) | 524 → 517 (-7) | 192,556 → 195,698 (+3,142) |
| 2-opening-close | 1,055 → 1,047 (-8) | 277,070 → 282,998 (+5,928) | 385 → 379 (-6) | 129,880 → 132,882 (+3,002) |
| 3-sheepfold-gameplay | 1,466 → 1,451 (-15) | 373,575 → 379,643 (+6,068) | 758 → 744 (-14) | 233,231 → 236,157 (+2,926) |
| 3-sheepfold-close | 1,148 → 1,132 (-16) | 289,517 → 295,369 (+5,852) | 427 → 413 (-14) | 133,969 → 136,895 (+2,926) |
| 4-jethro-gameplay | 976 → 971 (-5) | 251,616 → 257,684 (+6,068) | 264 → 261 (-3) | 97,322 → 100,464 (+3,142) |
| 4-jethro-close | 844 → 839 (-5) | 228,122 → 234,094 (+5,972) | 176 → 173 (-3) | 81,652 → 84,698 (+3,046) |
| 5-interior | 888 → 886 (-2) | 298,006 → 304,290 (+6,284) | 282 → 282 (+0) | 162,444 → 165,802 (+3,358) |
| 6-side-stone | 1,028 → 1,016 (-12) | 255,672 → 261,524 (+5,852) | 315 → 305 (-10) | 101,018 → 103,944 (+2,926) |
| 6-back | 1,902 → 1,891 (-11) | 443,546 → 449,614 (+6,068) | 1,335 → 1,326 (-9) | 314,376 → 317,518 (+3,142) |
| 6-thatch | 829 → 821 (-8) | 231,338 → 237,190 (+5,852) | 114 → 108 (-6) | 75,964 → 78,890 (+2,926) |
| 6-thatch2 | 811 → 804 (-7) | 255,391 → 261,459 (+6,068) | 96 → 91 (-5) | 100,017 → 103,159 (+3,142) |
| 6-above | 1,278 → 1,268 (-10) | 319,271 → 325,123 (+5,852) | 563 → 555 (-8) | 163,897 → 166,823 (+2,926) |
| 6-hut | 649 → 623 (-26) | 181,085 → 180,397 (-688) | 287 → 273 (-14) | 118,517 → 118,173 (-344) |
| 6-inside-brick | 1,831 → 1,803 (-28) | 426,381 → 432,577 (+6,196) | 1,193 → 1,167 (-26) | 287,783 → 291,053 (+3,270) |
| 7-back-red | 1,979 → 1,949 (-30) | 451,899 → 458,095 (+6,196) | 1,411 → 1,383 (-28) | 321,433 → 324,703 (+3,270) |
| 7-back-jethro | 998 → 982 (-16) | 269,062 → 274,914 (+5,852) | 453 → 439 (-14) | 142,140 → 145,066 (+2,926) |
| 7-south-row | 1,303 → 1,287 (-16) | 314,519 → 320,371 (+5,852) | 586 → 572 (-14) | 159,613 → 162,539 (+2,926) |
| 7-east-thatch | 2,005 → 1,989 (-16) | 460,716 → 466,568 (+5,852) | 1,296 → 1,282 (-14) | 308,438 → 311,364 (+2,926) |
| 6-below | 723 → 720 (-3) | 263,020 → 269,088 (+6,068) | 55 → 54 (-1) | 116,550 → 119,692 (+3,142) |
| 1-flock-lead | 1,301 → 1,285 (-16) | 330,383 → 336,235 (+5,852) | 581 → 567 (-14) | 174,875 → 177,801 (+2,926) |

**The trade:** 2 to 30 fewer draw calls at every viewpoint, for about 5,900 to 6,300 more triangles (at most 2.6%). The hut view has 688 fewer triangles.
**Download:** 5,701,303 → 5,726,174 B, **+0.025 MB**. No new files.
**Texture memory:** one new 1024 x 1024 texture, drawn by code. About 5.6 MB of graphics memory (estimate, not measured).

## 4. Verified vs assumed

**Verified (headless Chromium, software rendering, against #76):**
- Syntax clean. No console errors in any check.
- Midian colliders, door positions and swing, prompts, ceilings, lights and player stopping points are identical.
- Film cameras: the game's own audit gives the same result, 51 of 53 clear. All 3,132 audit sight rays are unchanged. On a wider grid of 16,443 rays, none is newly blocked and one is newly clear.
- The two flagged Ch.3 shots were **not fixed and are not worse**, on a finer 3,600-point check of each:
  - `openingCine` shot 1: no change.
  - `assuranceCine` shot 0: nearby walls and objects cover 2,053 points, down from 2,122. Six single points along edges are newly covered.
- Flock: exactly 7 gathered, 0 routing errors in 1,564 frames, no sheep in a wall, 20 of 20 self-check runs arrive.
- Ch.3 stages and objective text are identical.
- Good Shepherd: start, staff grab, camp and first 30 seconds of night match. With the game's random numbers fixed, the wolf traces are identical for two seeds.
- Egypt, route, wilderness and Sinai build identically. (Egypt compared alone; see BUILD-TEST-NOTES.md.)
- A Ch.3 save is not altered by loading. No save code touched.

**Checked on the new build only:** Ch.2 "Find the well" loads without errors.

**Assumed / not tested:** S25 and Quest 3 speed and look; a hands-on playthrough; the full Good Shepherd night; Sandbox, CONTINUE order and the old Ch.1 save (code unchanged); other chapters.

**Visual overhang, no collider:** buttresses stand up to 0.14 m out from the wall, corner stones up to 0.11 m, the doorstone 0.32 m. A player pressed against a wall could see a stone very close. Check this on Quest.

Verdict (keep / adjust / revert) and date: __________
