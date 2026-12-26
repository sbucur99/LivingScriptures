# Morning report — second overnight run

- **Branch:** `claude/overnight-showcase`. Not merged, not published, the live game untouched.
- **Game code tested below:** commit `e76e4c8`. The commits after it only add this report and rebuild the preview.
- **Preview:** https://sbucur99.github.io/LivingScriptures/ — build 6, its own separate saves.
- **Roll back:** build 5 is commit `13b5f4c`, build 4 is commit `8043211`. GitHub refused my tag, so use those commits.
- **Pictures:** `screenshots/overnight2/` (left before, right after). For the five film pictures, "before" is an earlier checkpoint from this same run.

**In short:** all 17 chapters play from start to end in my automatic test player with no crashes. The heaviest scenes ask the graphics chip for about a quarter to a half fewer draws. None of this has been on a real phone or Quest yet.

## 1. What got fixed

### Things that were broken
1. **Films, any chapter:** pressing twice at the end of a film could start it again.
2. **Ch. 8 finale film:** the nation never actually marched. It does now.
3. **Ch. 8 battle:** soldiers stood inside the altar and Moses' seat. The ranks now part around them.
4. **Ch. 8 battle:** soldiers looked as if they hung above the sand (up to 23 cm in the worst spots). They are lowered and have a soft shade under their feet.
5. **Ch. 9–10 mountain:** the downhill side of the stone steps hung 30–40 cm in the air. They now lie in the slope.
6. **Ch. 9–10 mountain:** thin rock lines broke into rows of dots from a distance. Gone.
7. **Several chapters:** wrongly sized pieces: Pharaoh's collar and belt, the bread oven, the dough.

### Films (more than 40 shots re-aimed; same words, same timing)
1. **Ch. 10 golden calf:** the calf was hidden behind the crowd, and a basket filled the lens. It is now in the middle of the shot.
2. **Ch. 8:** hilltop, Aaron and Hur, victory, altar, Jethro, Amalek and finale shots.
3. **Noah 7:** the camera went through the tent roof.
4. **Noah 2:** a stall and a shade roof blocked the preaching shot and the finished Ark shot.
5. **Ch. 1–7:** about 40 shots with walls, ground or heads in the way.
6. **Ch. 10:** the ark is now carried by four elders, on its poles.

### Props and ground
1. **Ch. 3:** the split stone holding the staff was two plain cubes. It is a split boulder.
2. **Ch. 8 Elim:** pools were hard plates with green cones around them. They have uneven, wet edges and real tufts. The pool at the struck rock got the same.
3. **Midian and wilderness:** dunes were flat lumps with hard rims. They ease into the sand.
4. **Ch. 6 throne hall at night:** almost black. Its own lamp now lights it. No new lights.
5. **Ch. 7–10:** the cloud and fire pillar fades into the ground.
6. **Ch. 10:** the tabernacle plot lost its hard edge, and the forge's floating black disc is a charcoal heap.
7. **Brickyard, meeting tent, roasting lamb, burial mound, twelve pillars:** placeholder shapes replaced or set on the ground.

### Worst-looking spots, ranked
You asked for the worst 20 I could find. These are my ranking, worst first, and all are fixed:
1. Golden calf hidden (3 shots) · 2. Basket over the lens · 3. Throne hall black at night · 4. Staff stone made of cubes · 5. Elim's plates and cones · 6. Floating mountain steps · 7. Soldiers inside the altar · 8. Soldiers inside Moses' seat · 9. Nation not marching · 10. Camera through the Noah 7 tent · 11. Hard-rimmed dunes · 12. Dotted lines on Sinai · 13. Hovering soldiers · 14. Black disc at the forge · 15. Stall over the preaching shot · 16. Roof over the finished Ark shot · 17. Pool at the struck rock · 18. Hard edge on the tabernacle plot · 19. Cut-off base of the cloud pillar · 20. Oversized collar on Pharaoh.

### Code health
1. Eight functions nothing used are removed.
2. Nine kinds of save, eight of them damaged, all start safely.
3. With every picture and model file missing, the game still runs (Noah 6 tested).
4. No game errors in the console. What remains is a notice from the three.js library, two notes about headset detection and one browser hint.

## 2. What needs your call (biggest first)

1. **Frame rate on the S25 and Quest 3.** I can only count work, not measure speed. This is the first thing to try.
2. **Ch. 5, locusts film:** the line says the horizon darkens, but no dark swarm is seen on the horizon. Adding one is new staging.
3. **Ch. 5, throne film:** the line says the braziers are cold, but the picture shows the courtyard with lit ones.
4. **Pharaoh looks tiny** in the wide throne shots, and some camera set-ups repeat. Closer shots would be a new film style.
5. **Ch. 3:** the bush is still burning when Aaron meets Moses.
6. **Ch. 4, first film:** "Aaron walks at Moses' side" shows neither man.
7. **Egypt's ripe grain** is chunky up close, almost like carved wood. It comes from a sample you approved, so I left it.
8. **Noah 1:** the first shot is an empty bed for 16 seconds. **Noah 7:** an empty deck for 17 seconds.
9. **Noah 1 vision of the flood** shows green hills around the Ark, not open water.
10. **The Ark's curved end** catches light as a pale crescent in some shots. It is the Ark's own shape.
11. **VR:** the picture does not lower its sharpness by itself when the headset struggles. On phones it does.
12. **Smaller:** the sorting board's instruction line touches the top boxes on small phones, and one objective says "gold beacons" where only one shows.

## 3. Performance, before (build 5) and after

Draws are how many separate things the graphics chip is asked to draw. Fewer is better. Triangles stay about the same because nothing was made simpler to look at.

| Scene | Draws before | Draws after | Triangles before → after |
|---|---|---|---|
| Ch. 5 frogs, street | 2,732 | 1,823 | 2,231k → 2,226k |
| Ch. 5 lice, street | 2,697 | 1,788 | 1,763k → 1,759k |
| Ch. 5 flies, street | 2,697 | 1,789 | 1,763k → 1,762k |
| Ch. 5 locusts, street | 2,533 | 1,624 | 2,159k → 2,154k |
| Ch. 6 departure crowd | 2,770 | 1,774 | 1,931k → 1,925k |
| Ch. 8 battle hill | 511 | 249 | 743k → 745k |
| Ch. 8 whole field | 544 | 280 | 757k → 755k |
| Ch. 9 camp | 456 | 223 | 725k → 723k |
| Noah 1 market | 1,686 | 1,170 | 499k → 515k |
| Noah 1 village from above | 1,926 | 1,304 | 563k → 576k |
| Noah 3 Ark | 2,025 | 1,390 | 532k → 541k |
| Noah 3 deck | 1,487 | 1,008 | 443k → 454k |
| Noah 5 flood | 2,142 | 1,146 | 415k → 425k |
| Noah 5 deck | 1,418 | 654 | 291k → 297k |
| Quest, Egypt market, both eyes | 4,009 | 2,604 | not recorded |

- The Ch. 5, Ch. 6 and Quest rows were measured at commit `5d32325`, earlier in this run.
- Each person is now one draw instead of six, and each animal one or two.
- In Noah's chapters, still pieces that share a material are drawn together. If one moves or hides, its group comes apart at once.
- Comparing pictures with and without the grouping, at most 15 pixels differed.

## 4. The 17 phone-test items (build 5)

1. Tablets are cut stone with the ten words in old Hebrew letters on both sides.
2. The tabernacle court, dwelling, coverings, veil, lampstand, table, altars, laver, ark and cherubim are rebuilt in place.
3. The high priest wears his three garments.
4. The hay disc is gone.
5. Flies are crisp.
6. The doubled VR title was already fixed in build 4.
7. Hall statues face in.
8. The loose turban strand is fixed.
9. The gold in the chest is brighter.
10. The stall cloth hangs from its pole.
11. Plagues are bigger.
12. Dead cattle lie on their side.
13. The net is at the river's edge, with a second net in the water. The dock's resting rod is back.
14. The medallion is outside the east wall, about 68 m south of the east road gate. It now shows in Sandbox too.
15. Fishing opens from the dock in Sandbox. The badge is not kept there.
16. Boils are sores on the skin.
17. The residential-quarter film shows its people.

## 5. Tested, and not tested

**Tested**
- All 17 chapters start to end with the test player, films included, on the final game code (`e76e4c8`). All 17 finish. 15 gave no warning; Ch. 1 and Ch. 5 gave one each, explained under "Known test notes".
- Start of all 17 chapters after every checkpoint: 17 of 17 with no errors.
- Continue from every one of the 171 Exodus save points. This was on the code just before the last scenery fixes.
- The damaged saves, tonight. Restarting a chapter was tested in the earlier rounds; tonight's restart run hit its time limit, so I don't count it.
- Headset simulator: Noah 2, the Egypt market, the battle hill and the tabernacle, both eyes, no errors. The mini-game boards match the flat ones and nothing overlaps. The controls page matches the buttons.

**Assumed, not tested**
- Speed, heat and comfort on the real S25 and Quest 3.
- How touch and hand controls feel.
- Sound: I checked that lines finish on time, not how they sound.

**Known test notes**
- Continue drops back or forward one step at 25 of the 171 points. That was the same before this run. Example: in Ch. 1, later steps go back to gathering materials if the save lacks them.
- In Ch. 5, after the hail, the sped-up run reported a black screen. I replayed that moment at normal speed: the screen clears in about a second and nothing is stuck. The test's fast clock caused the report.
- In Ch. 1 the escort's built-in "pass through" safety fired once. The chapter still finished.

## 6. What I did not touch, and why

- Art direction, colours, layout, story, Scripture, dialogue, objectives, save format and balance numbers: your rule.
- `main` and the live game: your rule.
- The Ark's shape, the approved crops and trees: already approved by you.
- Grouping for Exodus: it saved only about 6% there, so not worth any risk.
- The switched-off examine boards: you said to leave them.

## Small decisions I made alone

- The throne hall lamp only brightens while you are inside at night, so nothing glows through the walls.
- Soldiers got a soft patch of shade, not real shadows, because real ones would cost far more.
- The Sinai steps sit deeper and lean with the slope. The path and the walking height are the same.
