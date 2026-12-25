# WORK ORDER — one system at a time

Copy this file per job. No job starts without Isaac's word on the
filled order. One system per order; never bundle categories.
Read CONSTITUTION.md first — it overrides anything here that conflicts.

---

**Work order #:** ___  **Date:** ___  **Isaac's start word:** (quote/date)
**System:** (e.g. Midian walls pilot — QUALITY-TARGETS #1)
**Baseline build:** Publish #76 frozen copy (deployment 47bde7a0) or the
last Isaac-approved stacked build — state which, with index sha256

## Goal (one plain sentence)

What "better" means for this system, in Isaac's taste. If this can't
be stated plainly, do not start.
Example: "Midian street walls read as solid mudbrick at gameplay
distance — correct texture scale, base/top trim, no stretched brick —
same footprints, same colliders."

## In scope

- Exact builders/regions/assets that may change:
- Approved design/benchmark it must match:
- Before screenshots attached (same-angle set, incl. Isaac's spot):

## Out of scope (explicit)

- Gameplay / story / dialogue / objectives / saves: untouched.
- NPC bodies, doors, windows, calf, trees: in scope (Isaac 2026-12-24 15:15) but proposal-judged — pilot + screenshots + verdict before rollout (CONSTITUTION §5).
- Shipped #76 benchmark systems nearby (do not restyle unasked):
- Isaac-decision items nearby (golden calf / choppable trees / people / other) and pilot/verdict plan:

## Budgets

- Draw calls / triangles at named viewpoints: before ___ → must not exceed ___
- Download added: ≤ ___ MB, stated exactly in report
- Load-time change: stated; heavier first load only if reasonable
- Licence: CC0, or CC-BY with credit + ledger entry. Nothing else.

## Deliverable

1. Stacked, unpublished change. Public build untouched. No publishing.
2. Report (CONSTITUTION §9): what changed biggest-first · before/after
   same-angle screenshots close + gameplay distance · numbers table ·
   verified vs assumed · risks/regressions checked · his-call items in
   simple yes/no form.
3. Private preview for Isaac's S25 (+ Quest note if rendering shared).
4. Diff-scope audit: every builder touched; counts same where replacing;
   protected pieces proven unchanged where relevant.
5. Rollback path stated: how this one change reverts cleanly alone.

## Acceptance (from ACCEPTANCE-TESTS.md)

- [ ] Rig: syntax clean, zero console errors, chapter smoke for touched areas
- [ ] Screenshots: same angle/light/state, judged thing clearly visible
- [ ] Numbers: no regression at named viewpoints, MB stated
- [ ] Saves: progress loads; Sandbox writes nothing; acid-test note if shared systems touched
- [ ] Isaac S25 verdict (look + FPS gate): ___
- [ ] Isaac Quest verdict (if applicable): ___
- [ ] Keep / adjust / revert — Isaac's call, recorded with date

## Stop conditions — stop and ask Isaac if any appears

Gameplay/story/save/dialogue change needed · footprint/collider meaning
must move · visual difference from approved design · new content or
addition · big/identity change without pilot+verdict · licence unclear/gated · measured
performance regression · film framing changes · biblical conflict ·
credentials/publishing/spending required.

## Result (filled after verdict)

Verdict + date: ___  ·  What was kept/adjusted/reverted: ___
Lesson recorded for next order: ___
