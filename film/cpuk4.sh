#!/bin/bash
# between the frames where one can stop: twice as close
cd /home/claude/work/film; export TX_LIMIT=99999999999
while [ ! -s cpu/k2/K_0416.exr ]; do sleep 3; done; sleep 2; pkill -f cpuk3.sh; sleep 1; pkill -f "film_b.py -- out=/home/claude/work/film/cpu/k2/K"; sleep 2
for f in 340 332 324 348 316 308 356 364 372 408 400 392 384 376 296 288 280 272 264 256 248 240 232; do [ -s cpu/k2/K_0$f.exr ] || nice -n 12 python3 film_b.py -- out=/home/claude/work/film/cpu/k2/K W=2048 H=1120 spp=12 thr=.04 pct=100 nob=1 f=$f:$((f+1)):1 >> cpu/k2.log 2>&1; done; echo ALL4 >> cpu/k2.log
