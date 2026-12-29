#!/bin/bash
# mv.sh name name ... : one after another, each in its own process
cd /home/claude/work/film; export OPDIR=/home/claude/work/bl OPTEX=/home/claude/work/bl/tex
for n in "$@"; do python3.13 motion.py $n 2>&1 | grep -aE --line-buffered "^>>|Error|error|line [0-9]" >> out/mv.log; done; echo "MVDONE $*" >> out/drafts.log
