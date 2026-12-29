#!/bin/bash
# what comes after the main list
cd /home/claude/work/film; while [ ! -f /tmp/local.done ]; do sleep 5; done
R(){ n=$1; shift; [ -f /tmp/L_$n.ok ] && return; echo "== $n $(date +%T)" >> /tmp/local.log; python3.13 run.py "$1" > /tmp/L_$n.log 2>&1; grep -q Traceback /tmp/L_$n.log && echo "   $n FAILED" >> /tmp/local.log; touch /tmp/L_$n.ok; echo "   $n done $(date +%T)" >> /tmp/local.log; }
R pq1 '{"file":"price2.py","TAG":"d_pq1","POS":[0.5,0.57,0.5],"W":2880,"H":1560,"PLATE":1,"S":18,"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
R pq0 '{"file":"price2.py","TAG":"d_pq0","POS":[0.0,0.0,0.0],"W":2880,"H":1560,"PLATE":1,"S":18,"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
R fix '{"file":"fix.py","TAG":"f3_fix","W":2880,"H":1560,"PLATE":1,"S":28,"CAM":{"mm":37,"shift":[-0.182,0.018]},"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
R pq2 '{"file":"price2.py","TAG":"d_pq2","POS":[0.57,0.5,0.5],"W":2880,"H":1560,"PLATE":1,"S":18,"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
R pq3 '{"file":"price2.py","TAG":"d_pq3","POS":[0.5,0.5,0.57],"W":2880,"H":1560,"PLATE":1,"S":18,"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
touch /tmp/local2.done
