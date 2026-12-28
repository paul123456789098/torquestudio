#!/bin/bash
cd /home/claude/work && python3 - <<'P'
N='../build/node_modules/@fontsource/'; ff=[('Dela',400,'dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2')]+[('Poppins',w,f'poppins/files/poppins-latin-{w}-normal.woff2') for w in (500,600,700,800)]
css=''.join(f"@font-face{{font-family:{a};font-weight:{w};font-display:block;src:url({N}{p}) format('woff2')}}" for a,w,p in ff)+f"@font-face{{font-family:Inter;font-weight:100 900;src:url({N}../@fontsource-variable/inter/files/inter-latin-wght-normal.woff2) format('woff2')}}"
h=open('src2/page.html').read().replace('src="@','src="../photos/')
open('dev2/index.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Opply | The agentic operating system for CPG brands</title><style>'+css+open('src2/style.css').read()+'</style></head><body>'+h+'<script src="app.js"></script></body></html>')
P
cd build && NODE_PATH=/home/claude/work/build/node_modules npx esbuild ../src2/main.js --alias:numbers=../src2/numbers_all.js --bundle --format=iife --target=chrome120 --outfile=../dev2/app.js --log-level=warning
