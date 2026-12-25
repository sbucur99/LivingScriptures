#!/bin/bash
# fullset.sh SNAP OUT DSF : every region, by day + quest by night
S=$1;O=$2;D=$3;mkdir -p $O
run(){ timeout 400 node tour.js $S $O x $D $1 | tail -1 | cut -c1-60; }
n(){ timeout 400 node noah.js $S $O x $D $1 | tail -1 | cut -c1-60; }
(run egypt; run midian; run route; run canyon) & (run wilderness; run sinai; run quest; mkdir -p $O/night; timeout 400 node tourN.js $S $O/night x $D quest | tail -1 | cut -c1-60) & (n 1; n 2; n 3; n 5; n 6; n 7) & wait; echo FULLDONE
