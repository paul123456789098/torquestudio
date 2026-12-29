#!/bin/bash
# the last three frames of the dive, then the seasons go on
cd /home/claude/work/film; O=/home/claude/work/film/cpu; export TX_LIMIT=99999999999
nice -n 15 python3 film_b.py -- out=$O/B W=2048 H=1120 spp=32 thr=.02 pct=100 f=522,520,516 > $O/b.log 2>&1
kill -CONT $(pgrep -f film_c.py)
