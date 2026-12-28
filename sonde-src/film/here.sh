#!/bin/bash
# the same plates on this machine, politely in the background; the Mac takes whatever is not done yet
cd /home/claude/work/film
r(){ [ -f "out/$1.done" ] && return; echo "== $1 $(date -u +%T)"; nice -n 19 python3.13 run.py "$2" > /tmp/here_$1.log 2>&1 && touch out/$1.done; grep -E "PLATE|Error" /tmp/here_$1.log | tail -2; }
r c_cart '{"file":"cart.py","TAG":"c_cart","W":2880,"H":1560,"S":72,"PLATE":1,"SH":{"dw":2880,"thr":0.01}}'
r c_price1 '{"file":"price.py","TAG":"c_price1","W":2880,"H":1560,"S":64,"PLATE":1,"SLIDE":1.0,"SH":{"dw":2880,"thr":0.01}}'
r c_price0 '{"file":"price.py","TAG":"c_price0","W":2880,"H":1560,"S":64,"PLATE":1,"SLIDE":0.0,"SH":{"dw":2880,"thr":0.01}}'
r c_final '{"file":"final.py","TAG":"c_final","W":2880,"H":1560,"S":80,"PLATE":1,"SH":{"dw":2880,"thr":0.01}}'
r c_desk '{"file":"desk.py","TAG":"c_desk","W":2880,"H":1560,"S":64,"PLATE":1,"SH":{"dw":2880,"thr":0.01}}'
echo ALL $(date -u +%T)
