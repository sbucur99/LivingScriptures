# DECISION — Claude Code season: how it runs

Record of the decision and its shape. **Settled and started by Isaac
2026-12-24 23:59**: finalize the pack, Work Order 01 = Midian pilot.
Isaac's intent (23:55): use Claude Code for a season, transform the
graphics through directed work orders, then hand back to Muse. The goal
is directed, measurable work — never vague whole-game beautify.

## What Claude Code actually adds

Not smarter taste — a tighter code loop. It lives in the repo: grep
the 5.70 MB file, run the game, edit, re-run, measure, for hours.
That suits **scoped visual systems with measurable proof**: rebuild the
wall kit, fix texture scale everywhere, instancing/culling passes,
shadow/lighting rig work, texture compression, test harnesses.
It does not know your rulings, your phone, your Quest, or your eye.
This pack is how your goals travel with the code; the merge point and
your device verdicts are how they stay enforced.

## When it's worth it

- **One system, defined "better," before shots attached.** E.g. "Midian
  walls pilot: solid mudbrick read, same footprints/colliders, draw
  calls not worse." Measurable, reversible, judgeable on your phone.
- **Grind work:** applying an approved kit across regions, texture
  audits, instancing/culling, compression, regression harnesses.
- **After the enormous update lands**, when the new animals/trees/
  props are the fixed benchmarks and walls/terrain/light are the
  remaining low-quality class. Then Claude's rebuilds line up beside
  finished pieces instead of moving targets.

## When it's not worth it

- **Vague whole-game beautify** ("level up graphics everywhere").
  No defined better, no acceptance test, style drift guaranteed,
  diff too big to check, rollback painful. This is how a helper takes
  its own direction — exactly what you said not to do.
- **Anything needing your taste mid-build** without sample/preview
  gates: people, Egypt palace identity, Ark redesign, menu look.
- **Parallel edits to the same giant file** while waves are stacking.
  Two hands in one 73k-line file = merge collisions and silent
  regressions. One merge point exists because of this.

## Timing — DONE, baseline frozen

The enormous update finished and **Publish #76 went live 2026-12-24
23:47 EST** on Isaac's tap (deployment `47bde7a0`). Frozen copy saved:
`backups/publish-76-2026-12-24.zip`, sha256 `91ddceb8…c7c`. Claude works
on an unzipped copy of that; the frozen original stays untouched whatever
Claude does, and #75's backup remains the deeper rollback. Options B/C
below are the record of what was considered and not chosen.

**A. After the enormous update (CHOSEN, now reality).** Clean #76
baseline, benchmarks fixed and live, Work Order 01 = Midian architecture
pilot (`WORK-ORDER-01-MIDIAN-PILOT.md`).

**B. Parallel branch, walls only, during waves.** Claude rebuilds wall
kit on a copy while waves stack here; merge later through the one
merge point. Gain: walls ready sooner. Cost: same-file merge pain,
wall kit judged against old animals/ground, rework risk when wave 8
floors/hills land. Only sane if the branch touches wall builders
exclusively and re-applies as a small diff — INFERRED: likely more
merge cost than time saved.

**C. Claude takes wave 8 (hills/floors).** Frees the main team; hills/
floors are bounded and measurable. Cost: film-shot sweep + region art
direction need your eye per region anyway; splitting the final wave
from the team that built waves 1–7 risks palette mismatch at the exact
moment everything must unify. Possible, not preferred.

## Risks and mitigations

| Risk | Mitigation in this pack |
|---|---|
| Style drift / own direction | CONSTITUTION + benchmarks + sample/preview gate per system; clearly-better-or-stop |
| Silent gameplay/save breakage | Out-of-scope list, diff-scope audit, save acid test, chapter smoke |
| Performance regression on S25/Quest | No-regression budgets, named viewpoints, device gates, instancing method |
| Two-tier people / door scope creep | In scope per Isaac 15:15, but proposal-judged: pilot + screenshots + verdict; people one-standard rule binds |
| Licence/cost trap assets | CC0/CC-BY ledger gate; ElevenLabs out; nothing that can later cost money |
| Giant unreviewable diff | One system per work order; rollback path stated; park-never-delete |
| Credentials/publishing exposure | Claude never publishes, never gets keys; preview only, merge point here |
| Biblical-accuracy drift | Integrity rules + flag-don't-fix; your triage standard |

## Season path (see SEASON-PLAN.md for the gated order)

1. **Work Order 01 = Midian architecture pilot** (QUALITY-TARGETS #1).
   Isaac judges before/after on his S25.
2. Pilot passes → region kits (Egypt/Noah/Sinai) → lighting/shadows →
   terrain/water → NPC format implementation → performance systems.
3. Code modularization/tests (Target 10) as its **own separate track**
   late in the season, only if trust is proven — never bundled with
   visual changes.
4. Every job returns through the merge point (Muse audits, Isaac
   judges, publish only on Isaac's word). Season ends with the
   hand-back checklist in SEASON-PLAN.md.

Why this order: walls are the most-seen low-quality surface beside the
#76 models, the pilot is small and reversible, and its verdict honestly
sets how wide the season goes before bigger trust is extended.

## Open questions for Isaac (simple answers)

Answered 2026-12-24 15:15: **timing** = after the enormous update,
frozen copy saved first, Claude on a copy/branch. **People/doors
scope** = everything in scope for the graphics rebuild, controlled by
proposal + pilot + Isaac verdict, not exclusion (CONSTITUTION §5).
Golden calf + choppable trees likewise proposal-judged, not banned.

Answered 2026-12-24 15:18 (Isaac, quoted):
1. Scope: "All things things are open to change for good..." —
   everything open to change for good; graphics/quality scope fully
   open, decision process (pilot + Isaac verdict for big/identity
   changes) stands.
2. Timing/sequence: "We are still carrying through with everything
   wave and update planned on here through u.. I'll let it improve
   after youve already improved and worked" — Muse completes all
   waves/update first; Claude improves after.

Closed since:
1. **First job:** decided at finalization 2026-12-24 23:59 — Work Order
   01, Midian architecture pilot, ready to paste.
2. **Code modularization:** Isaac: "idk what that means or what ur
   talking about" (2026-12-24 15:18). Explained in chat: split the
   giant single file into organized pieces + automated tests, same
   game behaviour, easier/safer future edits, risk is breakage during
   the split. **Recommendation accepted 2026-12-24 15:24** — Isaac:
   "I also think ur recommendation for #4 is fine.." Modularization
   is NOT in Claude's first work orders; graphics pilot first, split
   later only if Claude proves trustworthy.
3. **Trust ladder / rollout pace:** Isaac: "Im not sure...."
   (2026-12-24 15:18). **Trust ladder accepted 2026-12-24 15:24** —
   Isaac: "For #5 I think thats fine if you think thats best".
   Pilot one region → Isaac verdict → wider rollouts only after the
   pilot passes his judgment.
