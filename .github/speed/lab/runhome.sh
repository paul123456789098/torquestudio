#!/bin/bash
# runhome.sh <folder> <tag> <profile> <port> : waits for free memory, then runs my check
for i in $(seq 1 120); do [ "$(memfree)" -ge 2300 ] && break; sleep 5; done; echo "free $(memfree) MB at $(date +%H:%M:%S)"
node /home/claude/w/orch/serve.js $1 $4 >/dev/null 2>&1 & S=$!; sleep 1; cd /home/claude/w/orch; timeout 580 node homechk.js http://127.0.0.1:$4 $2 $3 2>&1 | grep -v 'agent-proxy\|cal.com\|llowed\|README\|If a host'; kill $S
