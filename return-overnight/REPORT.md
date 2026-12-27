# Morning report — third run (build 8)

- **Branch:** `claude/overnight-showcase`. Not merged, not published, live game untouched.
- **Game code tested:** commit `7145ee1`. Later commits only add this report and rebuild the preview.
- **Preview:** https://sbucur99.github.io/LivingScriptures/ — build 8, separate saves.
- **Roll back:** build 7 is commit `5d7dec2`, build 6 is `8f7a641`, build 5 is `13b5f4c`. GitHub refused my tag, so use these commits.
- **Pictures:** `screenshots/overnight3/` (before and after), `screenshots/showcase/` (20 best), list in `SHOWCASE.md`.

**In short:** VR should feel steadier, because crouching and leaning now move your view exactly as far as your head moves. All 17 chapters still play from start to end in my test player. I stopped because two cycles in a row found nothing safe to fix.

**Every number here comes from my test computer. Nothing is proven on your phone or Quest yet.**

## 1. Cycles

| Cycle | Found | Fixed | Verified | Reverted | Biggest win |
|---|---|---|---|---|---|
| 1 | 10 groups | 10 | 10 | 0 | VR view follows the head 1:1 |
| 2 | 3 | 3 | 3 | 0 | Noah's gold marker no longer fills the view |
| 3 (all 682 film frames) | 2 | 2 | 2 | 0 | Pharaoh stays in view in the locust film |
| 4 (387 play pictures) | 2 | 2 | 2 | 0 | Hens no longer hover in the sky |
| 5 (floating or sunk people and animals, 17 chapters) | 0 | – | – | – | – |
| 6 (menus and boards on 5 screen sizes, all chapters in VR) | 0 | – | – | – | – |

The calls that need you are in section 4.

## 2. What improved, biggest first

This is also my worst-first ranking. I found 19 safe ones, not 20, and did not invent another.

1. **VR, crouch and lean:** the view was held at one height, so the world moved with your head. A likely cause of the dizziness. Crouching 20 cm now lowers the view 20 cm (it was 0).
2. **VR, boards:** either hand can point and press. The buttons are named once on the chapter's opening screen.
3. **Noah, gold marker:** it filled the view up close. It now shrinks to a third as you reach it (`marker-close.jpg`).
4. **Noah 7:** hens hovered upright 2–3 m up. They walk and peck now; the wild bird still flies (`hen-noah7.jpg`).
5. **Ch. 5, locust film:** the last shot passed behind a statue and lost Pharaoh.
6. **Noah 5–6, window films:** the camera flew through animals.
7. **Ch. 4, rod film:** a head stood in front of Pharaoh.
8. **Ch. 4, Nile film:** the whole group is now in the picture.
9. **Seven film shots** in Ch. 1, 5, 6 and 9 re-aimed onto their subject (`films-1.jpg`, `films-2.jpg`).
10. **Ch. 5, closing shot:** an obelisk filled the left side. The palace is in view now.
11. **Organize the Animals:** the instruction ran across the pens. Clear now on phone, PC and VR (`vr-sort-board.jpg`).
12. **Noah 5:** an olive tree stood alone on the open sea.
13. **Palace hall lamps:** a plain orange ball is now a real flame over coals (`hall-lamps.jpg`). In the plague of darkness only the coals glow.
14. **Ch. 8:** Moses' seat was a cube. It is a field stone, same height (`stone-ch8.jpg`).
15. **Ch. 8, Marah:** the water showed a grid. It has ripples (`marah.jpg`).
16. **Brickyard pits:** the water sometimes vanished.
17. **Noah, talking:** the gold marker rests while you talk to someone.
18. **First visit:** the button says BEGIN CHAPTER 1, and restart is hidden until there is something to restart. Long pop-ups stay longer.
19. **The Ark's ends:** the dark coat now covers the wood fully.

## 3. VR numbers, worst scenes

**Build 6 → build 7** (the big speed-up, already in the preview you have). Draws are separate things the graphics chip is asked to draw. The times are the slowest ordinary frames in milliseconds. Lower is better for both.

| Scene | Draws | Slow frames, ms |
|---|---|---|
| Ch. 5 boils | 2,702 → 1,089 | 33 → 15 |
| Ch. 6 leading the people | 2,451 → 1,142 | 69 → 16 |
| Ch. 5 hail storm | 2,445 → 1,127 | 38 → 14 |
| Ch. 1 gathering | 2,318 → 1,056 | 69 → 19 |
| Noah 4 | 2,276 → 921 | 32 → 14 |
| Ch. 6 Passover night | 2,272 → 939 | 52 → 14 |
| Ch. 4 watching the workers | 2,209 → 970 | 70 → 21 |
| Ch. 5 darkness | 2,209 → 846 | 100 → 15 |
| Noah 6 | 2,080 → 534 | not recorded |
| Noah 3 | 1,934 → 433 | 25 → 8 |

**Build 8:** in the headset emulator every chapter opens without errors. The table is in section 8. Egypt still shows 2.5–3.2 million triangles, so it is the part to watch on the Quest.

## 4. What needs your call

**Biggest first**
1. **Is VR comfortable now, and is it smooth on the Quest 3 and S25?** Only you can tell.
2. **Bible wording.** In 12 places the text and the voice differ a little from the KJV. Changing them means re-recording. Fix them? The list is below.
3. **Fishing goal of 50.** In simulated runs, good players averaged 45 and casual players 36. Most runs ended when turtles took the bait. The simulation does not dodge turtles, so real players may do better. A goal of 40 is my suggestion. Change it?
4. **Good Shepherd:** the night lasts 7 minutes. I read this in the code and did not simulate it. Too long?
5. **Phone adventure page:** the gold start button sits below the first screen. Move it up?
6. **Playing offline:** an open game keeps running, but it cannot be reopened offline. That needs one small file beside `index.html`. Add it?
7. **Small labels** are 9.5–10 px on phones. Main text is 13–14.5. Make them bigger?
8. **Moving boards in VR** redraw often. If the sea run stutters on your Quest, tell me and I will redraw less.

**Still open from before**
1. Ch. 5: the line speaks of a dark horizon, but no swarm shows there.
2. Ch. 5: the line says the braziers are cold, but the courtyard ones still glow. The hall ones are now only coals.
3. Pharaoh is tiny in the wide throne shots.
4. Ch. 3: the bush still burns when Aaron meets Moses.
5. Ch. 4, first film: neither Moses nor Aaron is seen.
6. Egypt's ripe grain is chunky up close.
7. Noah 1 opens on an empty bed for 16 seconds; Noah 7 on an empty deck for 17.
8. Noah 1: the vision of the flood shows green hills.
9. The Ark's curved end can catch light as a pale crescent.

**Bible wording list**

| Verse | Game says | KJV says |
|---|---|---|
| Exodus 2:3 | no longer | not longer |
| 4:1 | to thee | unto thee |
| 4:16 | and it shall come to pass, that he shall be to thee | and he shall be, even he shall be to thee |
| 5:18 | Therefore now go, work | Go therefore now, and work |
| 5:22 | why | wherefore |
| 6:6 | deliver | rid |
| 7:19 | leaves out an "and" | |
| 8:10 | shortened | |
| 9:12 | to Moses | unto Moses |
| 16:6–7 | opening words differ | see `ex8-cine-sinevecine-01` |
| 19:2 | And they were departed | For they were departed |
| 40:36–38 | wording differs slightly | see `ex10-cine-glorycine-07` |

One verse reference is also slightly off, on line `ex4-cine-promisecine-10`.

## 5. The 11-area sweep

1. **First 3 minutes:** button and restart fixed. First-visit menu checked.
2. **Bible audit:** the 12 wording differences above.
3. **Audio:** no new sounds added.
4. **People:** nobody floats or stands sunk at the start of any of the 17 chapters.
5. **Animals:** hens fixed.
6. **Mini-games:** measured, nothing tuned. Brick rounds take 13–37 and 18–52 seconds. Round 3 cannot be finished, by design. The sea run is won in 54–64 seconds. Sheep pong was won 20 times out of 20.
7. **Rewards:** the hidden treasure quest works from start to badge.
8. **Menu and install:** no cut-off text. Offline is a call for you.
9. **Readability:** 31 boards and 6 menu screens on 5 screen sizes, nothing cut off.
10. **Code health:** 11 kinds of damaged save and one good one all open. Sandbox does not touch real saves.
11. **Showcase:** 20 pictures and 12 clip ideas, in `SHOWCASE.md`.

## 6. Verified, and assumed

**Verified, on my test computer**
- All 17 chapters finished start to end, films included, on this run's code before the last small fixes. The chapters changed after that were replayed and finished: Noah 3, 4, 6, 7 and Exodus 5 and 8.
- The palace lamps came after those replays. They were checked by pictures, a test of the darkness, and starting all 17 chapters.
- All 17 chapters start on the final code with 0 errors, flat and in the headset emulator.
- Continue works from every stage of Exodus 1–10. Noah's stages were not tested one by one.

**Assumed**
- That the head-movement fix cures the dizziness you saw.
- Real speed, heat and comfort on the S25 and Quest 3.
- How the sound feels.

**Known test note:** on Ch. 5 the sped-up test player warns of a black screen twice after the hail. At normal speed it clears in about a second.

## 7. Small decisions I made

1. Noah's gold marker shrinks from 5 m away, down to a third of its size.
2. Moses' stone keeps the old height and about the old width.
3. Hens walk and only the plain bird flies.
4. Small oil lamps inside houses keep their tiny glow, to save drawing work.

## 8. Every chapter's opening in VR, build 8

Measured in the headset emulator, both eyes, no errors in any chapter. The time is the work my test computer does per frame, not a Quest frame rate.

| Chapter | Draws | Typical ms | Slowest 1% ms |
|---|---|---|---|
| Exodus 1 | 1452 | 10.7 | 19 |
| Exodus 2 | 1053 | 8.6 | 15.5 |
| Exodus 3 | 334 | 3.6 | 9.5 |
| Exodus 4 | 858 | 8.6 | 24.9 |
| Exodus 5 | 847 | 9 | 34.1 |
| Exodus 6 | 881 | 9.2 | 24.8 |
| Exodus 7 | 367 | 3.7 | 7 |
| Exodus 8 | 691 | 5.8 | 8.5 |
| Exodus 9 | 370 | 3 | 7.4 |
| Exodus 10 | 96 | 1.7 | 5 |
| Noah 1 | 596 | 4.6 | 9.7 |
| Noah 2 | 392 | 3.5 | 9.4 |
| Noah 3 | 299 | 3.6 | 9.5 |
| Noah 4 | 1179 | 7.7 | 30.1 |
| Noah 5 | 628 | 5.7 | 11.7 |
| Noah 6 | 323 | 5 | 11.8 |
| Noah 7 | 337 | 4.7 | 9.2 |
