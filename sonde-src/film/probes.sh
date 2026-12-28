#!/bin/bash
cd /home/claude/work/film
r(){ echo "== $1 $(date -u +%T)"; python3.13 run.py "$1" > /tmp/probe.log 2>&1 || tail -3 /tmp/probe.log; }
r '{"file":"wall.py","TAG":"wb","W":720,"H":390,"S":32,"LITE":1,"PLATE":1,"CY":23150,"SH":{"dw":960}}'
r '{"file":"wall.py","TAG":"wa","W":720,"H":390,"S":32,"LITE":1,"PLATE":1,"CY":22350,"SH":{"dw":960}}'
r '{"file":"cart.py","TAG":"cc","W":720,"H":390,"S":32,"LITE":1,"PLATE":1,"SH":{"dw":960}}'
r '{"file":"price.py","TAG":"pp1","W":720,"H":390,"S":32,"LITE":1,"PLATE":1,"SLIDE":1.0,"SH":{"dw":960}}'
r '{"file":"price.py","TAG":"pp0","W":720,"H":390,"S":32,"LITE":1,"PLATE":1,"SLIDE":0.0,"SH":{"dw":960}}'
r '{"file":"desk.py","TAG":"dq","W":720,"H":390,"S":28,"LITE":1,"PLATE":1,"SH":{"dw":960}}'
r '{"file":"final.py","TAG":"ff","W":720,"H":390,"S":48,"LITE":1,"PLATE":1,"SH":{"dw":960}}'
r '{"file":"board.py","TAG":"bq","W":720,"H":390,"S":24,"LITE":1,"PLATE":1,"PHASES":[0.17,0.33,0.5,0.67,0.83,1.0],"SH":{}}'
echo ALL DONE $(date -u +%T)
