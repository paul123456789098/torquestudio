"""python3.13 t/look3.py W SPP out 'cx,cy,width' ...   the desk by day from above, both lights on"""
import sys,os
exec(compile(open('/home/claude/film/bl/desk.py').read(),'desk','exec')); exec(compile(open('/home/claude/film/bl/props.py').read(),'props','exec')); exec(compile(open('/home/claude/film/bl/%s.py'%os.environ.get('SCENE','docs')).read(),'docs','exec'))
W,S=int(sys.argv[1]),int(sys.argv[2]); sc=start(W,int(W*float(os.environ.get('AR','.5625'))),S); globals()[os.environ.get('FN','docs')]()
for i,q in enumerate(sys.argv[4:]): cx,cy,w=[float(v) for v in q.split(',')]; c=above(cx,cy,w); shoot('%s_%d.exr'%(sys.argv[3],i))
