# THE LIVING SCRIPTURES (working repo)

Publish #76 baseline for the Claude Code graphics season. Live game: https://the-living-scriptures.pages.dev

Contents: `claude-handoff/` (constitution, season plan, work orders), `CLAUDE.md` (agent entry), `ASSETS-MANIFEST.tsv` + `fetch-assets.py`.

`index.html` (5.7 MB game code) and assets (~99 MB narration/images/models) are not in the initial upload (size limit). Run `python3 fetch-assets.py` first: downloads both from the public door, strips the analytics beacon from index.html, sha256-verifies everything. Assets gitignored, never commit; edited index.html is committed on work branches.

Flow (phone): Claude app → Code tab → cloud session on this repo, branch main → paste Work Order 01 → Claude pushes a branch → Isaac judges screenshots → branch returns to Muse for merge audit → publish only on Isaac's word. Claude never publishes/deploys.
