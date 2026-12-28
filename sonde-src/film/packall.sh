#!/bin/bash
cd /home/claude/work/film
for k in ${@:-h0 h1 h2 h3 h4 o4 zero fix tray morn board wall1 wall2 cart price1 price0 desk final}; do CRF=${CRF:-12} nice -n 3 python3 pack.py $k 2>&1 | tail -2 | tr '\n' ' '; echo; done; echo PACKED
