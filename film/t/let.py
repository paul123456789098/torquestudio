import sys
B='/home/claude/film/bl'; FILM_BL=B
exec(compile(open(B+'/cabinet.py').read(),'cabinet','exec')); sc=start(960,540,int(sys.argv[2])); sc.cycles.adaptive_threshold=.03; C=Cabinet(); daylight(-34,.62); clear_letters(*[float(v) for v in sys.argv[3:6]]); area((30,-150,60),(0,0,-36),(160,160),150000,(.66,.83,1.),'sky'); area((-140,-60,0),(0,0,-36),(60,170),40000,(.85,.93,1.)); c=cam((0,-112,60),(0,0,60),100,4.,(0,-8,60)); C.pose(41/56.,c); shoot('/tmp/n/d/let_%s.exr'%sys.argv[1])
