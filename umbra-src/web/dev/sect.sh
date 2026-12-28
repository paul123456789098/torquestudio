#!/bin/bash
# sect.sh out name y h "param=v1" "param=v2"... : one section in several states
o=$1; n=$2; y=$3; h=$4; shift 4; i=0; L=""; for q in "$@"; do timeout 250 python3 dev/pg.py ../out/_s$i "only=${ID:-$n}&$q" --el=$n --n 5 --h $h -- $y 2>&1 | grep -E "ERR|rror:|TIMEOUT"; L="$L ../out/_s${i}_$y.jpg"; i=$((i+1)); done; montage $L -tile 2x -geometry 1000x+6+6 -background '#333' $o
