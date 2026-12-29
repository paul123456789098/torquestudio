# the pour again: the stand behind the balls is filmed apart, without a single ball, and the balls that stay are put before it from the film itself. nothing is mended, so nothing flickers
# python3 fewer3.py [frames] : works out quiet/B2_*.npz once more
import sys,os,time,numpy as np,cv2; from multiprocessing import Pool
from fewer2 import *
K2='/home/claude/work/film/cpu/k2/'
_E={}
def empty(g):
    # the place without balls at a frame of its own: full size where it was shot so, or else the half size one, doubled
    if g in _E: return _E[g]
    if len(_E)>3: _E.pop(next(iter(_E)))
    p=K2+f'K_{g:04d}.exr'
    if ok(p): x,m=F.load(p); d=np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f'); fine=True
    else:
        x,m=F.load(next(q for q in (V+f'K_{g:04d}.exr',V+f'Kt_{g:04d}.exr') if ok(q))); l=np.log(np.maximum(x,0)+.004).astype('f'); L=cv2.resize(l,(W,H),interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(L,(0,0),1.3); L=L+(L-b)*.55; lo=cv2.erode(cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR),np.ones((3,3),'u1')); hi=cv2.dilate(cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR),np.ones((3,3),'u1')); x=np.maximum(np.exp(np.clip(L,lo,hi))-.004,0); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST); d=np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f'); fine=False
    _E[g]=(x.astype('f'),d,fine); return _E[g]
KG=[g for g in range(232,449,4) if ok(K2+f'K_{g:04d}.exr') or ok(V+f'K_{g:04d}.exr') or ok(V+f'Kt_{g:04d}.exr')]
def bare(f):
    # the empty place as this frame's camera sees it: every line of sight is followed to the surface a neighbour has shot
    cam=CAM[f]; C=np.array(cam[:3],'f'); D=rays(cam,W,H).reshape(-1,3); n=len(D); best=np.full(n,1e9,'f'); col=np.zeros((n,3),'f'); near=sorted(KG,key=lambda g:abs(g-f))[:3]
    if near[0]==f: x,d,_=empty(f); return x.copy(),d.copy(),0.
    for g in near:
        todo=np.where(best>1e8)[0]
        if len(todo)==0: break
        x,d,_=empty(g); z=np.zeros(d.shape,'f'); b=np.full(len(todo),1e9,'f'); u,v,_e=to_px(C+D[todo]*60,CAM[g],W,H); i0=px_remap(d,u,v,cv2.INTER_NEAREST,FAR)
        for init in (np.maximum(i0,.6),np.full(len(todo),FAR,'f'),np.maximum(i0*.55,.6)):
            r,k=land_on(C,D[todo],init.astype('f'),(CAM[g],d,z),W,H,FAR); b=np.where(k&(r<b),r,b)
        hit=b<1e8; i=todo[hit]; best[i]=b[hit]; sk=b[hit]>FAR*.97; P=C+D[i]*np.where(sk,900.,b[hit])[:,None]; u,v,_e=to_px(P,CAM[g],W,H); c=px_remap(x,u,v,cv2.INTER_CUBIC,0.); l=px_remap(x,u,v,cv2.INTER_LINEAR,0.); col[i]=np.clip(c,l*.6,l*1.5+.002)
    lost=(best>1e8).reshape(H,W); col=col.reshape(H,W,3); best=best.reshape(H,W)
    if lost.any():
        # a sliver nobody saw: carried over from what lies behind it
        from bare import fill
        q=np.where(lost,0,1/np.sqrt(np.maximum(best,.3))).astype('f'); best=np.where(lost,np.minimum(1/np.maximum(fill(q,~lost)**2,1e-6),FAR),best); col=np.stack([np.where(lost,fill(np.where(lost,0,col[...,j]).astype('f'),~lost),col[...,j]) for j in range(3)],-1)
    return col.astype('f'),best.astype('f'),float(lost.mean())
def one(f):
    cv2.setNumThreads(1); x,m=F.load(src(f)); D0=np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f'); col,dn,lost=bare(f); d=rays(CAM[f],W,H); sky=dn>FAR*.97
    # one sky for the whole reel
    s=sky_dir(d.astype('f8')).astype('f')*.58; a=cv2.GaussianBlur(sky.astype('f'),(0,0),.8)[...,None]*sky[...,None]; col=col*(1-a)+s*a
    t=top(f)==1; k=t.astype('f'); b=cv2.GaussianBlur(k,(0,0),1.6); out_=cv2.GaussianBlur(x*k[...,None],(0,0),1.6)/np.maximum(b,1e-3)[...,None]; ball=np.where(t[...,None],x,out_); a=np.clip(cv2.GaussianBlur(k,(0,0),.7),0,1); a=np.where(t,np.maximum(a,.75),a)[...,None]; y=col*(1-a)+ball*a
    np.savez(Q+f'B2_{f:04d}.npz',x=np.minimum(y,6e4).astype('f2'),b=np.clip((dn-NEAR)/(FAR-NEAR),0,1).astype('f'),m=np.clip((np.where(t,D0,dn)-NEAR)/(FAR-NEAR),0,1).astype('f')); return f,round(float(k.mean()),3),round(lost,5)
if __name__=='__main__':
    t0=time.time(); L=[f for f in FR if F0<=f<=F0+M_-1 and 232<=f<448]; L=[int(q) for q in sys.argv[1:]] or L; print(len(L),'frames, empty ones at',KG,'full size',[g for g in KG if ok(K2+f'K_{g:04d}.exr')],flush=True)
    with Pool(2) as p:
        for i,r in enumerate(p.imap(one,L)): print(*r,round(time.time()-t0),'s',flush=True) if i%6==0 else None
    print('done',round(time.time()-t0),'s')
