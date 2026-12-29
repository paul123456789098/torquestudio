#!/bin/bash
# w.sh out "shots..." : run and wait
cd /home/claude/work/film/site3; ./run.sh "$@"; for i in $(seq 1 580); do [ -f /tmp/s/done ] && break; sleep 1; done; grep -v "GL Driver" /tmp/s/log | tail -14
