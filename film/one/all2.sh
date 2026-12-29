#!/bin/bash
cd /home/claude/work/one; export V=v3 QM=0
e(){ nice -n 15 ./enc.sh $1 $2 $3 $4 $5; }
e B2 p 2048:1120:0:0 36 4
e D p 2048:1120:0:0 26 4
e E p 2048:1120:0:0 27 4
e A p 2560:1400:0:0 32 4
e C p 2048:1120:0:0 31 4
e K p 1024:560:0:0 35 4
e B2 m 2048:560:0:1128 30 5
echo SECOND
