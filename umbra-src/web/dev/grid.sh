#!/bin/bash
# grid.sh out "q1" "q2" ... : each query at y=0 -> contact sheet
o=$1; shift; i=0; L=""; for q in "$@"; do timeout 200 python3 dev/pg.py ../out/_$i "$q" 0 --n 4 2>&1 | grep -E "ERR|rror:|TIMEOUT"; L="$L ../out/_${i}_0.jpg"; i=$((i+1)); done; montage $L -tile 2x -geometry 1000x+6+6 -background '#333' $o
