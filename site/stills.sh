#!/bin/bash
# one still for every shot: what stands there until the film itself has arrived.  stills.sh name=place ...   (place in screens from the top)
cd /home/claude/work/site; node build.mjs --raw >/dev/null || exit 1; L=(); N=(); for a in "$@"; do N+=("${a%%=*}"); L+=("${a#*=}"); done
CLEAN=1 SH=/tmp/ps_ timeout 1500 node look.mjs /tmp/ps.jpg 1512 827 1 4 "${L[@]}" 2>&1 | grep '"ok"' | cut -c1-120
i=0; for n in "${N[@]}"; do python3 - "$n" "$i" <<'P'
import sys,cv2; n,i=sys.argv[1:]; a=cv2.imread(f'/tmp/ps_{i}.jpg'); a=a[58:827 if n!='p_o' else 266]; a=cv2.resize(a,(1280,int(round(1280*a.shape[0]/a.shape[1]))),interpolation=cv2.INTER_AREA); cv2.imwrite(f'a/{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,70]); import os; print(n,os.path.getsize(f'a/{n}.webp')//1000,'KB')
P
i=$((i+1)); done
