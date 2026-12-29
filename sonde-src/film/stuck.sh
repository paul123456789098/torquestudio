#!/bin/bash
cd /home/claude/work/film
for q in "w4o 1.0" "w4c 0.0"; do set -- $q
python3.13 run.py "{\"file\":\"stuck.py\",\"TAG\":\"$1\",\"W\":2880,\"H\":1560,\"S\":96,\"SLIDE\":$2,\"PLATE\":1,\"SH\":{\"thr\":0.01},\"NIGHT\":{\"moon\":8,\"sky\":300,\"lamp\":1.5},\"CROP\":[0.0,0.54,0.0,0.70]}" > /tmp/$1.log 2>&1
done
touch /tmp/stuck.done
