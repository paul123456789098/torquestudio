#!/bin/bash
# shots.sh <port> <tag> "<page>" "<positions>" [bars|1] : settled pictures in the iPhone frame
cd /home/claude/w/orch; LIMIT=${LIMIT:-110000} IOS=${5:-1} GL=${GL-1} FIRST=${FIRST:-7000} WAIT=${WAIT:-5000} timeout 115 node cap.js $1 "$3" ${W:-390} $2 "$4" 664 0
