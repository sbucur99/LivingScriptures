# Review-time polish report

REVIEW-BUILD (what Isaac was reviewing) = `5edd3f6`, marked by `bfb29a9`. To return to it: `git checkout 5edd3f6 -- index.html assets/boards`, then commit. GitHub refused a tag push from this session, so the marker is a commit and a file.

Commits after it: `ed39472` 1, `b3ccafd` 2, `3862a42` 3, `3f4393a` 4, `72d48db` 5, `68d0112` 6, `45a9fc7` 7, `e2d3665` 8.
Pictures: `review-before-after.jpg`.

## Bugs fixed
1. Noah 4-5, inside the Ark: the sea stood chest-deep on the deck after playing on from an earlier scene. Two seas shared one shader.
2. Ch.2, after the watering film: a second Moses stood at the well while you play Moses.
3. All chapters: messages ran out unseen behind an open mini-game board. A check looked for a name that never existed. The same mistake stopped the VR turn setting updating from another tab. Already in #76.
4. Ch.7, return of the sea: Moses stood in the water; now on dry shore.
5. Ch.4, blood: canals, palace pool and pits were near-black; now red, with soft banks.

## Features repaired
1. Headset boards: gold buttons had a dark hole, still boards had the wrong backing, flock badges had the 7 off-centre. They now match flat.
2. Film cameras that started behind or inside something: Ch.2 walk home, Ch.4 promise, Ch.5 frogs warning, lice, darkness, Ch.9 thunder. Only camera positions moved.

## Polish (same style)
1. High priest's plate, stones and hem bells sit on him (Ch.10).
2. Staffs and spears no longer pass through heads (all chapters).
3. Marah's tree is a real tree (Ch.8). Crowds carry cloth bundles, not cubes (Ch.6-8).
4. Sapphire pavement is whole (Ch.9). Small waters lose the tile grid. The market pen's brown disc is soft trodden ground.

## Performance (draw calls; fewer is better)
| Scene | Before | After |
|---|---|---|
| Ch.5 worst moment | 3,999 | 3,248 |
| Ch.5 average of 107 scenes | 1,857 | 1,506 |
| Ch.6 worst moment | 3,381 | 2,724 |
| Ch.6 average of 42 scenes | 2,173 | 1,835 |
| Ch.1 worst moment | 3,827 | 2,988 |
| Noah 3 worst moment | 3,432 | 2,971 |
| Noah 4 worst moment | 3,858 | 3,413 |
| Ch.7 average of 46 scenes | 1,166 | 1,163 |
| Egypt from above, late plagues | 2,731 | 2,242 |
| Palace front | 575 | 431 |
| Columned throne hall | 331 | 299 |
| Street crowd | 372 | 350 |
| Noah farm | 410 | 293 |
| Noah town from above | 1,187 | 1,014 |

Triangles stayed about level: Ch.5 average 1.23 M to 1.25 M, Ch.6 1.30 M to 1.34 M, Noah 3 0.59 M. Joined pieces draw together even when part is out of view. No visual downgrade.

## Needs Isaac's call (yes / no)
1. Lice, locusts and some frogs (19 of 198) are inside Goshen. Flies, hail, livestock deaths and ash are not. Keep all three out of Goshen?
2. Frog heaps stay until the last plague, also in the throne hall. Clear them sooner?
3. Ch.4, 5 and 6 "witness" moments show two or more gold markers at once; the rule is one. Show one at a time?
4. ORGANIZE THE ANIMALS: STEP BACK covers part of the horses count. Move the button?
5. Film shots still partly blocked, as before: Ch.4 opening, bricks end, seven days; Ch.5 opening, frogs morning, hail; Ch.6 opening, destroyer. Moving them changes framing. Do it?

## Verified
- Smoke 17/17, no errors, on the final build. Film audits: Ch.3 53/53 clear; Ch.6 21/29, the same as before.
- Colliders, doors, action points and ground match the build of fixes 1.
- 828 narration lines all have a recording; timed film lines fit their shots.
- Twelve kinds of broken save open safely. About 170 Exodus stages resume (rerun on the final build).
- Markers are hidden in films. Ch.3 markers all work.
- A test player played all 17 chapters to the end on the final build: no console errors, one harmless warning (Ch.1 escort squeezes past a blocked spot). Some repeat Ch.5 runs also logged a black-screen warning; a recorder showed the fade was already lifting and the sped-up test had outrun it.
- RESTART ADVENTURE: Keep keeps; Erase clears only that adventure, tried with Exodus while Noah had a save.

## Not verified
- A real phone, Quest or PC: frame rate, touch feel and comfort. Headset boards were checked by running the game's own headset painter in a browser.
