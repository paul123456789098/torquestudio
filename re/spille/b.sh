#!/bin/bash
# b.sh name out.jpg "query" [w h dpr]: bundle src/name.js and shoot t_name.html
cd /home/claude/work/sp; n=$1; shift
npx esbuild src/$n.js --bundle --outfile=gen/$n.js --format=iife --log-level=error || exit 1
[ -f t_$n.html ] || sed "s/test_hero/$n/" t_hero.html > t_$n.html
python3 shot.py t_$n.html "$1" "shot=1&$2" ${3:-1512} ${4:-827} ${5:-1} 2>&1 | grep -v -E "agent-proxy|accounts.google|If a host|Allowed domains|Use the Read|404"
