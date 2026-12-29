#!/bin/bash
# frames counted on this machine -> raw/ : link.sh shot
cd /home/claude/f; S=/home/claude/w/bh/claude-blend/out/re_causa/film/$1; mkdir -p raw/$1; n=0
for j in $S/*.json; do b=${j%.json}; k=$(basename $b); [ -f $b.exr -a -f ${b}_b.exr ] || continue; [ -f raw/$1/$k.exr -a ! -L raw/$1/$k.exr ] && continue; [ -L raw/$1/$k.exr ] || n=$((n+1)); for e in .exr _b.exr .json; do ln -sf $b$e raw/$1/$k$e; done; done; echo "$1: $n new, $(ls raw/$1/*.json | wc -l) in all"
