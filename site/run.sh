#!/bin/bash
# build and look, without the network chatter
cd /home/claude/work/site; node build.mjs --raw >/dev/null || exit 1; timeout ${T:-400} node shot.mjs "$@" 2>&1 | grep -v "agent-proxy\|accounts.google\|If a host\|Allowed domains\|Use the Read\|404"
