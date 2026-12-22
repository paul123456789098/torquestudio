#!/bin/bash
# runniche.sh <page> <tag> <profile> <port> [capsule list]
for i in $(seq 1 100); do [ "$(memfree)" -ge 2000 ] && break; sleep 5; done; echo "free $(memfree) MB at $(date +%H:%M:%S)"
node /home/claude/w/orch/serve.js /home/claude/w/all $4 >/dev/null 2>&1 & S=$!; sleep 1; cd /home/claude/w/orch; timeout 580 node nichechk.js http://127.0.0.1:$4 $1 $2 $3 $5 2>&1 | grep -v 'agent-proxy\|cal.com\|llowed\|README\|If a host\|accounts.google'; kill $S
