> **CLOUD / PHONE FLOW (repo copy adapted 2026-12-25):** This repo holds game code + handoff docs only. Binary assets (narration/images/models, ~99 MB) are NOT in git. FIRST STEP in any cloud session: run `python3 fetch-assets.py` — it downloads every asset from the public game door https://the-living-scriptures.pages.dev/ and verifies sha256 against ASSETS-MANIFEST.tsv. Do this before screenshots/tests. Fetched `assets/` is gitignored: never commit assets; branches carry code + docs + screenshots only. Muse merge audit uses its local full assets. Original local pack unchanged; this note adapts the repo copy for phone/cloud use.

# START HERE, ISAAC — handing the game to Claude Code for a season

Plain steps. Nothing here can hurt the live game if you follow the two
bold rules: **keep the original zip untouched**, and **never let Claude
publish/deploy**.

## What you have

- **The frozen game:** `publish-76-2026-12-24.zip` — the exact Publish #76
  build that is live right now (103 MB). This is your untouched original.
- **This handoff pack:** the rules, the season plan, and Work Order 01
  (Midian walls pilot), ready to paste.
- **The live game** stays live at https://the-living-scriptures.pages.dev
  the whole season. Claude never touches it.

## Steps

1. **Copy the zip, then unzip the copy.** Make a new folder (call it
   something like `living-scriptures-claude-season`), put a *copy* of
   `publish-76-2026-12-24.zip` in it, and unzip there. **Keep the original
   zip somewhere safe and never edit it.** If anything goes wrong, that
   zip is the game exactly as published.
2. **Put this handoff pack in the same folder** (the unzipped pack files
   beside the game's `index.html` and `assets/`).
3. **Open Claude Code in that folder.**
4. **Paste Work Order 01 as your first message:** open
   `WORK-ORDER-01-MIDIAN-PILOT.md`, copy the whole file, paste it in.
   It tells Claude the rules, the baseline, the Midian pilot job, the
   budgets, and exactly what to deliver back.
5. **Let it work.** It should first verify the baseline, take before
   screenshots, then build the Midian wall kit on the copy. If it asks
   questions, answer plainly or send the question to Muse. If it tries
   to widen the job (other regions, people, new features), point it back
   at the work order: pilot first, your verdict, then wider.
6. **Judge the pilot.** Claude delivers before/after screenshots (same
   angles), numbers, a report saying verified vs assumed, and preview
   steps so you can walk Midian on your S25. Look verdict is yours:
   keep / adjust / revert.
7. **Send the return package back to Muse.** Claude packages its work as
   `return-wo01-midian-pilot/` (report, diff summary, screenshots,
   licences, known issues, build/test notes). Send that folder/zip to
   Muse in chat. Muse checks it against the real #76 game, runs the
   smoke/counts/save audits, shows you the result, and only merges or
   publishes on your explicit word.
8. **Next work orders** follow `SEASON-PLAN.md`: region kits → lighting →
   terrain/water → NPC format → performance → code split late. Muse
   writes each next work order from the last verdict; you paste it the
   same way. One job at a time, your verdict each time.
9. **End of season:** Claude delivers the hand-back package (checklist in
   `SEASON-PLAN.md`), Muse verifies it, and the game is fully back with
   Muse — improved, documented, and still published only on your word.

## Never list

- **Never let Claude publish, deploy, or post the game anywhere.** No
  Cloudflare, no itch.io, no Netlify, no share links. Preview on your
  phone is fine; production is Isaac + Muse only.
- **Never give Claude passwords, keys, or tokens.** It needs none. If it
  asks, stop and tell Muse.
- **Never edit the original frozen zip.** Claude works on the unzipped
  copy only. If the copy gets messed up, delete it and unzip fresh.
- **Never accept "done" without screenshots and numbers.** Same-angle
  before/after, draw calls/triangles/MB, verified vs assumed. Your phone
  is the proof; its rig is not.
- Preview saves are throwaway — your real progress lives on the public
  door address and does not carry into previews. That's normal.

## If something looks wrong

Stop Claude, keep the return package as-is, and send it to Muse with a
screenshot of what you saw. A failed pilot costs nothing: the live game
never changed, the frozen zip is untouched, and reverting is deleting a
folder.
