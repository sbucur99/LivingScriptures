# THE LIVING SCRIPTURES — Claude Code handoff pack (FINAL, 2026-12-24)

**Status:** Finalized 2026-12-24 on Isaac's word. Baseline is **Publish #76,
LIVE** (see below). Isaac's plan: use Claude Code for a season of directed
graphics work orders, transform the game's look system by system, then hand
the game back to his main agent (Muse). Nothing in this pack authorizes work
by itself — Isaac gives the start word per work order, starting with
`WORK-ORDER-01-MIDIAN-PILOT.md`. Read `CONSTITUTION.md` before touching
anything; it overrides your defaults. `SEASON-PLAN.md` is the order of work;
`START-HERE-FOR-ISAAC.md` is Isaac's own copy of the steps.

## What this game is

A first-person 3D biblical adventure, mobile-first, built for one owner:
**Isaac**. Two adventures are built:

- **Noah's Ark** — 7 chapters, played as Noah.
- **Exodus** — 10 chapters built, played as Moses.

17 chapters share maps (Noah's world, Exodus regions: Egypt, Midian,
route/Red Sea, wilderness, Sinai). Upgrade a shared world once; chapters
inherit it. Do not restyle chapter by chapter.

Eight future adventures (Samson, David, Jonah, Daniel, Paul, Joshua,
Jesus, Revelation) are "Coming Soon" menu entries. **None is being built.**
Do not start one.

## Why you are being handed this

Isaac's words, 2026-12-24: Claude Code should *"strictly make things
better as they are… rebuilding things like these walls or parts of the
game that make it low quality or low graphics… make the game more like I
want it rather than take it its own direction… only follow my goals."*

Your job class is **graphics/quality improvement of what exists** —
and per Isaac 2026-12-24 15:15, **everything is in scope** for that
rebuild: walls, buildings, doors, windows, people/NPC bodies, golden
calf, trees, terrain, lighting, water, UI look, code quality. "I dont
wana exclude Claude to possibly make the game better." Control is the
decision process, not exclusion: small clear quality fixes proceed in
an approved work order; big/risky/identity-changing proposals get a
pilot + before/after screenshots + Isaac's verdict before rollout —
the same way he judges his main agent. Still never without Isaac's
explicit word: story/biblical direction changes, new content or
additions, gameplay/save/objective changes, publishing. See
`QUALITY-TARGETS.md` for the ranked queue and `DECISION.md` for the
settled timing and remaining calls.

## Stack and size

- **Three.js in plain JavaScript.** No framework, no build step.
- **One giant `index.html` (5,701,303 B at #76, ~73k lines)** holds essentially all
  game code: world builders, chapters, films, minigames, VR, UI.
- **`assets/` ~100 MB**: narration audio ~67 MB (per-chapter bundles,
  loaded on demand), painted images/maps/badges ~30 MB, `three.min.js`
  ~656 KB, models small and growing.
- Hosted total ~105.5 MB; first load before tap ~9 MB. A reasonable
  heavier first load behind the loading screen is approved; unreasonable
  is Isaac's call on his phone.
- Saves: **localStorage only**, per web address. No accounts, no server
  state. Save format changes are forbidden in graphics work.
- VR: WebXR on Quest 3, an added mode inside the same game. Flat/mobile
  play must never change for VR's sake. VR needs top-level serving (the
  Muse share embed rejects WebXR — never claim VR works through it).

## Doors (where the game lives)

- **Cloudflare Pages is the main/public door** (also the QR-card target).
- Muse share link may lag until Isaac taps "Sync updates" (optional).
- **Netlify is dropped. Do not update it.**
- itch.io: private draft exists, no build uploaded, nothing public.
  Do not touch it.
- **You do not publish. Ever.** Isaac gives an explicit publish word;
  publishing and credentials stay with Isaac/his main agent. You deliver
  a stacked, unpublished change + report (see CONSTITUTION).

## Baseline and safety copy (settled, Isaac 2026-12-24)

The enormous update is finished and published. **Publish #76 is LIVE** on
Cloudflare (deployment `47bde7a0-d0fe-4f9b-90f7-ecefd9e1793c`, public/QR door
https://the-living-scriptures.pages.dev), published 2026-12-24 23:47 EST on
Isaac's explicit tap. A **frozen copy** of exactly that build is saved:
`backups/publish-76-2026-12-24.zip` (103,262,760 B, sha256
`91ddceb88b9411e89e81ad639ca1080f3d2e3f6eb9901de8e7a33d988a219c7c`;
`index.html` 5,701,303 B, sha256 `d1ed9ec0…7e497`). **Work on an unzipped
copy of that frozen build. Never edit the frozen zip or folder.** Publish
#75's backup also remains as the deeper rollback. Isaac's season intent
(2026-12-24 23:55): use Claude Code for a season, transform the graphics
through directed work orders (never vague whole-game beautify), then hand
back to Muse through the one merge point (`SEASON-PLAN.md`).

## Current state (Publish #76, live 2026-12-24)

The enormous replacement update **shipped in #76**: waves 1–8 plus Isaac's
2026-12-24 screenshot bug stack plus the flags round. In the live game now:

1. **Land animals** — sample sheep/lamb/goat both builders, flock sevens
   full detail, cow/donkey GLB clips, horse everywhere incl. 20 chariots /
   40 horses cab-refit, camel, dog/wolf split (darker up-tail night wolf,
   grab retuned), throne big cat tied, ox in Nile pen. **Golden calf
   byte-identical to #75.**
2. **Birds + small** — dove/raven, hens among fowls (17 = 9 hens + 8
   generic), chicken coop in Noah's yard, quail exactly 12, frogs exactly
   198 instanced and reseated on real surfaces, dead-frog heaps bigger,
   locusts **420 detailed + 7,500 motes = 7,920** with bounded drift and
   360° coverage, serpent, fish, ambient 3D Nile crocodile (board croc
   byte-identical), lice 9,120 / flies 15,180 thick with Goshen exclusion.
3. **Trees + plants** — olive/acacia/bush/vine/palm/reeds (66 east / 88
   west), grass 750 instanced, flowers, wheat 247 and **keeper crops
   barley 34 / flax 114 / veg 118 in Egypt fields**, tops connected,
   clear of irrigation water. **Choppable trees byte-identical.**
4. **Fences + pens** — whole Pack 3, colliders/jump/sealed rules locked.
5. **Boats + docks** — oared ferry ×3 (no sail, rope/size as Isaac ruled),
   sample jetties, fishing rods, net drying rack; fishing left dock only.
6. **Props + camp** — palace chests ×4 (2 open piled loot, 2 closed),
   plain chest + table/stools/scroll at Ark worksite, all tables sample
   height 0.78 with contents transferred, crates/barrels, campfire ×16.
7. **Staff B** split-rock/crook at trackside (-11.8, -32.8), no marker.
8. **Hills + floors** — backdrop rings beyond walkable edge per region,
   flood chapters open water with ring hidden, Noah floor greener,
   floor polygonOffset rule (floor-underneath bug fixed).
9. **Films/audio fixes** — plague film shots reframed (magicians centred,
   no wall-fill, animal pens from clear side), magicians persist after
   films, every Exodus Ch.5 narration line +500 ms end margin (no clipped
   last words), hail black storm clouds over Egypt / clear Goshen,
   PREPARING button label removed (one-tap start preserved).
10. **144 column livestock replaced** — detailed instanced copies, mix
    sheep 50 / goats 36 / cattle 29 / donkeys 14 / camels 7 / hens 8,
    6 draw calls per band, formation unchanged.

**NPC format is sample prototype only** (MAN/WOMAN/ELDER/YOUTH, crowd of
24, one standard) — **not in the game**. Implementing it is a season target
(`SEASON-PLAN.md`), proposal-judged. No sounds were added; ElevenLabs out.
Save format untouched. Verified at publish: 17/17 chapter smoke clean on
served bytes, all 214 assets byte-identical. **Not yet device-proven:**
Egypt FPS/heat full stack, column-band feel, VR spot-check, Isaac's
poisoned Exodus Ch.1 save rejoin — his S25/Quest are the gates.

A separate **Style Test Sample** ("The Shepherd's Morning", asset-store
layout) is where Isaac reviews pieces before they enter the game. Method:
review in sample → recreate exactly as tested → one category at a time →
stacked unpublished → publish only on his word. Any visual difference from
what he approved goes back for his eye first.

**Do not redo shipped wave work.** Animals/trees/fences/boats/props/
tables/staff/hills/crops/column livestock are done and Isaac-judged; your
queue is what remains low-quality beside them — walls/buildings first
(`QUALITY-TARGETS.md`, `SEASON-PLAN.md`).

## How to run / preview / test

- Serve the standalone app folder over HTTP(S) and open `index.html`.
  File:// may break asset/audio loading; use a local server.
- Desktop browser: menus, flat checks, screenshots, code verification.
  3D playtesting in a desktop/headless browser runs at a few fps in
  software rendering — **rig FPS is meaningless; Isaac's Samsung S25 and
  Quest 3 are the performance gates.**
- Phone preview: a private preview deployment (not production) so Isaac
  can judge on his S25. Public door stays untouched until his word.
- Before/after screenshots: same camera, same angle, same light, same
  chapter state. Review shots must clearly show the thing being judged.
- Full checklist: `ACCEPTANCE-TESTS.md`. One job at a time:
  `WORK-ORDER-TEMPLATE.md`.

## File layout (what matters)

- `index.html` — the game. Expect inline builders per system
  (e.g. `makeAnimal3D`, `exSheep`/`exGoat`, `buildChariot`, terrain
  `colorFn` palettes, `exFireRing`). Grep builders before assuming.
- `assets/narration/` — baked narration bundles. **Do not regenerate,
  re-encode, or rename** in graphics work.
- `assets/` images — painted menu/map/badge art. Menu look is settled;
  do not redesign.
- `assets/models/` — approved sample models arriving with the waves.
- Workshop audit/screenshot folders nearby are **not shipped** and are
  not game size. Don't clean them up unasked.

## What NOT to touch (summary; CONSTITUTION is binding)

Without Isaac's explicit word on the item: story, dialogue,
objectives, saves, chapter flow, minigame rules, narration/audio,
badges logic, sounds (none yet; ElevenLabs ruled out), publishing,
credentials, itch.io, Netlify, additions or direction changes.
Proposal-judged (pilot + screenshots + Isaac verdict, CONSTITUTION
§5): people/NPC bodies, doors, windows, golden calf, choppable trees,
menu/map look, code restructuring — in scope, never silent.

## How work returns

One merge point. Your change is checked against the real game, Isaac
judges on his phone (and Quest where relevant), and only his word
publishes. A claimed fix that fails on his device is a failed claim.
Report format is in CONSTITUTION §9. Plain words, short sentences,
verified separated from assumed.
