import sys
exec(compile(open('/home/claude/film/bl/cabinet.py').read(),'cabinet','exec'))
sc=start(960,540,24); k=Cabinet(); daylight(-34,.62); clear_letters(); area((30,-150,60),(0,0,-36),(160,160),150000,(.66,.83,1.),'sky'); area((-140,-60,0),(0,0,-36),(60,170),40000,(.85,.93,1.)); c=cam((0,-112,60),(0,0,60),100,4.,(0,-8,60))
for u in [float(q) for q in sys.argv[2:]]: k.pose(u,c); shoot('%s_%d.exr'%(sys.argv[1],round(u*56)))
