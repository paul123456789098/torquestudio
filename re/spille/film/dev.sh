#!/bin/bash
# rebuild the bundle for the dev page
cd /home/claude/work/film && python3 mk.py >/dev/null && ../sp/node_modules/.bin/esbuild src/app.js --bundle --format=iife --outfile=gen/app.js --log-level=warning
