# proofs that came from the Mac, developed on one sheet. dev.py out.jpg cols w name/key[:E] ...
import sys,os,cv2,numpy as np; sys.path.insert(0,'/home/claude/og/film/lab'); import exr; from look import *
B='/mnt/user-data/uploads/claude-blend/out/re_obragris/film3/'; out,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[]
for a in sys.argv[4:]:
    p,*E=a.split(':'); e=exr.read(B+p+'.exr'); q=np.nan_to_num(exr.rgb(e,'Combined')); E=float(E[0]) if E else auto(q); g=grade(q,E); g=(np.clip(g,0,1)[...,::-1]*255+.5).astype(np.uint8); g=cv2.resize(g,(w,round(w*g.shape[0]/g.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(g,'%s E%.2f'%(p,E),(8,g.shape[0]-10),0,.5,(255,255,255),2); cv2.putText(g,'%s E%.2f'%(p,E),(8,g.shape[0]-10),0,.5,(0,0,0),1); T.append(g)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,90])
