#!/bin/bash
# one picture, one process; the file is made smaller and the mirror taken by processes of their own: more does not fit into the memory here
export HOME=/home/claude/w/bh; cd /home/claude/f; O=$HOME/claude-blend/out/re_causa/film/bowl; P=../w/bvenv/bin/python
while pgrep -f "run.py s_bowl.py" >/dev/null; do sleep 2; done
[ -f $O/0035.exr ] || $P slim1.py $O/_tmp.exr $O/0035.exr > r/cpu_slim.log 2>&1
for pass in 1 2; do for k in 32 35 17 24 14 12 20 26 22 18 25 27 29 15 31 33 10 36 6 2 7 5 3 1; do n=$(printf %04d $k); [ -f raw/bowl/$n.exr ] && continue
if [ ! -f $O/$n.exr ]; then t=$(date +%s); nice -n 10 $P run.py s_bowl.py "dict(name='bowl',frames=[$k],spp=38,thr=.03,gpu=False,nomirror=1,budget=1e9)" > r/cpu_b_$k.log 2>&1; [ ! -f $O/$n.exr -a $(stat -c %Y $O/_tmp.exr) -gt $t ] && $P slim1.py $O/_tmp.exr $O/$n.exr >> r/cpu_slim.log 2>&1; fi
[ -f $O/$n.exr -a ! -f $O/${n}_b.exr ] && nice -n 10 $P run.py s_bowl.py "dict(name='bowl',frames=[$k],gpu=False,onlymirror=1)" >> r/cpu_b_$k.log 2>&1
done; done
