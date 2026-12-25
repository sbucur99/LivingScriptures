# QUALITY TARGETS — ranked graphics/quality rebuild queue

Graphics/quality ONLY. No additions, no direction change (CONSTITUTION).
Each target: current weakness → target look in Isaac's taste → scope
boundaries → acceptance test. Overlaps with enormous-update waves are
marked — **do not double-build wave work.** Order is a recommendation;
Isaac sets the actual order per work order.

Evidence note: Isaac's 2026-12-24 Midian screenshots (Exodus Ch.3,
"LEAD THE FLOCK TO MOUNT HOREB") show the core problem class: flat box
walls, stretched brick texture, plain red slabs, sparse desert.
**Publish #76 is live** (enormous update shipped); walls/buildings are now
the most-seen low-quality surface beside the new models. Season order:
`SEASON-PLAN.md`. Work Order 01 = Target 1 Midian pilot.

---

## 1. Walls & buildings — architecture kit (TOP TARGET)

- **Weakness:** houses/walls are flat boxes with stretched brick texture
  and plain coloured slabs (Isaac's Midian shots). No wall thickness
  read, no base/top trim, corners read as cardboard, roofs plain.
  This is the most-seen low-quality surface in Egypt/Midian/Noah.
- **Target:** one mudbrick/stone architecture kit in the approved lane:
  correct texture scale (no stretching), base course, corner stones or
  mudbrick coursing, parapet/roof edge, timber lintels, shaded reveals
  around openings, subtle colour variation per building, natural wear —
  decided, ancient, warm. Sample house-wall texture direction was
  liked; build from that benchmark.
- **Scope:** wall/roof *surfaces and trim* on existing footprints.
  Footprints, heights that gameplay reads, colliders, door/window
  positions, interiors' gameplay seats: unchanged. Doors/windows are in
  scope as proposal-judged items (CONSTITUTION §5): pilot shows framed
  openings and any door-leaf proposal; Isaac judges before rollout. One
  region pilot first (Midian street from Isaac's shots — Work Order 01),
  Isaac judges, then kit rolls to Egypt/Noah/Sinai variants.
- **Acceptance:** same-angle before/after of Isaac's two Midian shots +
  one Egypt street + one Noah village view; texture scale verified
  close and at gameplay distance; flock lead through Midian still paths
  clean; draw calls/tris before→after; S25 walk-through verdict.

## 2. Terrain & ground — texture, hard patches, discs

- **Weakness:** vertex-colour ground + shared grain can read flat;
  hard-edged colour patches/discs still appear. Path/ring contrast on
  pale sand is fragile.
  Circle check 2026-12-24: Isaac's Midian flock screenshots were taken
  12:18 that day (EXIF), BEFORE Publish #75's ground-disc fix went
  live — old shots. Current build re-rendered (Midian sheepfold +
  houses, `files/current-look-2026-12-24/midian-*.png`): no hard pale
  ellipse; scene enumeration found zero large flat ground discs in
  Midian. The patch was terrain vertex-colour / pre-#75 disc class;
  #75 rim-fade + smoothstep tint softening covers it. Remaining
  mottled soft blotches are this target / wave 8 floors territory —
  Isaac's phone on #75+ is final proof if any circle survives.
- **Target:** softened sample-style ground: lighter warm sand (Exodus),
  greener Noah, grain reduced, rim fade into backdrop tone, patches
  feathered, paths still readable, gold rings still pop.
- **Scope:** material/palette only. Heights, paths, colliders, saves
  untouched. Wave 8 (hills + floors) shipped in #76 — this target is now
  a post-#76 polish pass only where Isaac's phone still catches hard
  patches. Decorative ground discs stay out; functional discs
  (well/spring water, travel boards) stay.
- **Acceptance:** per-region same-angle shots; path + objective-ring
  contrast check; Egypt field/plague colours still read; flood
  chapters still open water, no land.

## 3. Lighting, shadows, sky, fog

- **Weakness:** flat lighting on box geometry hides what little detail
  exists; shadow quality/acne and fog horizon decide whether rebuilt
  walls read as solid. Backdrop horizon is fog-flat in Exodus regions.
- **Target:** warm decided light matching sample benchmarks; soft
  contact grounding under buildings/props (no floating read); sky/fog
  palette per region/time that keeps film shots and narration mood;
  hills (shipped #76) sit beyond walkable edge, never cheesy up close.
- **Scope:** light rig, shadow settings, fog/sky colours. No film
  re-staging, no time-of-day system, no weather additions. Night
  scenes (Good Shepherd, Passover) readability is a hard check. Hail
  black-cloud sky shipped in #76 — keep its Egypt/Goshen contrast.
- **Acceptance:** day/night/interior same-angle sets; shadow acne sweep
  on faceted rock/walls; film-shot sweep (no hill/light through frame);
  S25 + Quest frame cost (VR draws twice).

## 4. Water

- **Weakness:** Nile/sea/spring surfaces are simple; straight edges and
  uniform colour read low-quality (Isaac already rejected lined-up
  rocks and straight Red Sea edges; #73/#74 softened sea ends).
- **Target:** natural edge treatment, varied tone/foam, gentle motion
  where it exists today; Red Sea walls keep undulating tops and
  softened ends; fishing water interaction unchanged.
- **Scope:** surface look only. No new water areas, no swimming, no
  flood-behaviour change. Flood = open water, no land, no see-out
  cracks from inside the Ark.
- **Acceptance:** Nile bank, Red Sea corridor, Elim spring, flood
  exterior same-angle sets; fishing dock spot check; perf at sea scene.

## 5. Ark shell detail

- **Weakness:** Ark is hand-built and consistent (ruling), but shell
  surface detail (planking, pitch, seams) is plain beside new models.
- **Target:** better-detailed shell in-lane: plank courses, timber
  variation, pitch sheen, structural beams reading at film distance.
  Vision Ark: no door, wider shots, flood water present (standing).
- **Scope:** surface/detail only. One consistent Ark throughout;
  cinematic angles face right by default and match flat; flat/mobile
  unchanged for VR. Interior stall gameplay seats locked (shipped troughs). Egypt/Ark were always "their own big calls" — Isaac
  approves design in sample/preview first.
- **Acceptance:** exterior film angles + interior stall row same-angle;
  Ch.1 vision replay check; feeding/watering gameplay smoke.

## 6. Region architecture kits — Egypt / Midian / Sinai / Noah

- **Weakness:** regions share generic boxes; Egypt has no ready pack
  (palace, Hebrew homes, storehouses), Sinai camp reads sparse
  (stores row on bare sand), Noah village plain.
- **Target:** per-region variants of Target 1's kit: Egypt mudbrick +
  palace stone/paint accents, Midian rough stone/mudbrick, Sinai
  camp dressing that stays camp (tents/stores), Noah timber/mudbrick.
  Same footprints, same seats, decided regional identity.
- **Scope:** after Target 1 pilot passes. Palace interior dressing
  coordinates with shipped chests/throne cat. Tent of meeting / Tabernacle
  accuracy is biblical-integrity territory — flag, don't improvise.
  Market stalls: surfaces only; merchants/objectives untouched.
- **Acceptance:** one hero street/room per region same-angle; chapter
  smoke per region; no objective marker occlusion by new trim.

## 7. Performance systems (enabler, measurable)

- **Weakness:** single-file builders create many small meshes; crowd/
  flock/market scenes spend draw calls; texture sizes un-audited.
- **Target:** instancing/merging where counts repeat, spatial culling,
  shadow-caster discipline, texture compression/resizing, shared
  materials — **behaviour-identical, look-identical or better.**
- **Scope:** no visual downgrade to buy frames without Isaac seeing
  numbers and judging. Report per-scene before/after: draw calls,
  triangles, download MB. Busiest scenes: Egypt frogs, flock sevens,
  market crowd, chariot host, GS night, Ark interior.
- **Acceptance:** named-viewpoint table before→after; S25 FPS in Egypt
  plague + GS night; Quest spot check; zero behaviour diffs in smoke
  list (ACCEPTANCE-TESTS).

## 8. UI / HUD polish (look only)

- **Weakness:** panels/HUD serviceable; objective pill and title-card
  dwell had feel calls open; minigame boards improved in sample.
- **Target:** same layout/words, better finish: panel materials,
  button states, board wood/clay/gold-seal lane, narration text
  smaller/lower (standing), VR parity (centred panels, one mapping).
- **Scope:** **no layout restructure, no copy changes, no menu/map/
  badge format changes** (settled rulings). No new screens.
- **Acceptance:** phone portrait/landscape + Quest panel shots;
  one-tap chapter start still works (#75); dialogue never cut off.

## 9. NPC bodies & clothing — IN SCOPE, proposal-judged (Isaac 2026-12-24 15:15)

- **Weakness:** people are simple; sample people failed twice (lumpy,
  half-realistic downgrade, modern clothes). **NPC format prototype now
  exists in sample only** (MAN/WOMAN/ELDER/YOUTH, crowd 24, variation
  10 robes × 5 sashes × 6 covers × 3 skins × beard/hair; talkable-vs-
  crowd pair same seed +brows/mouth/thumbs). Measured: ~1,578 tris /
  5.83 calls per person; 144 separate ≈ 840 calls — draw calls are the
  wall; baked-pose instancing ≈24 calls loses per-person skin/beard
  variation. Not in game; implementing it is this target.
- **Isaac's rules:** one standard, no hero bodies, small unnoticed
  extra detail, ancient dress, duplicate 20+ times. **Doors/NPCs were
  excluded from sample packs (risk/too many).**
- **Scope:** opened by Isaac 2026-12-24 15:15. Proposal-judged: start
  from the sample prototype, crowd proof, talk close-up proof, seeded
  named-NPC identity (Moses must not clone an extra), soft crowd
  collider rules, S25 + Quest gates, Isaac verdict before rollout,
  category-by-category like animals. Doors/windows likewise in scope
  with Target 1/6.
- **Acceptance:** Exodus crowd 20+ at gameplay distance +
  talk close-up same-angle; draw-call budget stated; no two-tier read.

## 10. Code modularization & tests — separate track

- **Weakness:** 5.70 MB single file at #76; every change risks distant
  chapters; few automated proofs.
- **Target:** split into modules / build step / test harness **only
  with behaviour-identical proof**: same served behaviour, save-compat,
  chapter smoke suite, diff-scope audits. This is engineering quality,
  not graphics — Isaac accepted the recommendation 2026-12-24: NOT in
  first work orders; later in the season only if trustworthy.
- **Scope:** never bundled with a visual change. Never changes save
  format, URLs, or publish doors. Rollback = previous single file.
- **Acceptance:** full ACCEPTANCE-TESTS pass on modular build vs #76
  baseline; load-time before/after; Isaac phone smoke.

---

## Explicitly excluded (already shipped or ruled out)

Animals/trees/fences/boats/props/tables/chests/staff/hills/floors/crops/
column livestock/plague swarms (shipped and Isaac-judged in Publish #76 —
benchmarks, not targets, unless a work order names a defect) · wells &
rocks packs (unjudged, in store) · rest of Camp/non-keeper Props · sounds
(none yet) · new adventures/chapters/quests · itch.io/Netlify/publishing ·
credentials.
NOT excluded (Isaac 2026-12-24 15:15): people/NPC bodies, doors,
windows, golden calf, choppable trees, menu/map look, code quality —
all proposal-judged per CONSTITUTION §5 (pilot + screenshots + verdict
before rollout/merge).
