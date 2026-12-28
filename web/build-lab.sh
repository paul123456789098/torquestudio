#!/bin/bash
cd /home/claude/re-lucky/web && mkdir -p dist && npx esbuild src/lab.js --bundle --outfile=dist/lab.js --log-level=warning
