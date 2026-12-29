#!/bin/bash
# the words on the walls once more, on this machine: again.sh script name "frames" [extra]
export HOME=/home/claude/w/bh; cd /home/claude/f
nice -n 5 ../w/bvenv/bin/python run.py $1 "dict(name='$2',frames=[$3],spp=34,thr=.034,gpu=False,coarse=1,again=1,budget=1e9$4)" 2>&1 | grep -E "Error|error|Trace|line|^\[" | grep -v Deprec
