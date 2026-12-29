#!/bin/bash
# the climb without a single ball
cd /home/claude/work/film; export TX_LIMIT=99999999999; mkdir -p cpu/k1
for f in 24 16 32 8 40 48 56 64 20 28 12 36 4 44 52 60 72; do g=$(printf %04d $f); [ -s cpu/k1/K_$g.exr ] || nice -n 5 python3 film_b.py -- out=/home/claude/work/film/cpu/k1/K W=2048 H=1120 spp=12 thr=.04 pct=100 nob=1 f=$f:$((f+1)):1 >> cpu/k3.log 2>&1; done; echo ALL5 >> cpu/k3.log
