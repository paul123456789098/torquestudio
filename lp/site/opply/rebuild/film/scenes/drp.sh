#!/bin/bash
# upright drafts, small
cd /home/claude/work/film
S=$(python3 -c "import json;d=json.load(open('sel_p.json'));print(d['v'])"); U=$(python3 -c "import json;print(json.load(open('sel_p.json'))['u'])"); L=$(python3 -c "import json;print(json.load(open('sel_p.json'))['l'])"); F=$(python3 -c "import json;print(json.load(open('sel_p.json'))['f'])")
nice -n 10 ./rs.sh up.py sh 360 6 .5 "[0,3,6,9,12]+list(range(21,53,2))" pshv >> out/drp.log
nice -n 10 ./rs.sh up.py b 360 6 .5 "$S" pbv >> out/drp.log
nice -n 10 ./rs.sh up.py ln 360 6 .5 "$L+list(range(47,60,2))" plnv >> out/drp.log
nice -n 10 ./rs.sh up.py sun 360 8 .5 "$U" psuv >> out/drp.log
nice -n 10 ./rs.sh up.py ai 360 8 .5 "list(range(100,116))+list(range(0,18,2))" paiv >> out/drp.log
nice -n 10 ./rs.sh up.py rc 360 8 .5 "list(range(20))" prcv >> out/drp.log
nice -n 10 ./rs.sh up.py zm 720 8 .5 "list(range(5))" pzmv >> out/drp.log
nice -n 10 ./rs.sh up.py sh 360 8 .5 "$F" pfiv fin >> out/drp.log
echo PDONE >> out/drafts.log
