# THE LIVING SCRIPTURES (private working repo)

Publish #76 baseline for the Claude Code graphics season. Live game: https://the-living-scriptures.pages.dev

Contents: `index.html` (whole game code), `claude-handoff/` (constitution, season plan, work orders), `CLAUDE.md` (agent entry), `ASSETS-MANIFEST.tsv` + `fetch-assets.py`.

Assets (~99 MB narration/images/models) are not in git. Run `python3 fetch-assets.py` to download + sha256-verify them from the public door into `assets/` (gitignored, never commit).

Flow (phone): Claude app → Code tab → cloud session on this repo, branch main → paste Work Order 01 → Claude pushes a branch → Isaac judges screenshots → branch returns to Muse for merge audit → publish only on Isaac's word. Claude never publishes/deploys.
