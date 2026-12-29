# the climb: where a ball was taken out, the place behind it is shown as it was shot without a single ball
# python3 climb.py [frames] : works out quiet/B1_*.npz
import sys,os,time,numpy as np,cv2; from multiprocessing import Pool
from fewer import *
import film as F
Q='/home/claude/work/film/quiet/'; K1='/home/claude/work/film/cpu/k1/'; NEAR,FAR=.5,206.
ok=lambda q:os.path.exists(q) and os.path.getsize(q)>1000
KG=[g for g in range(0,81,2) if ok(K1+f'K_{g:04d}.exr')]; _E={}
def empty(g):
    if g not in _E:
        if len(_E)>3: _E.pop(next(iter(_E)))
        x,m=F.load(K1+f'K_{g:04d}.exr'); _E[g]=(x.astype('f'),np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f'))
    return _E[g]
def one(f):
    cv2.setNumThreads(1); x,m=raw(U+f'B9_{f:04d}.exr'); H,W=m.shape; cam=cams()[f]; rest=[i for i in range(K) if i not in KEEP]
    G=lambda g:(lambda q:None if q is None else q[0])(raw(U+f'B9_{g:04d}.exr') if 0<=g<=80 else None); x=mend(f,x.copy(),cam,rest,KEEP,G,lambda g:cams()[g],W,H,2)
    out_=discs(f,cam,W,H,rest,1.12,5)/255.; need=out_>.02; wide=cv2.dilate(need.astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))>0; ys,xs=np.where(wide); d0=np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f')
    if len(ys)==0: np.savez(Q+f'B1_{f:04d}.npz',x=np.minimum(x,6e4).astype('f2'),m=m.astype('f')); return f,0,0
    C=np.array(cam[:3],'f'); D=rays(cam,W,H)[ys,xs]; n=len(ys); best=np.full(n,1e9,'f'); col=np.zeros((n,3),'f')
    for g in sorted(KG,key=lambda g:abs(g-f))[:4]:
        todo=np.where(best>1e8)[0]
        if len(todo)==0: break
        e,d=empty(g); cm=cams()[g]; z=np.zeros(d.shape,'f'); b=np.full(len(todo),1e9,'f'); u,v,_=to_px(C+D[todo]*60,cm,W,H); i0=px_remap(d,u,v,cv2.INTER_NEAREST,FAR)
        for init in (np.maximum(i0,.6),np.full(len(todo),FAR,'f'),np.maximum(i0*.6,.6),np.maximum(i0*.3,.6)): r,k=land_on(C,D[todo],init.astype('f'),(cm,d,z),W,H,FAR); b=np.where(k&(r<b),r,b)
        hit=b<1e8
        if not hit.any(): continue
        i=todo[hit]; best[i]=b[hit]; sk=b[hit]>FAR*.97; u,v,_=to_px(C+D[i]*np.where(sk,900.,b[hit])[:,None],cm,W,H); c=px_remap(e,u,v,cv2.INTER_CUBIC,0.); l=px_remap(e,u,v,cv2.INTER_LINEAR,0.); col[i]=np.clip(c,l*.6,l*1.5+.002)
    sky=(best>FAR*.97)&(best<1e8)
    if sky.any(): from more_sky import sky_dir; q=D[sky].astype('f8'); k=len(q); q=np.concatenate([q,np.tile([[0,0,1.]],((-k)%4096,1))]); col[sky]=sky_dir(q.reshape(-1,4096,3)).reshape(-1,3)[:k]*.58
    lost=best>1e8; c=np.zeros((H,W,3),'f'); dn=d0.copy(); h=np.zeros((H,W),bool); c[ys,xs]=col; dn[ys,xs]=np.where(lost,0,best); h[ys[lost],xs[lost]]=True
    if h.any():
        from bare import fill
        base=np.where(need[...,None],c,x); q=np.where(h,0,1/np.sqrt(np.maximum(dn,.3))).astype('f'); dn=np.where(h,np.minimum(1/np.maximum(fill(q,~h)**2,1e-6),FAR),dn); c=np.stack([np.where(h,np.exp(fill(np.log(np.maximum(base[...,j],1e-4)).astype('f')+10,~h)-10),c[...,j]) for j in range(3)],-1)
    # the light around a ball is not quite the light of the empty place: the ring next to it says by how much
    kz=discs(f,cam,W,H,KEEP,1.12,5)>4; e_=np.log(np.maximum(c,0)+.02)-np.log(np.maximum(x,0)+.02); r_=(wide&~need&~h&~kz&(np.abs(e_).max(-1)<.45)).astype('f'); s_=cv2.GaussianBlur(r_,(0,0),11); g_=cv2.GaussianBlur((e_*r_[...,None]).astype('f'),(0,0),11)/np.maximum(s_,1e-3)[...,None]*np.clip(s_*25,0,1)[...,None]; c=np.where(need[...,None],np.maximum((np.maximum(c,0)+.02)*np.exp(-g_)-.02,0),c).astype('f')
    kb=discs(f,cam,W,H,KEEP,1.0,1)/255.; w=np.clip(cv2.GaussianBlur(out_.astype('f'),(0,0),1.0)*1.25,0,1)*(1-kb); w=np.where(need,w,0)[...,None]; y=x*(1-w)+c*w; dm=np.where(need,(dn-NEAR)/(FAR-NEAR),m)
    np.savez(Q+f'B1_{f:04d}.npz',x=np.minimum(y,6e4).astype('f2'),m=ball_depth(f,np.clip(dm,0,1).astype('f'),cam,KEEP).astype('f')); return f,round(float(need.mean()),4),round(float(lost.mean()),4)
if __name__=='__main__':
    t0=time.time(); L=[int(q) for q in sys.argv[1:]] or [f for f in range(2,74,2) if ok(U+f'B9_{f:04d}.exr')]; print(len(L),'frames, empty ones at',KG,flush=True)
    with Pool(2) as p:
        for r in p.imap(one,L): print(*r,round(time.time()-t0),'s',flush=True)
