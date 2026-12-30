#!/bin/bash
# finished frames that have come from the Mac go to final3, each with the camera it was taken with
U=/mnt/user-data/uploads/claude-blend/out/re_obragris/film3; F=/home/claude/og/film/final3; mkdir -p $F; for t in $U/cams*.tar; do [ -e $t ] && tar -xf $t -C $F --no-same-owner --overwrite; done
cd $U; for f in $(find . -name '*.exr' | grep -vE '/(p[0-9]|proof|bake)'); do d=$F/$(dirname $f); mkdir -p $d; cp -u $f $d/; b=${f%.exr}; [ -e $F/$b.npy ] || cp /home/claude/og/film/cams3/$b.npy /home/claude/og/film/cams3/$b.json $d/ 2>/dev/null; done; for d in $F/*/; do echo "$(basename $d) $(ls $d | grep -c exr)"; done | tr '\n' ' '
