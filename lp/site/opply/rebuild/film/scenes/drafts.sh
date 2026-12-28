#!/bin/bash
cd /home/claude/work/film
./rs.sh rc.py 480 6 .5 "[19,0,10]+list(range(20))" rcv one
./rs.sh ai.py 480 8 .5 "[0,9]+list(range(18))" aiv one
./rs.sh zm.py 960 10 .6 "[0,1,2,3,4]" zmv
./rs.sh sun.py 480 7 .5 "[36,20,4]+list(range(0,53,2))+list(range(1,53,2))" suv one
./rs.sh ln.py 440 6 .5 "[16,46]+list(range(0,61,2))+list(range(1,61,2))" lnv one
./rs.sh sh.py 440 6 .5 "[85,68]+list(range(60,86,2))+list(range(61,86,2))" fiv fin one
echo ALLDONE
