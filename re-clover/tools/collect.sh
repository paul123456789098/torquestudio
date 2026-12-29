# staged frames -> the workshop's folder of finals
S=/mnt/user-data/uploads/claude-blend/out/re_clover/film; D=/home/claude/film/fin
for d in focus focush kfocus dolly cast kcast kdust melt nums knums wall wallc pano table value; do [ -d $S/$d ] && mkdir -p $D/$d && cp -u $S/$d/*.exr $D/$d/ 2>/dev/null; done; for d in focus focush kfocus dolly cast kcast kdust melt nums knums wall wallc pano table value; do [ -d $D/$d ] && echo "$d $(ls $D/$d | wc -l)"; done | tr '\n' ' '; echo
