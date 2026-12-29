#!/bin/bash
# what comes after the main list
cd /home/claude/work/film; while [ ! -f /tmp/local.done ]; do sleep 5; done
R(){ n=$1; shift; [ -f /tmp/L_$n.ok ] && return; echo "== $n $(date +%T)" >> /tmp/local.log; python3.13 run.py "$1" > /tmp/L_$n.log 2>&1; grep -q Traceback /tmp/L_$n.log && echo "   $n FAILED" >> /tmp/local.log; touch /tmp/L_$n.ok; echo "   $n done $(date +%T)" >> /tmp/local.log; }
R cart2 '{"file":"cart2.py","TAG":"c_cart2","W":2880,"H":1560,"PLATE":1,"S":32,"SH":{"dw":2880,"thr":0.03,"bounces":4}}'
touch /tmp/local2.done
