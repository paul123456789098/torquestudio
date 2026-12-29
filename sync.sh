#!/bin/bash
# working folder -> this branch
W=${OBS:-/home/claude/work}; D=$(cd "$(dirname "$0")" && pwd); mkdir -p $D/film/tex $D/tools
rm -f $D/site/src/*.js $D/assets/* $D/media/*.h264
mkdir -p $D/site/paths $D/probe
cp $W/site/{page.html,style.css,cs.py,mid.py,seq.py,pass.py,walk.py,seams.py,dead.py,dead_show.py,check.py,openfile.py,real.py} $D/site/ && cp $W/site/src/*.js $D/site/src/ && cp $W/paths/*.json $D/site/paths/ && cp $W/probe/{build.py,probe4.js} $D/probe/
cp $W/geo/*.py $D/geo/ && cp $W/build/*.mjs $W/build/package.json $D/build/ && cp $W/*.py $D/tools/ && cp $W/fonts/*.woff2 $D/fonts/
rm -f $D/media/hero.mp4 $D/media/xman.webp; cp $W/media/{eyes.webp,still.webp,face_still.webp,twin_still.webp} $D/media/
mkdir -p $D/tools/hero && cp $W/hero2/{seq,rife,cutout,make,pack}.py $D/tools/hero/
# the shots: scenes, frame plan, encoder. the frames themselves and the simulated paths are made by them (drop_build.py, strips.c)
cp $W/film/*.py $W/film/*.c $W/film/*.json $W/film/*.ttf $W/film/pose.npz $D/film/ && cp $W/film/tex/* $D/film/tex/
cd $W/assets && cp s_*.webp bar*.webp crowd.json crowd.webp hood*.webp wear.webp end*.webp hall0.webp p_*.webp r_*.bin t_*.bin xray.json xray.bin.z $D/assets/
