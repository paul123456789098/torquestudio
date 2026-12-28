#!/bin/bash
# the container's own share of the frames, one reel after another, quietly
cd /home/claude/work/film
while pgrep -f "film_j.py -- out=" >/dev/null; do sleep 5; done
export TX_LIMIT=99999999999
nice -n 19 python3 film_c.py -- out=/home/claude/work/film/cpu/C W=2048 H=1120 spp=14 thr=.03 pct=100 f=0:36:1 > cpu/c.log 2>&1
nice -n 19 python3 film_e.py -- out=/home/claude/work/film/cpu/E W=2048 H=1120 spp=14 thr=.03 pct=100 f=0:73:4 > cpu/e.log 2>&1
