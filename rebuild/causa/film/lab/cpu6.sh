#!/bin/bash
# frames counted here, one after another, from cpu_todo.txt: "script name frame spp thr". Stands still while /tmp/hold is there
export HOME=/home/claude/w/bh; cd /home/claude/f; P=../w/bvenv/bin/python
while true; do
  L=""; while read -r sc nm k spp thr; do n=$(printf %04d $k); O=$HOME/claude-blend/out/re_causa/film/$nm; [ -f $O/$n.exr -a -f $O/${n}_b.exr ] && continue; [ -f raw/$nm/$n.exr ] && continue; [ -f r/no_${nm}_$k ] && continue; L="$sc $nm $k $spp $thr"; break; done < cpu_todo.txt
  [ -z "$L" ] && { sleep 20; continue; }; read -r sc nm k spp thr <<< "$L"; n=$(printf %04d $k); O=$HOME/claude-blend/out/re_causa/film/$nm; mkdir -p $O
  while [ -f /tmp/hold ]; do sleep 2; done
  if [ ! -f $O/$n.exr ]; then t=$(date +%s); nice -n 10 $P run.py $sc "dict(name='$nm',frames=[$k],spp=$spp,thr=$thr,gpu=False,nomirror=1,budget=1e9)" > r/cpu_${nm}_$k.log 2>&1; [ ! -f $O/$n.exr -a -f $O/_tmp.exr ] && [ $(stat -c %Y $O/_tmp.exr) -gt $t ] && $P slim1.py $O/_tmp.exr $O/$n.exr >> r/cpu_slim.log 2>&1; fi
  while [ -f /tmp/hold ]; do sleep 2; done
  [ -f $O/$n.exr -a ! -f $O/${n}_b.exr ] && nice -n 10 $P run.py $sc "dict(name='$nm',frames=[$k],gpu=False,onlymirror=1)" >> r/cpu_${nm}_$k.log 2>&1
  [ -f $O/$n.exr ] || touch r/no_${nm}_$k
done
