# any set, any key, any size: python3.13 t/one.py "<build code>" out W S  [CROP=x0,x1,y0,y1]
import sys,os,builtins
W,S=int(sys.argv[3]),int(sys.argv[4]); exec(compile(open('/home/claude/film/bl/%s.py'%os.environ.get('SET','desk')).read(),'set','exec')); sc=start(W,W*9//16,S)
if os.environ.get('CROP'): x0,x1,y0,y1=[float(q) for q in os.environ['CROP'].split(',')]; r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
OUT_=sys.argv[2]; exec(sys.argv[1])
