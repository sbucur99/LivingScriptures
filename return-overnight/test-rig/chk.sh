#!/bin/bash
# chk.sh SNAP N : smoke, fingerprints vs #76, film audits e3,e6
./all17.sh $1 c$2 > c$2.txt; cut -c1-140 c$2.txt; echo "SMOKE chapters $(grep -c "errs" c$2.txt) clean $(grep -c "errs 0" c$2.txt)"; ./fpall.sh $1 h$2; python3 fpcmp.py h0 h$2
for e in e3 e6; do timeout 170 node audit.js $1 a$2 x 1 $e & done; wait; echo CHKDONE
