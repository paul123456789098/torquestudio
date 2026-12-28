#!/bin/bash
# one archive with all scene code for the Mac
V=$1; mkdir -p /mnt/user-data/outputs/re_tx; rm -f /tmp/film_$V.zip; zip -q -j /tmp/film_$V.zip lib.py kit.py bowl.py anim.py balls.py seattext.py bc700.ttf num.png night.py race_c.webp turf.py soccer_c.webp soccer_nm.png soccer_r.png film_*.py simB.npz sky_*.exr "${@:2}"; cp /tmp/film_$V.zip /mnt/user-data/outputs/re_tx/film_$V.zip; ls -la /mnt/user-data/outputs/re_tx/film_$V.zip
