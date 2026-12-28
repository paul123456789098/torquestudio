#!/bin/bash
# working folder -> this branch
W=${OBS:-/home/claude/work}; D=$(cd "$(dirname "$0")" && pwd)
cp $W/site/page.html $W/site/style.css $W/site/shoot.py $W/site/openfile.py $D/site/ && cp $W/site/src/*.js $D/site/src/ && rm -f $D/site/src/proto.js
cp $W/geo/*.py $D/geo/ && cp $W/build/*.mjs $W/build/package.json $D/build/ && cp $W/*.py $D/tools/ && cp $W/fonts/*.woff2 $D/fonts/
cp $W/media/{hero.mp4,face.h264,twin.h264,eyes.webp,still.webp,xman.webp} $D/media/ && cp $W/assets/* $D/assets/ && rm -f $D/assets/models.bin
