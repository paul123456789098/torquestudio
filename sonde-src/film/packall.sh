#!/bin/bash
cd /home/claude/work/film
for k in tray morn wall1 wall2 cart price1 price0 desk final h4 o4 h1 h2 h3 zero fix board; do nice -n 5 python3 pack.py $k 2>&1 | tail -2; done; echo PACKED
