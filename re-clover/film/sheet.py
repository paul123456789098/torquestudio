# contact sheet in one run: python3.13 sheet.py script W H SPP "common args" ex co cols "over1" "over2" ...
import sys,os,time
S,W,H,SPP,C,EX,CO,COL=sys.argv[1:9]; O=[dict(x.split('=') for x in o.split()) for o in sys.argv[9:]]; F=[(f'/tmp/sh{i}.exr',o) for i,o in enumerate(O)]
for f,_ in F:
    if os.path.exists(f): os.remove(f)
sys.argv=[S,W,H,SPP,F[0][0]]+C.split(); t=time.time(); exec(compile(open('/home/claude/film/'+S).read(),S,'exec'),{'__name__':'run','FRAMES':F,'DEADLINE':9e18}); print('ALL',round(time.time()-t))
sys.path.insert(0,'/home/claude/film'); from grade import *
wb=tuple(float(x) for x in os.environ.get('WB','1,1,1').split(',')); o=[np.float32(grain(grade(rexr(f),ex=float(EX),co=float(CO),wb=wb,sat=float(os.environ.get('SAT','1.1'))),.008,size=.6)) for f,_ in F]; c=int(COL)
while len(o)%c: o.append(o[0]*0)
cv2.imwrite('/tmp/v.jpg',(cv2.vconcat([cv2.hconcat(o[i:i+c]) for i in range(0,len(o),c)])[...,::-1]*255).astype(np.uint8),[1,93])
