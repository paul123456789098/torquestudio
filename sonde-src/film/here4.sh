#!/bin/bash
cd /home/claude/work/film
r(){ [ -f "out/$2_raw$1.exr" ] && return; echo "== $2 pass $1 $(date -u +%T)"; RAW=$1 nice -n 19 python3.13 run.py "$3" > /tmp/here_$2.log 2>&1; grep -E "PLATE|Error|rror:" /tmp/here_$2.log | grep -v -E "CUEW|EGL" | tail -2; }
N='"NIGHT":{"moon":8,"sky":300,"lamp":1.5}'
echo "== depth of three $(date -u +%T)"; nice -n 5 python3.13 run.py "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[2.5,1.5,0.5],\"SH\":{\"dw\":2880,\"color\":false},$N}" > /tmp/here_z.log 2>&1; grep -E "DEPTH|rror" /tmp/here_z.log | grep -v -E "CUEW|EGL"
for p in 1 2; do for k in 15:1.5 05:0.5 25:2.5; do r $p c_h${k%%:*} "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[${k##*:}],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"; done; done
echo ALL $(date -u +%T)
