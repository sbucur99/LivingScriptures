# Build and test notes

## How it was measured
Headless Chromium with a software renderer, same camera angles in #76 and this branch. Draw calls and triangles include the shadow pass. They are counts, not frame rates.

## Per stage (draw calls / triangles)
A dash means that view was not measured at that stage. Stages 1–3 were not measured separately in this table.

| View | #76 | Stage 4 | Stage 5 | Stage 6 | Stage 8 | Final |
|---|---|---|---|---|---|---|
| Midian well | 1138 / 341k | 1142 / 372k | – | – | 834 / 495k | 857 / 458k |
| Midian from above | 1414 / 378k | 1414 / 421k | – | – | 1011 / 514k | 1017 / 462k |
| Egypt market | 4302 / 1369k | – | 4321 / 1452k | 2634 / 1532k | 2634 / 1713k | 2617 / 1472k |
| Egypt, Goshen | 3868 / 1494k | – | 3889 / 1580k | 2343 / 1630k | 2347 / 1792k | 2362 / 1524k |
| Egypt from above | 4977 / 1632k | – | 4997 / 1718k | 3113 / 1677k | 3113 / 1850k | 3097 / 1678k |
| Throne hall | 1685 / 675k | – | 1697 / 754k | 1095 / 834k | 1095 / 907k | 1034 / 670k |
| Noah village | 2772 / 460k | – | 2776 / 473k | 2281 / 513k | 2273 / 516k | 2068 / 476k |
| Noah house, inside | 1734 / 339k | – | 1737 / 345k | 1524 / 356k | 1516 / 354k | 1301 / 323k |
| Shepherd quest | 1185 / 200k | 1057 / 300k | – | – | – | 626 / 368k |
| Slot canyon | 25 / 19k | 25 / 43k | – | – | – | 22 / 52k |

Stage 7 changed animals only. Triangles per animal: goat 3,108 → 3,514; horse 3,060 → 3,466; camel 2,964 → 3,370; wolf and dog 2,400 → 2,950; cat 5,784 → 6,334. Sheep, donkey, cow and ox unchanged.

One person went from 25 meshes and 2,054 triangles to 6 meshes and 3,985 up close, with a light copy past about 20 m.

## Software-renderer frame time at 1280×720 (ms)
| View | #76 | Final |
|---|---|---|
| Egypt, Goshen | 575 | 744 |
| Midian road | 264 | 392 |
| Sinai camp | 270 | 346 |

A processor drew these, not a graphics chip. Do not read them as phone numbers.

## Every matching view, #76 → final
| View | Draw calls, #76 → now | Triangles, #76 → now |
|---|---|---|
| c1-start | 25 → 22 (-12%) | 19k → 52k (+175%) |
| c2-mid | 24 → 21 (-12%) | 19k → 52k (+179%) |
| c3-side | 16 → 15 (-6%) | 18k → 51k (+182%) |
| c4-exit | 10 → 16 (+60%) | 19k → 47k (+151%) |
| e1-market | 4,302 → 2,617 (-39%) | 1,369k → 1,472k (+8%) |
| e10-fields | 2,821 → 1,538 (-45%) | 1,254k → 1,151k (-8%) |
| e11-brick | 2,100 → 1,172 (-44%) | 736k → 759k (+3%) |
| e12-inside | 3,188 → 1,845 (-42%) | 1,390k → 1,307k (-6%) |
| e13-street | 3,203 → 1,935 (-40%) | 1,134k → 1,143k (+1%) |
| e14-row | 3,557 → 2,115 (-41%) | 1,233k → 1,238k (+0%) |
| e15-stores | 1,750 → 1,049 (-40%) | 845k → 836k (-1%) |
| e16-ditch | 2,052 → 1,275 (-38%) | 1,199k → 1,078k (-10%) |
| e17-field | 2,956 → 1,840 (-38%) | 1,265k → 1,224k (-3%) |
| e18-bricks | 2,319 → 1,278 (-45%) | 829k → 832k (+0%) |
| e2-goshen | 3,868 → 2,362 (-39%) | 1,494k → 1,524k (+2%) |
| e3-goshen-back | 2,563 → 1,676 (-35%) | 1,107k → 1,109k (+0%) |
| e4-nile | 2,113 → 1,130 (-47%) | 1,099k → 1,005k (-9%) |
| e5-quarter | 3,352 → 1,968 (-41%) | 1,267k → 1,310k (+3%) |
| e6-fore | 2,940 → 1,852 (-37%) | 972k → 1,047k (+8%) |
| e7-throne | 1,679 → 1,034 (-38%) | 672k → 670k (-0%) |
| e8-store | 1,595 → 903 (-43%) | 825k → 812k (-2%) |
| e9-aerial | 4,977 → 3,097 (-38%) | 1,632k → 1,678k (+3%) |
| m1-well | 1,138 → 857 (-25%) | 341k → 458k (+34%) |
| m2-aerial | 1,414 → 1,017 (-28%) | 378k → 462k (+22%) |
| m3-horeb | 647 → 433 (-33%) | 214k → 248k (+16%) |
| m4-graze | 740 → 566 (-24%) | 251k → 307k (+22%) |
| m5-lane | 993 → 688 (-31%) | 253k → 342k (+35%) |
| m6-road | 1,195 → 911 (-24%) | 340k → 416k (+22%) |
| m7-bush | 122 → 117 (-4%) | 91k → 127k (+39%) |
| m8-horeb | 93 → 88 (-5%) | 82k → 117k (+43%) |
| n1-aerial | 3,133 → 2,327 (-26%) | 513k → 532k (+4%) |
| n1-farm | 1,688 → 1,237 (-27%) | 338k → 323k (-4%) |
| n1-forest | 1,314 → 939 (-29%) | 295k → 275k (-7%) |
| n1-hills | 1,424 → 1,023 (-28%) | 302k → 286k (-5%) |
| n1-house | 1,783 → 1,328 (-26%) | 343k → 314k (-9%) |
| n1-inside | 1,734 → 1,301 (-25%) | 339k → 323k (-5%) |
| n1-market | 2,772 → 2,068 (-25%) | 460k → 476k (+4%) |
| n1-market2 | 2,124 → 1,585 (-25%) | 404k → 453k (+12%) |
| n1-road | 1,869 → 1,412 (-24%) | 366k → 338k (-7%) |
| n2-ark | 1,574 → 1,147 (-27%) | 308k → 304k (-1%) |
| n2-work | 1,458 → 1,111 (-24%) | 301k → 290k (-4%) |
| n3-ark | 2,705 → 2,311 (-15%) | 430k → 509k (+19%) |
| n3-deck | 2,026 → 1,729 (-15%) | 365k → 425k (+16%) |
| n5-deck | 1,598 → 1,458 (-9%) | 260k → 286k (+10%) |
| n5-flood | 2,515 → 2,212 (-12%) | 339k → 409k (+20%) |
| n6-dry | 2,382 → 2,157 (-9%) | 339k → 426k (+26%) |
| n6-peaks | 1,244 → 1,047 (-16%) | 193k → 237k (+23%) |
| n6-peaks2 | 1,124 → 1,049 (-7%) | 194k → 241k (+24%) |
| n6-valley | 1,113 → 1,035 (-7%) | 185k → 227k (+22%) |
| n7-altar | 1,842 → 1,666 (-10%) | 276k → 376k (+36%) |
| n7-camp | 2,350 → 2,093 (-11%) | 327k → 456k (+39%) |
| night q1-mouth | 1,185 → 622 (-48%) | 200k → 362k (+81%) |
| night q2-in | 1,166 → 556 (-52%) | 187k → 355k (+89%) |
| night q3-bend | 1,137 → 536 (-53%) | 184k → 346k (+88%) |
| night q4-air | 1,091 → 560 (-49%) | 209k → 360k (+73%) |
| night q5-exit | 921 → 388 (-58%) | 143k → 275k (+92%) |
| night q6-camp | 772 → 369 (-52%) | 124k → 250k (+102%) |
| night q7-gear | 931 → 509 (-45%) | 178k → 381k (+115%) |
| q1-mouth | 1,185 → 626 (-47%) | 200k → 368k (+84%) |
| q2-in | 1,166 → 558 (-52%) | 187k → 359k (+92%) |
| q3-bend | 1,137 → 538 (-53%) | 184k → 349k (+90%) |
| q4-air | 1,091 → 562 (-48%) | 209k → 371k (+78%) |
| q5-exit | 921 → 390 (-58%) | 143k → 278k (+94%) |
| q6-camp | 772 → 371 (-52%) | 124k → 253k (+104%) |
| q7-gear | 931 → 509 (-45%) | 178k → 381k (+115%) |
| r1-depart | 137 → 140 (+2%) | 321k → 317k (-1%) |
| r2-road | 112 → 118 (+5%) | 280k → 284k (+1%) |
| r3-shore | 49 → 54 (+10%) | 207k → 229k (+11%) |
| r3b-shore | 66 → 73 (+11%) | 212k → 236k (+11%) |
| r4-aerial | 78 → 87 (+12%) | 221k → 214k (-3%) |
| r5-succoth | 92 → 89 (-3%) | 206k → 235k (+14%) |
| r6-rocks | 97 → 94 (-3%) | 236k → 234k (-1%) |
| s1-camp | 606 → 339 (-44%) | 354k → 441k (+25%) |
| s10-fire | 571 → 388 (-32%) | 358k → 438k (+22%) |
| s11-boulder | 255 → 189 (-26%) | 99k → 143k (+45%) |
| s2-gather | 472 → 233 (-51%) | 330k → 424k (+28%) |
| s3-tents | 558 → 277 (-50%) | 333k → 411k (+23%) |
| s4-craft | 454 → 224 (-51%) | 318k → 385k (+21%) |
| s5-aerial | 534 → 332 (-38%) | 342k → 420k (+23%) |
| s6-trail | 173 → 113 (-35%) | 211k → 264k (+25%) |
| s7-pens | 430 → 314 (-27%) | 248k → 325k (+31%) |
| s8-tent | 685 → 403 (-41%) | 365k → 445k (+22%) |
| s9-tent2 | 619 → 350 (-43%) | 350k → 428k (+22%) |
| w1-marah | 52 → 66 (+27%) | 203k → 240k (+19%) |
| w2-elim | 38 → 46 (+21%) | 169k → 194k (+15%) |
| w3-sin | 76 → 89 (+17%) | 263k → 293k (+12%) |
| w4-reph | 62 → 64 (+3%) | 167k → 181k (+9%) |
| w5-aerial | 92 → 95 (+3%) | 252k → 264k (+5%) |
| w6-trail | 38 → 47 (+24%) | 140k → 165k (+18%) |
| w7-reph | 51 → 55 (+8%) | 144k → 168k (+17%) |

## Tests on the last game commit (`086ae23`)
1. 17 of 17 chapter starts load with no errors. The full run showed 16: Exodus 4 hit the script's 170 s limit while other jobs were running. It passed when run alone.
2. Film-camera check: Ch.3 53 of 53 clear, Ch.6 21 of 29. The blocked eight match #76.
3. Tree chopping count matches #76 (run on an earlier commit).

`test-rig/` holds the main scripts. They expect the paths of the machine they were written on.
