import sys,os,builtins
exec(compile(open('/home/claude/film/bl/desk.py').read(),'desk','exec')); exec(compile(open('/home/claude/film/bl/docs.py').read(),'docs','exec'))
W,S=int(sys.argv[1]),int(sys.argv[2]); sc=start(W,W*9//16,S); docs(); 
if os.environ.get('CROP'): x0,x1,y0,y1=[float(q) for q in os.environ['CROP'].split(',')]; r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
for k in ([int(q) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else range(4)): c=tile(k); shoot('/home/claude/film/frames/docs_%d.exr'%k)
