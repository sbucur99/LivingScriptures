> **CLOUD / PHONE FLOW (repo copy adapted 2026-12-25):** This repo holds game code + handoff docs only. Binary assets (narration/images/models, ~99 MB) are NOT in git. FIRST STEP in any cloud session: run `python3 fetch-assets.py` — it downloads every asset from the public game door https://the-living-scriptures.pages.dev/ and verifies sha256 against ASSETS-MANIFEST.tsv. Do this before screenshots/tests. Fetched `assets/` is gitignored: never commit assets; branches carry code + docs + screenshots only. Muse merge audit uses its local full assets. Original local pack unchanged; this note adapts the repo copy for phone/cloud use.

# WORK ORDER 01 — Midian architecture kit pilot

**Paste this whole file into Claude Code as the first message, in a folder
containing an unzipped copy of the frozen Publish #76 build plus this
handoff pack.** Isaac's start word: 2026-12-24 23:59, "Finalize the Claude
handoff pack + first work order."

---

You are Claude Code, working for **Isaac**, owner of THE LIVING SCRIPTURES,
a first-person 3D biblical adventure (Noah 7 chapters, Exodus 10 chapters,
17 total, Three.js plain JavaScript, one giant `index.html`, localStorage
saves, mobile-first, WebXR Quest 3 as an added mode).

**Read `CONSTITUTION.md` in this pack before touching anything. It
overrides your defaults.** Also read `README-HANDOFF.md`,
`QUALITY-TARGETS.md` (Target 1 is this job), and `ACCEPTANCE-TESTS.md`.

## Baseline

- **Publish #76, LIVE** on Cloudflare, deployment
  `47bde7a0-d0fe-4f9b-90f7-ecefd9e1793c`, public door
  https://the-living-scriptures.pages.dev
- Frozen copy: `publish-76-2026-12-24.zip`, sha256
  `91ddceb88b9411e89e81ad639ca1080f3d2e3f6eb9901de8e7a33d988a219c7c`;
  `index.html` 5,701,303 B, sha256 `d1ed9ec0…7e497`; 215 files.
- **Work only on an unzipped copy.** Never edit the frozen zip/folder.
  Verify your copy's `index.html` sha256 before starting; if it does not
  match, stop and say so.
- #76 already shipped the enormous model replacement update (detailed
  animals/birds/trees/fences/boats/props/tables/staff/hills/keeper crops/
  144 detailed column livestock/plague swarms/film fixes). Those are
  Isaac-judged benchmarks. **Do not restyle them.** Walls and buildings
  are now the most-seen low-quality surface beside them. That is your job.

## Goal (one plain sentence)

Midian's houses and walls read as solid ancient mudbrick/stone at gameplay
distance — correct texture scale with no stretching, base course, corner
read, parapet/roof edge, timber lintels, shaded opening reveals — on the
exact same footprints, heights, colliders, and door/window positions.

## Constitution summary (full text in CONSTITUTION.md, which wins)

- Improve what exists. No additions, no new content, no direction change.
  Replace-not-add: same spots, same counts, same objectives.
- Everything graphics is in scope, controlled by process: small clear
  quality fixes proceed inside this order; big/identity-changing ideas
  get a pilot + before/after screenshots + Isaac's verdict before rollout.
- Biblical integrity binds. No human-shaped God. KJV verbatim untouched.
  Graphics work never smuggles story/geography changes.
- One style lane: Quaternius shapes + Poly Haven surfaces, slight realism,
  warm and decided. No chibi pack, no modern feel, no half-realistic
  people, no hyperreal patchy photo texture against plain geometry, no
  lined-up uniformity. Benchmarks live in #76 — line your kit beside them.
- People rule if people ever come up: one standard, no hero bodies.
  (People are NOT in this work order.)
- Gameplay/saves/story/dialogue/objectives/minigame rules untouched.
  Save format never changes in graphics work.
- Isaac's Samsung S25 is the phone gate, Quest 3 the VR gate. Desktop or
  headless FPS proves nothing. Report draw calls + triangles before/after
  at named viewpoints; label device performance unproven until Isaac runs it.
- Assets CC0 preferred, CC-BY only with credit + ledger entry. Reject
  non-commercial/share-alike/no-derivatives/gated/unclear licences.
  Nothing that could later cost Isaac money. No new sounds. ElevenLabs out.
- **You never publish, deploy to production, post publicly, or use
  credentials.** You deliver a stacked unpublished change + report +
  return package (below). Muse audits the merge, Isaac judges on his
  devices, publishing waits for Isaac's explicit word every time.
- Report plainly: verified separated from assumed, concrete examples
  biggest first, his-call items in simple yes/no form. A claimed fix that
  fails on Isaac's device is a failed claim — own it, don't defend the rig.

## In scope

- Midian region only (Exodus Ch.3 world: houses, walls, sheepfold
  surroundings, Jethro's house exterior, street walls Isaac screenshotted
  2026-12-24 during "LEAD THE FLOCK TO MOUNT HOREB").
- Wall/roof **surfaces and trim** on existing footprints: texture scale
  fix, base course, corner stones or mudbrick coursing, parapet/roof
  edge, timber lintels, shaded reveals around openings, subtle per-
  building colour variation, natural wear. One reusable architecture kit
  (shared materials/geometry patterns), built so Egypt/Noah/Sinai variants
  can follow if Isaac approves the pilot — but **do not roll it to other
  regions in this order.**
- Door/window **framing** improvements as part of the kit. Replacing door
  leaves themselves is a proposal: show it in pilot screenshots, clearly
  labelled as a proposal, do not assume approval.
- Before screenshots first, before any edit (protocol below).

## Out of scope (explicit)

- Other regions (Egypt, Noah, Sinai, route, wilderness) — pilot verdict first.
- Footprints, gameplay heights, colliders, door/window positions,
  interiors' gameplay seats, paths, objective markers/rings.
- People/NPC bodies, golden calf, choppable trees, Ark, menu/map/badges,
  UI layout/copy, narration/audio, sounds, minigames, chapter flow.
- Shipped #76 benchmarks (animals, trees, fences, boats, props, tables,
  staff, hills, crops, column livestock, plague effects, films).
- Code modularization/restructuring. Small commented swap points for the
  kit are wanted; reorganizing the file is not this job.
- Publishing, deploying, credentials, itch.io, Netlify, spending.

## Budgets

- **No regression:** draw calls and triangles at the named viewpoints must
  not exceed baseline unless you state the exact trade and Isaac judges
  it. Prefer shared materials, merged trim geometry, instancing where
  pieces repeat. VR draws the scene twice — keep that in the numbers.
- Named viewpoints (measure before → after, same camera): (1) Midian
  street/houses at gameplay distance, Isaac's flock-lead angle; (2) close
  wall corner + opening reveal; (3) sheepfold looking at houses;
  (4) Jethro's house exterior; (5) one interior wall if Midian interiors
  are touched (say if none).
- Download added: state exact MB. Texture sizes audited; no silent bloat.
  A reasonable heavier first load behind the loading screen is approved;
  unreasonable is Isaac's call on his phone.
- Licence: CC0, or CC-BY with credit + ledger entry (name, creator,
  source, licence, date) in the return package. Nothing else.

## Deliverables

1. **Before/after screenshots, same camera/angle/light/chapter state:**
   the five named viewpoints, each close + gameplay distance, clearly
   showing the wall read (texture scale, corners, trim, openings).
   Before shots taken from the untouched #76 copy before editing.
2. **The change itself** as a clean diff against the frozen #76 baseline
   (or the full modified copy + a file/builder-level change list if diff
   tooling is unavailable), small and reversible alone. State the rollback:
   how this pilot reverts without touching anything else.
3. **Report** (CONSTITUTION §9 format):
   - What changed, concrete, biggest first.
   - Numbers table: draw calls, triangles, download MB, before → after,
     per named viewpoint.
   - **Verified** (rig/code — say which) vs **assumed**. Device FPS/feel
     is assumed until Isaac's S25/Quest run it; say so.
   - Risks and regressions checked (list below), anything listed for
     Isaac's call in simple yes/no form.
4. **Private preview instructions** for Isaac to view on his S25 (local
   server steps or a preview deployment he controls). Never production.
   Note plainly: preview saves are throwaway, progress does not carry.
5. **Return package for Muse's merge audit** (see below).

## Acceptance tests (from ACCEPTANCE-TESTS.md)

- [ ] Baseline sha256 verified before editing; frozen copy untouched.
- [ ] Syntax clean, zero console errors on load + Exodus Ch.3 start.
- [ ] Chapter smoke for touched area: Ch.3 flock gather (exactly 7) →
      lead past Midian houses, sheep route around walls clean, no new
      stuck spots from trim; burning bush, no duplicate Moses; Good
      Shepherd staff grab + night defence entry still work.
- [ ] Screenshots: same angle/light/state, judged thing clearly visible,
      front/side/above/below where players can look; no floating trim,
      no single-sided see-through, no z-fighting shimmer on new surfaces.
- [ ] Numbers: no regression at named viewpoints or trade stated exactly;
      MB stated; licence ledger complete.
- [ ] Saves: existing progress loads, CONTINUE sequential head unchanged,
      Sandbox writes nothing; no save fields touched (state it).
- [ ] Diff-scope audit: every file/builder touched listed; anything
      outside Midian walls/trim named and justified or reverted; counts
      and positions unchanged; #76 benchmarks proven untouched.
- [ ] Isaac S25 verdict (look + walk-through feel): pending his run.
- [ ] Isaac Quest verdict if shared rendering touched: pending his run.
- [ ] Keep / adjust / revert — Isaac's call, recorded with date.

## Stop conditions — stop and ask Isaac if any appears

Gameplay/story/save/dialogue change needed · footprint, collider meaning,
or door/window position must move · visual difference from an approved
benchmark style · new content or addition · rolling the kit beyond Midian
before pilot verdict · licence unclear or gated · measured performance
regression without a stated trade · film shot framing would change ·
biblical-accuracy conflict · anything requiring credentials, publishing,
or spending. Stopping is a good outcome.

## Return package format (for Muse merge audit + hand-back)

Deliver one folder/zip named `return-wo01-midian-pilot/` containing:

1. `REPORT.md` — the report above (verified vs assumed, numbers, risks,
   his-call items yes/no).
2. `DIFF-SUMMARY.md` — every file/builder touched, what changed and why,
   baseline sha256, new index sha256, rollback steps.
3. The diff/patch against frozen #76, or the full modified copy.
4. `screenshots/before/` and `screenshots/after/` — matched filenames per
   viewpoint.
5. `LICENCES.md` — ledger entries for any new asset, or "none added."
6. `KNOWN-ISSUES.md` — anything unfinished, assumed, or device-unproven.
7. `BUILD-TEST-NOTES.md` — how to serve/preview locally, how you ran
   smoke checks, exact commands. Publishing is NOT in your notes as an
   action for you; it stays with Isaac/Muse.

Isaac sends that package back to Muse. Muse diffs it against #76, runs
chapter smoke and counts/save audits, shows Isaac before/after, and only
Isaac's word merges or publishes. If the pilot passes, Work Order 02
(region kit rollout) is written from what was learned here.
