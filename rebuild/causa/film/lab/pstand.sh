#!/bin/bash
# stand-ins for the tall film from the quick looks
cd /home/claude/f; Q=/home/claude/w/bh/claude-blend/out/re_causa/film; mkdir -p site/data_pt
for p in hero:q_hero fall:q_fall avenue:q_ave domino:q_dom bowl:q_bowl3 sun:q_sun gates:q_gates sand:q_sand2 dusk:q_dusk final:q_final; do n=${p%%:*}; q=${p##*:}; [ -n "$1" ] && [ "$1" != "$n" ] && continue
 mkdir -p rawq/pt_$n; for f in $Q/$q/0*.exr $Q/$q/0*.json; do ln -sf $f rawq/pt_$n/; done
 rm -rf lab/pt_$n; SZ=896x1792 python3 lab.py rawq/pt_$n/ pt_$n | tail -1; RAW=rawq/ python3 track.py pt_$n | tail -1; SZ=896x1792 python3 enc.py pt_$n 30 fast 4 | tail -1; for e in ivf trk json; do cp enc/pt_$n.$e site/data_pt/$n.$e; done; done
