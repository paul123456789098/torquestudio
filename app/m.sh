#!/bin/bash
cd /home/claude/work/app && node build.mjs ${3} >/dev/null && timeout 295 node mshot.mjs /home/claude/work/shots/$1 "$2" 2>&1 | grep -v -E "agent-proxy|accounts.google|If a host|Allowed domains|Use the Read"
