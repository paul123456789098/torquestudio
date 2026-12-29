#!/bin/bash
# a quick look at a tall shot: ptp.sh p_hero.py "frames" name [extra cfg]
export HOME=/home/claude/w/bh; cd /home/claude/f; cp pt/*.py $HOME/claude-blend/assets/re_causa/film/
../w/bvenv/bin/python run.py $1 "dict(name='$3',frames=[$2],w=${PW:-336},h=${PH:-672},spp=${SPP_:-14},thr=.08,gpu=False,coarse=1,nomirror=1,box=1,budget=1e9$4)" 2>&1 | grep -E "Error|error|Trace|line|^\[" | grep -v Deprec | tail -${5:-12}
