#!/bin/bash
# the same plates on this machine, politely in the background, in passes that add up
cd /home/claude/work/film
r(){ [ -f "out/$2_raw$1.exr" ] && return; echo "== $2 pass $1 $(date -u +%T)"; RAW=$1 nice -n 19 python3.13 run.py "$3" > /tmp/here_$2.log 2>&1; grep -E "PLATE|Error" /tmp/here_$2.log | grep -v -E "CUEW|EGL" | tail -2; }
for p in 1 2 3; do
r $p c_cart '{"file":"cart.py","TAG":"c_cart","W":2880,"H":1560,"S":24,"PLATE":1,"SH":{"dw":2880,"thr":0.01}}'
r $p c_price1 '{"file":"price.py","TAG":"c_price1","W":2880,"H":1560,"S":24,"PLATE":1,"SLIDE":1.0,"SH":{"dw":2880,"thr":0.01}}'
r $p c_price0 '{"file":"price.py","TAG":"c_price0","W":2880,"H":1560,"S":24,"PLATE":1,"SLIDE":0.0,"SH":{"dw":2880,"thr":0.01}}'
r $p c_final '{"file":"final.py","TAG":"c_final","W":2880,"H":1560,"S":28,"PLATE":1,"SH":{"dw":2880,"thr":0.01}}'
done
echo ALL $(date -u +%T)
