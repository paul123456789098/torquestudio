#!/bin/bash
# light build for looking at the page on a real GPU: markup and code from this commit, meshes from bin/
cd /home/claude/web && node build.mjs /home/claude/re-spiko/test/index.html body.html --split && cp dev.mjs build.mjs pack.mjs shot.py page.py push.sh /home/claude/re-spiko/tools/ 2>/dev/null
cd /home/claude/re-spiko && git add -A && git -c user.name="Torque Studio" -c user.email="hello@torquestudio.es" commit -qm "${1:-wip}" ; git push -q origin HEAD:re/spiko 2>&1 | tail -1; git rev-parse HEAD
