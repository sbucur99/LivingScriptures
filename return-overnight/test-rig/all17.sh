#!/bin/bash
# all 17 chapters, 4 at a time. usage: all17.sh DIR OUT
(for g in n1,n2,n3,n4 n5,n6,n7 e1,e2,e3,e4 e5,e6,e7; do timeout 170 node ch17.js $1 $2 x 0.5 $g & done; wait; for g in e8 e9 e10; do timeout 100 node ch17.js $1 $2 x 0.5 $g & done; wait) | sort -V
