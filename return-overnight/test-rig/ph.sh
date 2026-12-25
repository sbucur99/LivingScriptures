# ph.sh SIZE OUT SNAP : all phone boards, measured
E='ex:craft|door|run|battle|arms|nile|dig'; N='noah:look|pack|cover|beam|leaks|fish|pitch|door7'
for q in "$E" "$N"; do (MEAS=1 PH=$1 timeout 58 node gal2.js $3 $2 x 1 "$q" 2>&1 | sed "s/^/$1 /") & done; wait
