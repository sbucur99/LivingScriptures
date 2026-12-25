# Diff summary, round 2 (against #76)

Only game file changed: `index.html`.

- Baseline sha256: `d1ed9ec0f7189bce5eff0eba750287ed38df53dff786e02b324bd1a83087e497` (5,701,303 B)
- New sha256: `17552d7db87364e8e9132a7bb37ecec595f64155a2f465a4934ae8d21f6bc366` (5,702,314 B)
- Patch: `wo01-midian.patch` (applies and reverses cleanly, both hashes checked)

| Place | Change | Why |
|---|---|---|
| `exHouseBuild` | New block `WO01 DOORWAY TRIM`, runs only with `trim:1` | Header post and doorstone, visual only |
| Midian builder, six houses | `trim:1` | Turns the trim on |
| Good Shepherd hut (`hutG`) | `trim:1` | Same |
| `ch1NavPath` | One line keeps the last waypoint index in range | Bug fix, on Isaac's word 2026-12-25 |

`ch1NavPath` is shared gameplay code, outside the original work order. Isaac approved the fix separately.

## Rollback

- Trim: remove `trim:1,` from the seven calls.
- Bug fix: remove the line marked `BUG FIX (2026-12-25)`.
- Everything: `patch -R -p1 < return-wo01-midian-pilot/wo01-midian.patch`
