# one status lamp of the hall hangs exactly where the words are read: painted out of the belt frames. python3 unlamp.py
import sys,json,os,glob; sys.path.insert(0,'/home/claude/work/film'); sys.path.insert(0,'/home/claude/work/bl')
import numpy as np, OpenEXR
from look import load
PORT='p' in sys.argv; D=json.load(open('/home/claude/work/film/lamps'+('_p' if PORT else '')+'.json')); S='/home/claude/work/film/mac/'+('pln/' if PORT else 'ln2/'); T='/home/claude/work/film/mac/'+('pln3/' if PORT else 'ln3/'); os.makedirs(T,exist_ok=True); LAMP=52
def at(f): return next((x for x in D[str(f)] if x[0]==LAMP),None)
for p in sorted(glob.glob(S+'*.exr')):
    b=os.path.basename(p); n=int(b[:4]); f=(n-5000)/2 if n>=5000 else n
    if f<29.4: continue
    key=str(int(f)) if f==int(f) else str(f); k=at('50') if f>46 else at(key)
    if not k: print('no',f); continue
    a=load(p); H,W=a.shape[:2]; cx,cy,R=k[1]*W,k[2]*H,(k[3]*.1+k[4])*W*1.08; y0,y1,x0,x1=max(0,int(cy-R)-2),min(H,int(cy+R)+3),max(0,int(cx-R)-2),min(W,int(cx+R)+3)
    yy,xx=np.mgrid[y0:y1,x0:x1]; r=np.hypot(xx-cx,yy-cy); s=[]; c=[]
    for q in (1.06,1.14,1.22):
        for t in np.linspace(0,2*np.pi,96,endpoint=False):
            X,Y=cx+np.cos(t)*R*q,cy+np.sin(t)*R*q
            if 2<=X<W-2 and 2<=Y<H-2: s.append((X,Y)); c.append(a[int(Y)-1:int(Y)+2,int(X)-1:int(X)+2].mean((0,1)))
    s,c=np.array(s),np.array(c); d=np.hypot(xx[...,None]-s[:,0],yy[...,None]-s[:,1])+1; w=d**-3.; fill=(w@c)/w.sum(-1,keepdims=True); m=np.clip((R-r)/(R*.05),0,1)[...,None]; m=m*m*(3-2*m); o=a.copy(); o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-m)+fill*m
    OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':OpenEXR.Channel(o.astype(np.float16))}).write(T+b)
print('done',len(os.listdir(T)))
