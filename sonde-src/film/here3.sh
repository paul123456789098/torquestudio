#!/bin/bash
cd /home/claude/work/film
r(){ [ -f "out/$2_raw$1.exr" ] && return; echo "== $2 pass $1 $(date -u +%T)"; RAW=$1 nice -n 19 python3.13 run.py "$3" > /tmp/here_$2.log 2>&1; grep -E "PLATE|Error|rror:" /tmp/here_$2.log | grep -v -E "CUEW|EGL" | tail -2; }
N='"NIGHT":{"moon":8,"sky":300,"lamp":1.5}'
r 1 c_h25 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[2.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
r 1 c_h15 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[1.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
r 1 c_h05 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[0.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
r 2 c_h25 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[2.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
r 2 c_h15 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[1.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
r 2 c_h05 "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[0.5],\"SH\":{\"dw\":2880,\"thr\":0.01},$N}"
echo ALL $(date -u +%T)
