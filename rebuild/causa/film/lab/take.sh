#!/bin/bash
# frames that have come from the Mac: unpack, develop, track, encode, put into the page. take.sh box.tar [crf]
cd /home/claude/f; T=$1; CRF=${2:-28}; mkdir -p in; N=$(tar tf $T | cut -d/ -f1 | sort -u); tar xf $T -C raw --overwrite; echo "came: $(tar tf $T | grep -c '[0-9].exr$')"
for n in $N; do [ -d raw/$n ] || continue; ./cook.sh $n $CRF; done
