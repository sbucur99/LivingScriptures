# Overnight showcase — morning report

**Branch:** `claude/overnight-showcase` (starts from the approved Midian work, `1208ad9`). Not merged, not published.

**In short:** every region, person, animal and most props now share one art style, and most views draw fewer objects per frame than #76. The 17 chapter starts load without errors. Nothing has been tried on a real phone or headset yet. That is the main thing to judge.

Start with `screenshots/side-by-side/`. Left is #76, right is this branch.

## Judge these first

1. **Frame rate on the S25 and Quest 3.** Fewer draw calls, but each pixel costs more (see Performance).
2. **Choppable trees — prototype.** Real bark, roots, sawn ends with rings, and new logs and chopping stump, in both the shepherd quest and Noah Ch.2. The gold cloth band is kept on Noah's marked trees and still goes when the tree is felled. Same trees, colliders, chop counts and log sizes.
3. **Golden calf — prototype, new model.** One cast sculpture of a young bull with a tooled collar and engraved lines (Exodus 32:4, "fashioned it with a graving tool"). Same platform, place, facing and near the same size (horns about 0.1 m taller). The tooling pattern is my artistic choice.
4. **Models you had already approved.** Horse, goat, camel, wolf, dog, cat, jars, palms and tree crowns were reshaped, because you asked for animals and props to be polished. Sheep, donkey and cow kept their shape and got better coats.
5. **Egypt's throne hall.** Painted walls, gold and a star ceiling are new. The wall signs are decoration, not readable text.

## Phone boards, faces, the hail tree and the fighters (newest)

You asked for these four after seeing the pictures.  Before and after: `screenshots/followup/`.

1. **Boards on phones.** On a phone the picture now fills the height on the left, and the same words, meter and buttons stand on the right. The pictures are about 1.5 to 2.7 times taller (battle 117 → 310 points, pitch 132 → 279, leaks 158 → 335). Every button stays at least 44 points high. Measured at 780×360, 740×310 and 900×410: nothing is cut off, covered or scrolled. Computer and larger screens are unchanged. Sorting, bricks, hammer and dodge keep their old layout, and so do the boards that are one full picture.
2. **Faces.** You were right. People more than about 20 m away changed to a light copy that had no eyes, brows or mouth, and the biggest crowds had no face at all. Both now have them. Headcloths no longer cross the face in the crowds.
3. **The hail tree.** Your screenshot shows the tree from before this branch: a shrunken crown with bare rods through it. This branch had already replaced it, but the torn crown looked like cut card, so it is redone: three leafy boughs left, two stripped to points, torn boughs on the ground. After the locusts it is bare, as before.
4. **The fighters.** They were not as good as the pictures: dot eyes, no real beard, a helmet like a sun hat. They now have the villagers' faces, full beards, bronze helmets with neck guards, painted shields with rims and rivets, wrist guards and hemmed tunics. Same 60 a side, same places, same moves. Only the men within 9 m are drawn in full.

| Battle view | Draw calls, before → now | Triangles, before → now |
|---|---|---|
| From the hilltop | 670 → 684 | 1,245k → 1,242k |
| Whole field | 171 → 171 | 606k → 569k |
| Standing among Israel | 220 → 248 | 937k → 967k |
| Standing among Amalek | 139 → 167 | 598k → 627k |

"Before" here is this branch before this change, not #76. No download was added. Not tried on a real phone or headset.

## Mini-game pictures (added after the overnight run)

Left is before, right is after: `screenshots/boards/`.

1. **23 boards and pages** now use pictures rendered from 3D scenes: dock fishing, basket weaving, blood on the door, run to the sea, battle and arms, dig, whittling, brickmaking, look-out, packing, pitch, plank, covering, beam, leaks, sorting, dodging and the ark's door; plus the palace art, the family chart and the eight tabernacle pictures (counted as one).
2. **How they play is unchanged.** Rules, timing, words, touch areas and saves were not edited. Checked with the same touches on #76 and this branch: 9 of 9 animals sorted, covering pulled, leak plugged, same board sizes.
3. **Prophets, blood and hidden finds:** the door is colour only, no gore. The dig ground shows nothing about what is buried.
4. **Download:** about 2 MB more in total, in `assets/boards/` (97 small files), loaded in the background per chapter. If a picture is missing, the old drawing shows instead.
5. **When publishing, the `assets/boards/` folder must go up with `index.html`.**
6. **Family chart:** two small lines ran under the name boxes; the same words now sit clear of them.
7. **Headset fix:** moving drawings showed as a plain tan box in the headset copy of a board. They now show. The dark swirl on gold buttons in the headset was there before and is still there; an earlier note in the code asks for it to be timed on a real headset first.
8. **Not done:** the ~60 optional examine pictures stay switched off, as decided on Nov 26. The menu paintings, map and badges were not touched.
9. **Not tested:** real phone, real headset. The headset view was checked by running the game's own headset painter here.

## What changed, stage by stage

| Stage | Commit | What changed |
|---|---|---|
| 1 Midian | `b8513df` | Ground, rock, sky, roads, plants, ceilings. Round-4 houses kept: varied corners, buttresses, no bricks over doors, no roof posts, triangle band only here |
| 2 Bugs | `2e1fde7` | Six blocked film shots: two in Ch.3, one in Ch.2, three in Ch.6 |
| 3 Surfaces | `1ed6e80` | Brick, stone, wood, plaster and water repainted; soft shorelines; daylight fill |
| 4 Stone | `c1a7e1b` | Carved slot canyon, layered cliffs, split boulders, Rephidim slabs, dig-game stones |
| 5 Houses | `631094e` | Egypt: plaster and painted cornice. Noah: timber and fieldstone. Sinai: woven tents |
| 6 People | `4c33e63` | One body standard for everyone, varied robes, skin, hair, beards, headwraps |
| 7 Animals | `1c4a543` | Smooth bodies, real legs and hooves, coats |
| 8 Props | `956a369` | Tools, jars, chests, player hands, chariots, grass, trees. *This commit alone has a grass glitch, fixed in the next one* |
| Polish 1–3 | `e6f9f12` `eacbb0a` `fe32792` | Red Sea, burning bush, cloud pillar, flood sea, rainbow, tabernacle, clouds |
| Polish 4 | `2fdfeb6` `540f4bf` `8072da4` | Egypt's palace, hail-torn olives, softer hills, lighter far plants |
| Nights | `4ff32e1` `7678f6d` | Stars, cool night light, real shore for the flood vision, felled trees |
| Polish 5–6 | `7100181` `72ad2f0` | Flames, Nile fields and ditches, mud bricks, boulders, house lamps, storm clouds |
| Polish 7 | `7b78333` | Up to 30% fewer triangles in Egypt; no visible difference in 18 of 18 views |
| Polish 8–9 | `a4442dc` `b8272d3` | Gravel, sandstone grain, rounder boulders, cheaper noise lookups |
| Polish 10–12 | `0e4cb85` `110bde7` `086ae23` | Leafy tree crowns seen from below, crisp gravel up close, Ark planks showing through the pitch |
| Trees and calf | *newest commit* | Bark, logs, stump and sculpted golden calf, as asked after the first report |

`1a4799b` has no title. It is a harmless work-in-progress save.

## Performance

| View | Draw calls, #76 → now | Triangles, #76 → now |
|---|---|---|
| Midian well | 1,138 → 857 (-25%) | 341k → 458k (+34%) |
| Midian from above | 1,414 → 1,017 (-28%) | 378k → 462k (+22%) |
| Egypt market | 4,302 → 2,617 (-39%) | 1,369k → 1,472k (+8%) |
| Egypt, Goshen | 3,868 → 2,362 (-39%) | 1,494k → 1,524k (+2%) |
| Egypt from above | 4,977 → 3,097 (-38%) | 1,632k → 1,678k (+3%) |
| Sinai camp | 606 → 339 (-44%) | 354k → 441k (+25%) |
| Marah | 52 → 66 (+27%) | 203k → 240k (+19%) |
| Red Sea road | 137 → 140 (+2%) | 321k → 317k (-1%) |
| Slot canyon | 25 → 22 (-12%) | 19k → 52k (+175%) |
| Shepherd quest | 1,185 → 626 (-47%) | 200k → 368k (+84%) |
| Noah village | 2,772 → 2,068 (-25%) | 460k → 476k (+4%) |
| Ark finished | 2,705 → 2,311 (-15%) | 430k → 509k (+19%) |
| Flood | 2,515 → 2,212 (-12%) | 339k → 409k (+20%) |
| Noah's marked trees | 248 → 178 (-28%) | 116k → 117k (+1%) |
| Shepherd acacias | 80 → 50 (-38%) | 103k → 145k (+41%) |
| Golden calf | 518 → 271 (-48%) | 346k → 515k (+49%, mostly the crowd; the calf is 11k) |

The last three rows are close-up test views and are not in the count below. The full table was not remeasured after the bark change.

Over 90 matching views, draw calls fell in 77 and rose slightly in 13. Those 13 are the open desert, the Red Sea road and the canyon exit, and all stay under 145. The heaviest view in the game went from 4,977 to 3,097 draw calls.

Full numbers per stage: `BUILD-TEST-NOTES.md`. Open issues: `KNOWN-ISSUES.md`. Sources: `LICENCES.md`.

**The catch.** On this machine's software renderer, a frame takes about 28–48% longer than #76 at the same resolution (Sinai +28%, Egypt +29%, Midian +48%). Surfaces do more work per pixel. A real graphics chip behaves differently, so this only says "test it", not "it is slow". If it is slow, set Graphics quality to **Low** first: it lowers resolution, which is exactly this cost.

## Bugs

**Fixed**
1. Six blocked film shots (stage 2), including the two in Chapter 3.
2. A second Ark visible in wide Noah shots.
3. The flood vision sat in a pit in the cliff.
4. Chopped trees' crowns floated free of the trunk.
5. A wedge of ground cutting through roads in dips.
6. Black discs where the holes dug for water should be.

**Flagged, not touched**
1. Film shots still partly blocked, same as #76: Ch.4 `openingCine` 1, `bricksEndCine` 2, `sevenDaysCine` 1; Ch.5 `openingCine` 1, `frogsMorningCine` 0 and 1, `hailStormCine` 3; Ch.6 `openingCine` 0 and several in `destroyerCine`.
2. A small lighter rectangle at the end of the Horeb path.
3. The medallion hidden in the throne-hall ceiling, already so in #76.

## My assumptions

1. "Polish" outranked the older "do not restyle" note for approved models.
2. Pharaoh wears a robe, because of the one-standard body.
3. Pharaoh's daughter and her maids are marked female, which affects looks only.
4. Tabernacle boards are gold (Exodus 26:29).
5. Nights are brighter and have stars. I added no moon.
6. Dark silt, furrows and muddy ditch sides in Egypt are visual only.

## Cut, and why

1. Minigame boards were left flat overnight. **They have since been redone; see "Mini-game pictures" below.**
2. New objects to fill empty desert: your rules say no clutter, so the ground itself got detail instead.
3. The wheat shape in the fields: you had said you liked it.
4. Egypt's clay ovens: already rebuilt to your own reference photos, so I left them.
5. A speed tweak to the path layer: it measured no gain, so I took it out.

## Checked or assumed

**Checked here**
1. 17 of 17 chapter starts load with no errors, on the newest version, with the new trees and calf.
2. Film-camera check for Ch.3: 53 of 53 clear. For Ch.6: 21 of 29, and the blocked eight are the same as #76.
3. Colliders, doors and character counts match #76 in the regions compared.
4. Tree chopping gives the same count as #76. All 5 of Noah's marked trees show the band while standing and lose it once felled.

**Not checked**
1. Any real phone or headset.
2. Playing a chapter from start to finish.
3. Load time on a phone.
4. Every film: most were viewed, not all.

## Undo

Later commits build on earlier ones, so undo from the newest backwards. To drop everything, delete the branch. Setting `OVN.on` to false switches off much of the new look for a quick comparison, but not all of it.
