#!/bin/bash
cd "$(dirname "$0")" && mkdir -p dist && npx esbuild src/lab.js --bundle --outfile=dist/lab.js --log-level=warning
