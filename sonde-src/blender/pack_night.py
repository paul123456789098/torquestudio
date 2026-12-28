# EXR passes -> one atlas per rack state + one for the hall. sqrt-coded, three light groups in RGB (N night, W lamp, A alarm)
import sys,os,json,numpy as np,cv2
sys.path.insert(0,'/home/claude/work/bl'); from exr import *
SRC=sys.argv[1]; OUT='/home/claude/work/site/assets/'
def g(tag,v,k):
    p=f'{SRC}/{tag}_{v}_{k}.exr'
    if not os.path.exists(p): return None
    a=rgb(load(p),'Diffuse Indirect' if k=='moon' else 'Combined'); return a@np.array([.2126,.7152,.0722],np.float32)
def smooth(a,s):  # indirect light is soft: clean the last noise but keep contact edges
    b=cv2.bilateralFilter(a,0,float(np.percentile(a,95))*.22+1e-5,s); return cv2.bilateralFilter(b,0,float(np.percentile(a,95))*.10+1e-5,s*.7)
MX=json.load(open('/home/claude/work/bl/lmax.json')) if os.path.exists('/home/claude/work/bl/lmax.json') else {}
def view(tag,v,q=1):
    m=g(tag,v,'moon'); f=g(tag,v,'fill'); l=g(tag,v,'lamp'); a=g(tag,v,'alarm'); a=a if a is not None else np.zeros_like(m)
    im=np.stack([smooth(m,3)+f,smooth(l,3),smooth(a,3)],-1)
    if v=='right':  # the side window moved up after the bake: heal the panel where it used to be
        h,w=im.shape[:2]; k=np.zeros((h,w),np.uint8); cx,cy=(170+470)/1120*w,(1-(754.35+10)/925)*h; cv2.ellipse(k,(int(cx),int(cy)),(int(50/1120*w),int(66/925*h)),0,0,360,255,-1)
        for c_ in range(3):   # five rows of slots are gone too
            for r_ in range(6,12): x_=(308+(c_-1)*146+470)/1120*w; y_=(1-(118+r_*13.5+10)/925)*h; cv2.rectangle(k,(int(x_-65/1120*w),int(y_-6.2/925*h)),(int(x_+65/1120*w),int(y_+6.2/925*h)),255,-1)
        for c in range(3):
            q=im[...,c]; mx=float(q[k==0].max())+1e-9; e=(np.sqrt(np.clip(q/mx,0,1))*255).astype(np.uint8); r=cv2.inpaint(e,k,9,cv2.INPAINT_TELEA).astype(np.float32)/255; r=cv2.GaussianBlur(r,(0,0),6); q[k>0]=(r[k>0]**2)*mx
    return im
def enc(im,mx): return (np.sqrt(np.clip(im/mx,0,1))*255+.5).astype(np.uint8)
def atlas(items,W,H,name,mx,q):
    A=np.zeros((H,W,3),np.uint8); R={}
    for k,(im,x,y) in items.items():
        h,w=im.shape[:2]; A[y:y+h,x:x+w]=enc(im,mx); R[k]=[x/W,1-(y+h)/H,w/W,h/H]
    from PIL import Image; Image.fromarray(A).save(OUT+name+'.webp',**(dict(lossless=True,quality=90,method=6) if q>=100 else dict(quality=q,method=6))); print(name,W,H,os.path.getsize(OUT+name+'.webp')//1024,'KB'); return R
mx=np.array([.42,1.2,.30],np.float32); META={'max':mx.tolist()}
C={v:view('c',v) for v in('front','right','top')}
def side(V):
    x=0; it={}
    for k,im in V.items(): it[k]=(im,x,0); x+=im.shape[1]+4
    return it,x,max(i.shape[0] for i in V.values())
it,w,h=side(C); META['closed']=atlas(it,w,h,'lnight',mx,100); META['closedPx']=[w,h]
if os.path.exists(f'{SRC}/o_front_moon.exr'):
    O={v:view('o',v) for v in('front','right','top')}; O['topb']=view('ob','top'); it,w,h=side(O); META['out']=atlas(it,w,h,'lout',mx,94)
if os.path.exists(f'{SRC}/c_floorF_moon.exr'):
    F={'floorN':view('c','floorN'),'floorF':view('c','floorF'),'wallB':view('c','wallB'),'wallL':view('c','wallL'),'wallR':view('c','wallR')}
    y=0; it={'floorN':(F['floorN'],0,0)}; x=F['floorN'].shape[1]+4
    for k in('floorF','wallB','wallL','wallR'): it[k]=(F[k],x,y); y+=F[k].shape[0]+4
    W=x+max(F[k].shape[1] for k in('floorF','wallB','wallL','wallR')); H=max(y,F['floorN'].shape[0]); META['hall']=atlas(it,W,H,'lhall',mx,100)
json.dump(META,open('/home/claude/work/site/src/lnight.json','w')); print({k:(float(np.percentile(v[...,0],99.5)),float(np.percentile(v[...,1],99.9)),float(np.percentile(v[...,2],99.5))) for k,v in C.items()})
