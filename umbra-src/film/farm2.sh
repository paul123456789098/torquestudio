#!/bin/bash
# all the frames of the second cut, one shot after another; can be stopped and started again at any time
cd /home/claude/umbra/film; O=/home/claude/film/two
go(){ for t in 1 2 3; do [ -f $O/skip_$1 ] && return; nice -n 8 python3.13 shots.py $1 $2 $O/$1 $3 $4 2>&1 | grep -E "ready|rendered|Error|rror:" | grep -v CUEW | sed "s/^/$(date +%H:%M) $1 /"; done; }
go Q 0,1 .8 20
go S 0,1 1. 28
go CF 1,2,3,4,5,6 .66 13
[ -f $O/hi/A_056.exr ] || nice -n 8 python3.13 shots.py A 56 $O/hi 1.3333 22 2>&1 | grep -E 'rendered|rror:' | grep -v CUEW
go D 0:24 1. 20
go C 0:36:3,35 .85 16
rm -f $O/skip_C
go C 0,6,12,18,24,30,35 .85 14
go D 1:28:2 1. 20
go B 0:64:2 .6667 16
go H 0:48:2 .6667 18
go X 1,2,3 .8 28
go A 0:96:2 .6667 16
go K 0:90:2 .8 32
go P 0:90:2 .6667 14
go E 0:90:2 .8 14
echo ALL DONE
