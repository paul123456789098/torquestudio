#!/bin/bash
# the still plates one after another, quietly
cd /home/claude/work/film
for p in "$@"; do while pgrep -f "film_f.py -- out=/home/claude/work/film/full" >/dev/null; do sleep 3; done; nice -n 19 python3 film_$p.py -- out=/home/claude/work/film/full/$p > full/$p.log 2>&1; done
