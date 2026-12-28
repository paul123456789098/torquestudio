#!/bin/bash
# film.sh out h from to step : the whole page as a contact sheet
o=$1; h=$2; ys=$(seq $3 $5 $4); timeout 1500 python3 dev/pg.py ../out/film "a=1" --h $h --n 3 -- $ys 2>&1 | grep -v agent-proxy | grep -E "ERR|rror:|LOG|TIMEOUT"; L=""; for y in $ys; do L="$L ../out/film_$y.jpg"; done; montage $L -tile 5x -geometry 400x+5+5 -background '#444' $o
