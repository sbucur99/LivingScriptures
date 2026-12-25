# ACCEPTANCE TESTS — how a change proves itself

A change is accepted only when: rig/code checks pass, same-angle
screenshots show it, numbers are reported, and **Isaac's devices judge
it**. Rig FPS (software rendering) proves nothing about phones.
Label every result: verified-rig / verified-device / assumed.

## 1. Screenshot protocol (every visual job)

- Before shots taken **before** editing, from the current stacked build.
- After shots: same camera position/angle, same chapter, same stage,
  same time-of-day/lighting state, same UI state where relevant.
- Minimum set per system: close (texture/attachment detail),
  gameplay distance (how it reads in play), and Isaac's exact reported
  spot if the job came from his screenshot.
- Check all angles: front, side, below/above where players can look.
  Single-sided foliage and floating attachments hide in one angle.
- Shots must clearly show the judged thing. A wide beauty shot that
  hides the fix is a failed report (Isaac has rejected those).

## 2. Performance budgets

Proposed budgets — INFERRED from proven points, Isaac confirms:
- Sample proof points on Isaac's S25: 198 frogs + 300 locusts = 120 FPS /
  8.3 ms; locust blend 120 FPS / 8.4 ms. #76 shipped locusts 420 detailed
  + 7,500 motes, lice 9,120, flies 15,180, column band 60 detailed
  animals = 6 draw calls / ~209k tris — Isaac found locusts smooth;
  full Egypt stack FPS/heat still his-device proof, not assumed.
- **No regression rule (binding):** a graphics job must not make its
  named viewpoints slower than before on measured draw calls/tris, and
  must not add download MB without stating it. Improvements welcome;
  trades need Isaac's eyes on numbers first.
- Report per named viewpoint, before → after: draw calls, triangles
  (note shadow pass), texture/model MB added, load time if changed.
- Busiest-scene gates (S25): Egypt frog plague, flock lead in Midian,
  market crowd, chariot host at the sea, Good Shepherd night (wolves +
  fire), Ark interior stalls, Red Sea crossing.
- Quest 3 gate for anything touching shared rendering: flock/GS night
  and Ark interior in headset; VR draws twice, flat must not change.

## 3. Save compatibility (hard gate)

- Existing progress saves load and continue correctly (CONTINUE follows
  sequential head; adventure progress counts unchanged).
- **Acid test:** Isaac's poisoned Exodus Ch.1 save (frozen at GATHER
  MATERIALS 1/3 on his phone) — rejoining it is the proof, on his
  device, after any build that touches shared systems. Never claim it
  fixed from rig results.
- Sandbox still writes nothing and connects to nothing. One restart
  resets that adventure alone. Saves do not transfer between addresses;
  preview-door saves are throwaway — say so plainly.
- Graphics jobs change no save fields. If a job seems to need one,
  stop and ask (CONSTITUTION §10).

## 4. Chapter smoke list (run what the job could touch; all 17 at checkpoints)

Noah: Ch.1 return home (no ring) · Ch.2 marketplace (no ring) ·
Ch.3 buy bread → gather family (market empty, family posts live) ·
Ch.4–5 flood exterior (open water, no land, no see-out cracks) ·
Ch.6 dry land · Ch.7 herd/epilogue. Ark stalls feed/water.
Exodus: Ch.1 gather materials + midwives film · Ch.2 Nile/reeds ·
Ch.3 flock gather (exactly 7) → lead past Midian houses (sheep route
around) → burning bush (no duplicate Moses) · Good Shepherd quest
(Staff B grab, night defence, dark wolves) · Ch.5 plagues (frogs 198
seated, lice/flies thick, none in Goshen, hail black clouds, locusts
7,920 surround, magicians persist + centred, no clipped last words,
crops strip/squash) · brick pop-up over paused world · Ch.6–8 column
livestock bands (60/60/24 detailed mix incl. hens) · Red Sea crossing
(edges, 20 chariots/40 horses) · Ch.8 quail 12/manna · Ch.9 Sinai
(peak dominant, tablet board, tables 0.78) · Ch.10 calf (OG unchanged),
stores row.
Cross-cutting: one-tap chapter start (no PREPARING label), pause/replay
rules (replay only after film played, replays last film), dialogue
finishes before scene ends (+500 ms margin), no music under films,
objective markers (one ring/bipyramid, none in films), badges page,
player-feedback dove panel opens, flood chapters open water no hills.

## 5. Diff-scope audit (every job)

- List every file/builder touched. Anything outside the work order's
  in-scope list is named and justified or reverted.
- Isaac-decision-item proof where relevant: if calf/trees/people not
  part of the approved order, output unchanged (before/after identical
  shots); if they are, pilot shots + Isaac verdict on record.
  Choppable-tree behaviour
  unchanged, narration assets untouched (hashes), save format untouched.
- Counts audit for replacements: same spots, same counts (state both
  numbers). Additions only from Isaac's approved list. #76 census
  anchors: flock 7, wolves 7, chariots 20/horses 40, frogs 198,
  locusts 7,920, quail 12, chests 4, campfires 16, grass 750,
  crops wheat 247/barley 34/flax 114/veg 118, column animals 144.
- Licence ledger updated for any new asset; no gated/NC/SA assets.
- Syntax check all inline scripts; zero console errors in rig load +
  chapter starts touched.

## 6. Device verdicts (Isaac only)

- S25: look verdict per system + FPS at gates above + one-tap start +
  landscape behaviour (in-page rotation in sample; game fullscreen
  disputed upside-down — do not worsen).
- Quest 3: VR entry from top-level serving only; controls mapping
  unchanged; panels centred; GS grip/swing; flat unchanged after.
- A job is "done" only after Isaac's device verdict or his explicit
  waiver. Until then report state exactly: built / rig-verified /
  awaiting phone / awaiting Quest. Never "everything done."
