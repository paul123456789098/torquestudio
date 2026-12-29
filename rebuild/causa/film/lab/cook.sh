#!/bin/bash
# one shot: cook.sh name [crf]
cd /home/claude/f; n=$1; CRF=${2:-28}; K=$(ls raw/$n/*.json | wc -l)
if [[ $n == pt_* ]]; then export SZ=896x1792; D=site/data_pt/${n#pt_}; PRE=${PRE_:-slow}; CR=${PCRF:-24}; else D=site/data/$n; PRE=5; CR=$CRF; fi; [ $n = hero2 ] && D=site/data/hero
nice -n 3 python3 lab.py raw/$n/ $n | tail -1; C=""; [ $n = fall -o $n = pt_fall ] && C=60; nice -n 3 python3 track.py $n $C | tail -1; nice -n 3 python3 enc.py $n $CR $PRE 16 2>/dev/null | tail -1; for e in ivf trk json; do cp enc/$n.$e $D.$e; done; echo "$n: $K pictures"
