#!/bin/bash
# the same place without a single ball, for what the balls hide
cd /home/claude/work/film; O=/home/claude/work/film/cpu; export TX_LIMIT=99999999999
nice -n 15 python3 film_b.py -- out=$O/K W=2048 H=1120 spp=20 thr=.03 pct=50 nob=1 f=304:449:8 > $O/k.log 2>&1
nice -n 15 python3 film_b.py -- out=$O/K W=2048 H=1120 spp=20 thr=.03 pct=50 nob=1 f=232:300:8 >> $O/k.log 2>&1
