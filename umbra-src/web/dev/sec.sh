#!/bin/bash
# sec.sh scene y1 y2 .. : one section (hash id after /) at several offsets, joined two in a row into out/sec.jpg ; D and N from env
s=${1%%/*}; e=${1##*/}; shift; cd /home/claude/umbra/web; npx esbuild dev/main.js --bundle --format=esm --outfile=dev/main.bundle.js --log-level=warning --loader:.json=json || exit 1
timeout 580 python3 dev/pg.py ../out/a "only=$s${Q:+&$Q}" --el=$e --d ${D:-1} --n ${N:-10} ${X} -- "$@" 2>&1 | grep -v agent | grep -vE "404|KHR"; L=""; for y in "$@"; do L="$L ../out/a_$y.jpg"; done; montage $L -tile ${T:-2}x -geometry ${G:-1000}x+4+4 -background '#444' ../out/sec.jpg
