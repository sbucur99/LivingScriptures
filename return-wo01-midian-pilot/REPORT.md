# WO01 Midian pilot — report

Status: **built and rig-verified. Waiting for Isaac's phone.** Not published, not deployed, not merged.

## 1. What changed (biggest first)

1. **Walls.** All six Midian houses and the Good Shepherd hut lose the dark, sharp red-brick / flat-block look. They now read as sun-dried mudbrick, mud plaster, or fieldstone. Each house keeps the material type it had.
2. **Stone base course** round every house, slightly uneven on top.
3. **Roof edge.** Flat roofs get a worn, uneven parapet instead of a dark board and square blocks. The roof top is packed earth instead of dark planks. Thatch has a thicker eave and a ridge.
4. **Doorways.** Timber lintel, shaded sides, and a flat worn threshold stone. Door leaves are the same, in the same place.
5. **Corners.** Mudbrick and plaster corners are softly rounded. The stone house has long-and-short corner stones.
6. **Per-house variation.** Small tone differences, darker at the foot and under thatch.
7. **Inside walls** use the same new surface, on the same plane.

Windows did not move and were not changed.

## 2. Screenshots

`screenshots/side-by-side/` is easiest on a phone (before on top, after below). Matched full-size shots are in `before/` and `after/`. Same camera, light, chapter state (Exodus Ch.3, LEAD THE FLOCK TO MOUNT HOREB).
Names: 1 street + flock lead, 2 corner + opening, 3 sheepfold, 4 Jethro's house, 5 interior, 6 extra angles (back, above, below, thatch, hut, open door).
The before shots were re-taken from the untouched #76 copy with the same script as the after shots.
Isaac's own 2026-12-24 phone screenshots were not in the repo, so the flock-lead angle is a match by description, not an overlay.

## 3. Numbers (before → after)

"With shadows" is the full frame. "View only" leaves out the shadow pass. VR draws the view twice.

| Viewpoint | Draw calls, with shadows | Triangles, with shadows | Draw calls, view only | Triangles, view only |
|---|---|---|---|---|
| 1-street-gameplay | 1,205 → 1,195 (-10) | 305,825 → 306,545 (+720) | 480 → 469 (-11) | 149,575 → 149,935 (+360) |
| 1-street-close | 1,296 → 1,295 (-1) | 339,637 → 340,597 (+960) | 581 → 579 (-2) | 184,263 → 184,863 (+600) |
| 2-corner-gameplay | 1,288 → 1,284 (-4) | 349,366 → 350,086 (+720) | 618 → 613 (-5) | 202,176 → 202,536 (+360) |
| 2-corner-close | 1,193 → 1,190 (-3) | 339,386 → 340,322 (+936) | 524 → 520 (-4) | 192,556 → 193,132 (+576) |
| 2-opening-close | 1,055 → 1,053 (-2) | 277,070 → 277,866 (+796) | 385 → 382 (-3) | 129,880 → 130,316 (+436) |
| 3-sheepfold-gameplay | 1,466 → 1,457 (-9) | 373,575 → 374,511 (+936) | 758 → 747 (-11) | 233,231 → 233,591 (+360) |
| 3-sheepfold-close | 1,148 → 1,138 (-10) | 289,517 → 290,237 (+720) | 427 → 416 (-11) | 133,969 → 134,329 (+360) |
| 4-jethro-gameplay | 976 → 977 (+1) | 251,616 → 252,552 (+936) | 264 → 264 (+0) | 97,322 → 97,898 (+576) |
| 4-jethro-close | 844 → 845 (+1) | 228,122 → 229,010 (+888) | 176 → 176 (+0) | 81,652 → 82,180 (+528) |
| 5-interior | 888 → 892 (+4) | 298,006 → 299,206 (+1,200) | 282 → 285 (+3) | 162,444 → 163,284 (+840) |
| 6-side-stone | 1,028 → 1,022 (-6) | 255,672 → 256,392 (+720) | 315 → 308 (-7) | 101,018 → 101,378 (+360) |
| 6-back | 1,902 → 1,897 (-5) | 443,546 → 444,482 (+936) | 1,335 → 1,329 (-6) | 314,376 → 314,952 (+576) |
| 6-thatch | 829 → 827 (-2) | 231,338 → 232,058 (+720) | 114 → 111 (-3) | 75,964 → 76,324 (+360) |
| 6-thatch2 | 811 → 810 (-1) | 255,391 → 256,327 (+936) | 96 → 94 (-2) | 100,017 → 100,593 (+576) |
| 6-above | 1,278 → 1,274 (-4) | 319,271 → 319,991 (+720) | 563 → 558 (-5) | 163,897 → 164,257 (+360) |
| 6-hut | 649 → 623 (-26) | 181,085 → 179,645 (-1,440) | 287 → 273 (-14) | 118,517 → 117,797 (-720) |
| 6-inside-brick | 1,831 → 1,809 (-22) | 426,381 → 427,061 (+680) | 1,193 → 1,170 (-23) | 287,783 → 288,103 (+320) |
| 6-below | 723 → 726 (+3) | 263,020 → 263,956 (+936) | 55 → 57 (+2) | 116,550 → 117,126 (+576) |
| 1-flock-lead | 1,301 → 1,291 (-10) | 330,383 → 331,103 (+720) | 581 → 570 (-11) | 174,875 → 175,235 (+360) |

**The trade, stated exactly:** draw calls fall at most viewpoints. They rise by 1 at Jethro's house (both shots), 4 inside it, and 3 looking straight up at a corner. Triangles rise by 680 to 1,200 per frame everywhere except the hut (0.2% to 0.4%). The work order says this trade is Isaac's to judge.

**Download:** index.html 5,701,303 → 5,723,803 B, **+0.0225 MB**. No new asset files. Three 512 px textures are drawn in code at load.

## 4. Verified vs assumed

**Verified (headless Chromium, software rendering, before and after builds compared):**
- Baseline index.html and all 214 assets match their sha256.
- All inline scripts pass a syntax check. No console errors on load, Ch.3 start, or the Ch.3 stages below.
- Midian colliders, door positions and swing, prompts, ceilings, lights and people counts are identical.
- Pushing the player into all six houses gives identical stopping points.
- Flock: exactly 7 gathered. Led round the houses, every sheep position logged at each waypoint is identical to #76, and no sheep entered a wall.
- Ch.3 stages from the flock lead to the departure load with the same objective text and the same Moses visibility.
- Good Shepherd: quest start, staff grab, camp, and the first 30 seconds of night give identical results.
- Film camera audit: same result (51 of 53 clear; the same 2 were already flagged in #76).
- Egypt, route, wilderness and Sinai build with identical geometry and colliders.
- A Ch.3 save loads and is not altered by loading. No save code is touched.

**Checked on the after build only:** Ch.2 "Find the well" in Midian loads without errors.

**Assumed / not tested:**
- S25 and Quest 3 speed, heat and look.
- The full Good Shepherd night to dawn, and a hands-on playthrough. Tests called the game's own functions; nobody walked it with a thumb.
- Sandbox writing nothing, CONTINUE order, and Isaac's old Ch.1 save. That code is unchanged, but these were not run.
- Shimmer in motion. None seen in stills.
- Noah chapters and Exodus Ch.1 and 4 to 10 were not played.

## 5. Risks

- The base course sticks out 5.5 cm and the threshold about 24 cm past the wall. They are visual only, so the player's collision is unchanged.
- The houses are much lighter than before. Check them in bright outdoor phone light.

## 6. For Isaac: yes or no

1. Keep the lighter tan mudbrick instead of the dark red brick?
2. Keep the packed-earth flat roofs instead of dark planks?
3. Keep the flat threshold stone at each door? It is a small new trim piece the order did not name.
4. Accept the small triangle increase in section 3?
5. Should the old sheep-routing bug in KNOWN-ISSUES.md get its own fix? It is in live #76 and was not touched.

Verdict (keep / adjust / revert) and date: __________
