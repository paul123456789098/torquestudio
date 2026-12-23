#!/bin/bash
# sel.sh <port> <tag> <page> "<selector>" <px into it> [bars|1]
cd /home/claude/w/orch; LIMIT=${LIMIT:-112000} IOS=${6:-1} GL=${GL-1} FIRST=${FIRST:-5000} WAIT=${WAIT:-6000} timeout 116 node cap.js $1 "$3" ${W:-390} $2 "$4" 664 -$5
