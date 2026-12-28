#!/bin/bash
# look.sh tag '{json}' "develop args": render and develop at review size
cd /home/claude/work/film; T=$1; python3.13 run.py "$2" > /tmp/$T.log 2>&1 || { grep -v Deprec /tmp/$T.log | tail -6 | cut -c1-240; exit 1; }; grep SHOT /tmp/$T.log
