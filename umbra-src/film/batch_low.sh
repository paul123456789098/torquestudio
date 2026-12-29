#!/bin/bash
# the whole film small, on this machine, in the order it is needed: batch_low.sh "A 0:96:2 .6667 24" "E 0:90:2 .6667 20" ...
cd /home/claude/umbra/film; O=/home/claude/film/low
for j in "$@"; do set -- $j; nice -n 12 python3.13 shots.py $1 $2 $O/$1 $3 $4 >> /tmp/film/low.log 2>&1; done
