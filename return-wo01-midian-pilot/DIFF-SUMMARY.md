# Diff summary, round 4 (against #76)

Only game file changed: `index.html`.

- Baseline sha256: `d1ed9ec0f7189bce5eff0eba750287ed38df53dff786e02b324bd1a83087e497` (5,701,303 B)
- New sha256: `e7f36b7ebe332f1b049b50e8222d78f6a04e2e86955d4ce4f690dd474fd6da94` (5,726,174 B)
- Patch: `wo01-midian.patch` (applies and reverses cleanly, both hashes checked)

| Place | Change | Why |
|---|---|---|
| New block `WO01 BOLD KIT` | Draws the new house skin, runs only with `kit:1` | The new style, visual only |
| `exHouseBuild` | `WO01 SWAP POINT` branches; colliders and doors still come from the original calls | Swaps the skin only |
| Midian builder, six houses | `kit:1` plus wall colour, corner recipe and buttress count | Turns the style on |
| Good Shepherd hut (`hutG`) | `kit:1` plus the same options | Same |
| `WO01 DOORWAY TRIM` | Parked, unused | Rollback to round 2 |
| `ch1NavPath` | One line keeps the last waypoint index in range | Bug fix, on Isaac's word 2026-12-25 |

`ch1NavPath` is shared gameplay code, outside the original work order. Isaac approved the fix separately.

## Rollback

- Back to the original houses with header post and doorstone: change `kit:1` to `trim:1` in the seven calls, or use branch `claude/wo01-midian-pilot`.
- Back to round 3: commit `be08fbf`.
- Everything back to #76: `patch -R -p1 < return-wo01-midian-pilot/wo01-midian.patch`
