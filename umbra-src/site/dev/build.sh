#!/bin/bash
cd /home/claude/umbra/site; ../web/node_modules/.bin/esbuild dev/main.js --bundle --format=esm --target=es2022 --outfile=dev/main.bundle.js --log-level=warning --alias:lenis=../web/node_modules/lenis
python3 - <<'P'
s=open('/home/claude/umbra/site/src/index.html').read(); s=s.replace('<!--STYLE-->','<link rel="stylesheet" href="/site/src/style.css">').replace('<!--SCRIPT-->','<script type="module" src="/site/dev/main.bundle.js"></script>'); open('/home/claude/umbra/site/dev/index.html','w').write(s)
P
