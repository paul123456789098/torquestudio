#!/bin/bash
cd /home/claude/work/film
N='"NIGHT":{"moon":8,"sky":300,"lamp":1.5}'
for k in 2.5 1.5 0.5; do echo "== z $k $(date -u +%T)"; ZONLY=1 python3.13 run.py "{\"file\":\"trace.py\",\"TAG\":\"c_h\",\"W\":2880,\"H\":1560,\"S\":36,\"SLIDE\":0.0,\"PLATE\":1,\"KEYS\":[$k],\"SH\":{\"dw\":2880,\"color\":false},$N}" > /tmp/here_z$k.log 2>&1; grep -E "DEPTH|rror" /tmp/here_z$k.log | grep -v -E "CUEW|EGL"; done; echo ZDONE $(date -u +%T)
