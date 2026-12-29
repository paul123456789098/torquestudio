#!/bin/bash
cd /home/claude/vera && npx esbuild src/lab/${1:-hero}.js --bundle --format=esm --outfile=build/lab.js --log-level=error
