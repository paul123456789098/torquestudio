#!/bin/bash
# strip.sh name size cols height state... : frames of the scroll on one sheet
N=$1; SZ=$2; C=$3; H=$4; shift 4; cd /home/claude/work/film; rm -f /tmp/v/$N*; timeout 580 python3 shot.py /tmp/v/$N $SZ "$@" 2>&1 | grep -v "404\|proxy\|accounts\|Allowed\|If a host\|Use the Read" | grep -v "err=0"; python3 /tmp/strip.py /tmp/v/S_$N.jpg $H $C $(ls /tmp/v/$N[0-9]*.jpg | sort -V)
