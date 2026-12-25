# THE LIVING SCRIPTURES — Claude Code entry point

Read `claude-handoff/README-HANDOFF.md` and `claude-handoff/CONSTITUTION.md` first, then the active work order (start: `claude-handoff/WORK-ORDER-01-MIDIAN-PILOT.md`).

Baseline: Publish #76 (live https://the-living-scriptures.pages.dev). This repo = docs + manifest; index.html + binary assets are fetched by script (initial upload size limit), then edited index.html IS committed on work branches.

FIRST STEP every cloud session: `python3 fetch-assets.py` (downloads index.html + ~99 MB assets from the public door, strips analytics beacon, verifies sha256). Never commit `assets/`; DO commit your edited `index.html` on the work branch.

Hard rules: never publish/deploy; never change story/gameplay/saves/objectives; biblical integrity; one-standard people; S25 phone + Quest 3 performance; before/after screenshots same angles; report verified vs assumed; return package per work order for Muse merge audit; Isaac judges, Muse merges/publishes only on Isaac's word.
