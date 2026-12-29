#!/bin/bash
# the empty stand at full size: first the part where one can stop and look, then the rest
cd /home/claude/work/film; export TX_LIMIT=99999999999
r(){ nice -n 12 python3 film_b.py -- out=/home/claude/work/film/cpu/k2/K W=2048 H=1120 spp=12 thr=.04 pct=100 nob=1 f=$1 >> cpu/k2.log 2>&1; }
r 304:329:8; r 344:369:8; r 376:441:8; r 232:297:8; echo ALL >> cpu/k2.log
