# Build and test notes

No build step.

## Look at it

    git checkout claude/wo01-midian-bold
    python3 -m http.server 8000

The edited `index.html` needs the `assets/` files beside it. `fetch-assets.py` replaces an edited `index.html` with the live one (or stops if the download fails). So fetch first, then restore the edit:

    python3 fetch-assets.py
    git checkout -- index.html

Open http://localhost:8000 on the same computer. For the S25 on the same Wi-Fi, use http://COMPUTER-IP:8000. Or use a private preview deployment that Isaac or Muse controls, never production.
**Preview saves are throwaway. Progress does not carry over.**

Path to the houses: Exodus Chapter 3, gather the flock, then LEAD THE FLOCK TO MOUNT HOREB.

## Rerun the checks

Needs Node with Playwright and Chromium. `BASE` is a clean #76 folder with assets, `NEW` is this branch with assets. Run from `test-rig/`:

    node shots.js  BASE out-before shots 2      # screenshots + numbers
    node shots.js  NEW  out-after  shots 2
    node smoke.js  BASE sm-b smoke 1 flock      # also: films, stages, regions
    node smoke.js  NEW  sm-a smoke 1 flock
    python3 diff.py                             # compares sm-b and sm-a
    node smoke_eg.js BASE sm-eb1 smoke 1 regions   # Egypt alone
    node gs.js NEW x                            # Good Shepherd + save check
    node navcount.js NEW x                      # flock route + error count
    node ch2.js NEW x smoke                     # Ch.2 in Midian
    node sight.js BASE sight-b0.json x 1 0      # film sight rays; also shard 1, and NEW as sight-a0/a1
    node dense.js BASE d-b0.json x 1 0          # the two flagged shots, fine grid; also 1, and NEW as d-a0/a1
    python3 dcmp.py                             # compares the dense results
    node film.js NEW out-after shots 2          # renders the flagged shots
    node wl5.js NEW x ; node wl99.js NEW x      # wolf trace with fixed random numbers; compare with BASE

`dense.js` and `film.js` read camera positions from `sight-b0.json`, so run `sight.js` on BASE first.
Wolf arrival times are random in the game. Compare them only with `wl5.js` and `wl99.js`.

Compare Egypt with `smoke_eg.js`. In the five-region run its mesh count drifts with load timing; run alone it was identical in 4 of 4 runs.
Frame rate on this rig means nothing.
