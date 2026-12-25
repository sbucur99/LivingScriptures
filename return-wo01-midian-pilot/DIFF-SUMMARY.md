# Diff summary

Only game file changed: `index.html`.

- Baseline sha256: `d1ed9ec0f7189bce5eff0eba750287ed38df53dff786e02b324bd1a83087e497` (5,701,303 B)
- New sha256: `4154769d23fc42a1a7e592aa06eef49e8c9a61506a2a69e8cdd6cee46d81781b` (5,723,803 B)
- Patch: `wo01-midian.patch`. Applies to #76 to give the new hash, and reverses to the baseline hash (both checked).

| Place | Change | Why |
|---|---|---|
| New block `WO01 ARCHITECTURE KIT` before `exHouseBuild` | `exKitMats`, `exKitFinish`, `exKitBuf`, `exKitQuad`, `exKitHouse`, `exKitFlush`, `exKitDoorPull` | The reusable kit |
| `exHouseBuild` (shared by regions) | Two marked swap points, active only with `kit:1` | Original wall calls still run for colliders; their plain meshes are not shown |
| `exHouseBuild`, door handle | Three handle pieces drawn as one, kit houses only | Saves draw calls; same pieces and places |
| Midian builder | `kit:1` on the six houses, plus one `exKitFlush` | Turns the kit on |
| Good Shepherd hut (`hutG`) | `kit:1`, plus its own `exKitFlush` | The hut stands in Midian and shows and hides by itself |

Not touched: story, dialogue, objectives, saves, colliders, door/window positions, people, animals, trees, fences, props, audio, other regions.

## Rollback (any one)

- `git revert` the commit titled "WO01: Midian architecture kit pilot".
- `patch -R -p1 < return-wo01-midian-pilot/wo01-midian.patch`
- Remove `kit:1,` from the seven calls. The kit block then goes unused.
