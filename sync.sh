#!/bin/bash
# working folder -> this branch
W=${OBS:-/home/claude/work}; D=$(cd "$(dirname "$0")" && pwd); mkdir -p $D/film/tex $D/tools
rm -f $D/site/src/*.js $D/assets/* $D/media/*.h264
cp $W/site/{page.html,style.css,cs.py,mid.py,seq.py,pass.py,check.py,openfile.py,real.py} $D/site/ && cp $W/site/src/*.js $D/site/src/
cp $W/geo/*.py $D/geo/ && cp $W/build/*.mjs $W/build/package.json $D/build/ && cp $W/*.py $D/tools/ && cp $W/fonts/*.woff2 $D/fonts/
cp $W/media/{hero.mp4,eyes.webp,still.webp,xman.webp,face_still.webp,twin_still.webp} $D/media/
# the shots: scenes, frame plan, encoder. the frames themselves and the simulated paths are made by them (drop_build.py, strips.c)
cp $W/film/*.py $W/film/*.c $W/film/*.json $W/film/*.ttf $W/film/pose.npz $D/film/ && cp $W/film/tex/* $D/film/tex/
cd $W/assets && cp s_*.webp bar*.webp crowd.json crowd.webp crowdm.webp end*.webp hall0.webp p_*.webp r_*.bin t_*.bin xray.json xray.bin.z $D/assets/
