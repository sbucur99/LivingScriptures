# SEASON PLAN — Claude Code graphics season, then hand back to Muse

Isaac's intent (2026-12-24 23:55): use Claude Code for a season, transform
the game's graphics through **directed work orders** (never vague
whole-game beautify), then hand the game back to Muse. Baseline is
**Publish #76 LIVE** (deployment `47bde7a0`, frozen zip
`publish-76-2026-12-24.zip` sha256 `91ddceb8…c7c`). Every stage below is
one work order, gated by Isaac's verdict on his Samsung S25 (and Quest 3
where rendering is shared), merged through Muse, published only on
Isaac's explicit word. A stage does not start until the previous verdict
is recorded keep/adjust/revert. Order can change on Isaac's word; gates
cannot be skipped silently.

**Trust ladder (accepted 2026-12-24):** pilot one region → Isaac verdict →
wider rollouts only after the pilot passes his judgment.

---

## Stage 1 — Midian architecture pilot (Work Order 01, ready)

`WORK-ORDER-01-MIDIAN-PILOT.md`. Mudbrick/stone kit: texture scale, base
course, corners, parapet/roof edge, lintels, shaded reveals, per-building
variation. Same footprints/colliders/openings. Gate: before/after same
angles, no-regression numbers, Isaac S25 walk-through verdict. Door-leaf
replacement only as a labelled proposal inside the pilot.

## Stage 2 — Region architecture kits

Roll the approved kit language per region, one region per work order,
Isaac verdict each: **Egypt** (mudbrick city, Hebrew homes, storehouses,
palace stone/paint accents; coordinate with shipped chests/throne cat),
**Noah village + Ark worksite** (timber/mudbrick), **Sinai/wilderness
camp** (tents/stores stay camp; Tabernacle accuracy is biblical-integrity
territory — flag, don't improvise), **route/Red Sea settlements** if any
walls remain generic. Same footprints/seats/markers; no objective
occlusion by new trim. Gate per region: hero street/room same-angle set,
chapter smoke, S25 verdict.

## Stage 3 — Lighting, shadows, sky, fog

Warm decided light matching sample benchmarks; soft contact grounding (no
floating read); shadow quality/acne sweep on faceted rock and new walls;
per-region sky/fog that keeps film mood and the shipped hail contrast
(black clouds Egypt, clear Goshen). No time-of-day system, no weather
additions, no film re-staging. Night readability hard check (Good
Shepherd, Passover). Gate: day/night/interior same-angle sets, film-shot
sweep, S25 + Quest frame cost (VR draws twice).

## Stage 4 — Terrain and water polish

Only where Isaac's phone still catches it after #76 hills/floors:
hard-edged ground patches feathered, path/ring contrast on pale sand,
Nile/sea/spring edge treatment and tone variation, Red Sea walls keep
undulating tops and softened ends. Material/palette/surface only —
heights, paths, colliders, flood behaviour untouched (flood = open water,
no land, no see-out cracks). Gate: per-region same-angle sets, fishing
dock spot check, flood exterior check.

## Stage 5 — NPC format implementation (proposal-judged)

Start from the sample prototype (MAN/WOMAN/ELDER/YOUTH, one standard,
crowd of 24, variation axes measured; ~1,578 tris / 5.83 calls per
person, 144 separate ≈ 840 calls). Work order must solve, with numbers:
baked-pose instancing vs per-person variation trade, seeded named-NPC
identity (Moses never clones an extra; named people keep their look),
soft crowd collider rules (no blocking paths/rings), animation scope
(arm-swing+bob today; sit/climb/carry are proposals), dialogue facing,
talk close-up vs crowd same-standard proof. Category-by-category like
animals: one crowd scene pilot → Isaac verdict → rollout. Doors/windows
rollout can ride this stage or Stage 2, same proposal process. Golden
calf and choppable trees remain proposal-judged items whenever raised —
pilot + screenshots + verdict, chop/log/stump behaviour exact.

## Stage 6 — Performance systems (enabler, measurable)

Instancing/merging where counts repeat, spatial culling, shadow-caster
discipline, texture compression/resizing, shared materials —
behaviour-identical, look-identical or better. No visual downgrade to buy
frames without Isaac seeing numbers. Named-viewpoint table before→after
(Egypt plague, market crowd, chariot host, Good Shepherd night, Ark
interior, Red Sea, column band). Gate: S25 FPS at gates, Quest spot
check, zero behaviour diffs in smoke list. Can interleave earlier if a
stage's numbers need it — as its own work order, never bundled silently.

## Stage 7 — Code modularization and tests (separate track, late)

Split the 5.70 MB single file into organized modules + automated test
harness, behaviour-identical proof: same served behaviour, save-compat,
17-chapter smoke suite, diff-scope audits, load-time before/after.
Never bundled with a visual change. Never changes save format, URLs, or
publish doors. Rollback = previous single file. Only if the season has
proven trustworthy (Isaac accepted this shape 2026-12-24). This stage is
what makes the hand-back to Muse — and every future change by either
agent — safer.

## Optional stage — Ark shell detail / UI finish (Isaac's call)

Ark surface detail within the resolved Ark ruling (one consistent Ark,
vision Ark no door, film angles match flat), and UI/HUD finish look-only
(no layout/copy/menu/badge restructure). Each its own work order if Isaac
wants them in the season; neither blocks hand-back.

---

## Every stage, same contract

1. Work order written from `WORK-ORDER-TEMPLATE.md` (Stage 1 already
   written), Isaac's start word recorded.
2. Claude works on a copy of the last Isaac-approved build. Frozen #76
   zip never edited. **Claude never publishes or deploys to production.**
3. Return package per work order: report (verified vs assumed), diff
   summary, before/after same-angle screenshots, numbers table, licence
   ledger, known issues, build/test notes.
4. Muse merge audit: diff vs baseline, counts/save/objective audits,
   chapter smoke, benchmark-untouched proof; shows Isaac the result.
5. Isaac judges on S25 (+ Quest where relevant): keep / adjust / revert,
   recorded with date. Publish only on his explicit word, verified live
   before anyone says close/reopen.
6. Lesson recorded into the next work order. Park, never delete.

## Hand-back-to-Muse checklist (end of season)

When Isaac ends the season, Claude delivers one final package and Muse
verifies it before resuming full ownership:

- [ ] Final build copy + index sha256 + full file manifest, diffed against
      frozen #76 with every stage's diff summary attached.
- [ ] `SEASON-REPORT.md`: each work order, verdicts with dates, what was
      kept/adjusted/reverted, concrete before/after evidence.
- [ ] Architecture/kit documentation: builders, shared materials,
      commented swap points, how to add a building in the kit language.
- [ ] NPC system documentation if Stage 5 landed: variation axes, seeded
      identity method, crowd rules, animation scope and limits.
- [ ] Performance ledger: named-viewpoint draw calls/tris/MB at #76 vs
      final, device results Isaac recorded, known hotspots.
- [ ] Licence ledger complete (CC0/CC-BY credits), no gated/NC assets,
      credits reflected in game where CC-BY requires it.
- [ ] Known-issues list: unfinished, assumed, device-unproven items,
      anything listed for Isaac's call and not built in.
- [ ] Build/test notes: how to serve locally, run smoke checks, exact
      commands; module map if Stage 7 landed.
- [ ] Save-compat proof: existing progress loads, Sandbox non-persistent,
      poisoned-save acid-test status stated honestly (device result or
      still owed — never claimed from rig).
- [ ] 17-chapter smoke clean on the final build; counts census matches
      #76 anchors unless Isaac approved a change in writing.
- [ ] Publishing note: doors, doors' state, and the rule restated —
      **publishing stays with Isaac/Muse only**; Claude hands back code
      and documents, never a live deploy.
- [ ] Muse confirms receipt, re-runs audits, reports verified vs assumed
      to Isaac, and resumes as merge point and publisher-on-his-word.

Nothing in this plan authorizes work by itself. Isaac starts each stage.
