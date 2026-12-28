#!/bin/bash
cd /home/claude/work && python3 mkdev.py; cd build && NODE_PATH=/home/claude/work/build/node_modules npx esbuild ../src/${1:-main}.js --bundle --format=iife --target=chrome120 --outfile=../dev/${2:-app.js} --log-level=warning --alias:three=/home/claude/work/build/node_modules/three
