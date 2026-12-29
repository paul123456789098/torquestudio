#!/bin/bash
# run.sh "<shot args>" -> waits up to 110 s, prints progress
cd /home/claude/work/film/site3; rm -f /tmp/s/done; (node shot.mjs "$@" > /tmp/s/log 2>&1; touch /tmp/s/done) &
