cd /home/claude/work/film
python3 film_e.py -- f=0:73:8 W=640 H=350 spp=12 out=/home/claude/work/film/dev/E > dev/e.log 2>&1
python3 film_d.py -- f=0,8,16,24,36,44,56,68,84,92,100,108,116,124,132,136 W=640 H=350 spp=12 out=/home/claude/work/film/dev/D > dev/d.log 2>&1
python3 film_c.py -- f=0:36:1 W=640 H=350 spp=8 out=/home/claude/work/film/dev/C > dev/c.log 2>&1
