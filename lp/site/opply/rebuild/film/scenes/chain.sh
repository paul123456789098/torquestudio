#!/bin/bash
# after the sun shot: the tail of the belt, then the upright burst on this machine
cd /home/claude/work/film; while ! grep -q SUFDONE out/drafts.log; do sleep 5; done
./rs.sh cpu.py ln 1920 40 1.0 "list(range(59,50,-1))" lnF > out/lnF.log 2>&1; echo LNFDONE >> out/drafts.log
L=$(python3 -c "import json;print(json.load(open('/home/claude/work/film/sel_p.json'))['v'])")
./rs.sh up.py b 720 40 1.0 "$L" pbF > out/pbF.log 2>&1; echo PBFDONE >> out/drafts.log
