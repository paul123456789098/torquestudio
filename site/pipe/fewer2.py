# the pour with a third of its balls. what the others hid is taken from the nearest frame in which the same place stood free, so the stand behind them is as sharp as it was filmed
# python3 fewer2.py : works out quiet/B2_*.npz and the list of balls that stay (meta.few)
import sys,os,json,zlib,base64,time,numpy as np,cv2; from multiprocessing import Pool
from assets import *; from night import rot; from fewer import rays,to_px,px_remap,small_rays,land_on; from more_sky import sky_dir
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; V='/home/claude/work/film/cpu/'; Q='/home/claude/work/film/quiet/'; R=.46; W,H=2048,1120; NEAR,FAR=.5,206.
REACH,NC=44,22; CAM=json.load(open(CAMS+'cam_b.json'))['cam']; ok=lambda q:os.path.exists(q) and os.path.getsize(q)>1000
FR=[f for f in range(216,523) if ok(U+f'B_{f:04d}.exr') or ok(V+f'B_{f:04d}.exr')]; src=lambda f:next(p for p in (U+f'B_{f:04d}.exr',V+f'B_{f:04d}.exr') if ok(p))
def sim():
    j=json.load(open(OUT+'pour.json')); u=np.frombuffer(zlib.decompress(base64.b64decode(j['b']),-15),np.uint8); m,n=j['m'],j['n']; k=m*n*3
    v=((u[:k].astype(np.uint16)<<8)|u[k:2*k]).astype(np.int16).reshape(m,n,3).astype(np.int64); return j['f0'],np.cumsum(v,0)*j['q'],u[2*k:2*k+n].astype(int),u[2*k+n:2*k+2*n].astype(int)
F0,X,born,dead=sim(); M_,N=X.shape[:2]
def at(f):
    t=f-F0
    if t<0 or t>=M_: return np.zeros(N,bool),None
    return (t>=born)&(t<=dead)&(X[t,:,2]>-10),X[t]
def way(f):
    # place at the opening of the shutter and at its end
    a,p=at(f)
    if p is None: return a,None,None
    b,q=at(f+1); d=np.zeros_like(p)
    if q is not None: g=a&b&(np.linalg.norm(q-p,axis=1)<=7); d[g]=(q-p)[g]*.5
    return a,p,d
def few(share=.30):
    c=CAM[447]; a,p=at(447); e=(p-np.array(c[:3]))@rot(c[3:7]).T; z=-e[:,2]; t=18/c[7]*1.06; s=a&(z>.6); y_=e[:,1]/np.maximum(z,.1)/(t/1.06/(W/H)); s&=(np.abs(e[:,0]/np.maximum(z,.1))<t)&(y_<1.1)&(y_>-.90); return s|((np.arange(N)*7919)%1000<share*1000),s
KEEP,LAST=few()
def shapes(f,sel):
    # the balls of a set in a frame: far to near
    a,p,d=way(f)
    if p is None: return []
    c=CAM[f]; C=np.array(c[:3]); Qm=rot(c[3:7]).T; o=[]
    for i in np.where(a&sel)[0]:
        e=[(p[i]+d[i]*s-C)@Qm for s in (0,.5,1.)]; z=-e[1][2]; l=float(np.linalg.norm(e[1]))
        if l<.55 or max(-q[2] for q in e)<-.5: continue
        o.append((l,i,e))
    return sorted(o,key=lambda q:-q[0])
def disc(m,e,c,grow,pad,val):
    t=18/c[7]; l=float(np.linalg.norm(e)); z=-e[2]
    if l<9:
        D=small_rays(c,W,H); g=np.sqrt(np.maximum(l*l-(D@e.astype('f'))**2,0)); w=R*grow+pad*2*t/W*l; k=(D@e.astype('f')>0)&(g<w)
        if k.any(): y,x=np.where(k); y0,y1,x0,x1=max(0,y.min()-1),y.max()+2,max(0,x.min()-1),x.max()+2; sm=(((w-g)[y0:y1,x0:x1])/(2*t/W*4*l)+.5).clip(0,1).astype('f'); big=cv2.resize(sm,((sm.shape[1])*4,sm.shape[0]*4),interpolation=cv2.INTER_LINEAR); s=m[y0*4:y0*4+big.shape[0],x0*4:x0*4+big.shape[1]]; b=big[:s.shape[0],:s.shape[1]]>.5; s[b]=val
        return
    if z<.55: return
    x=(.5+.5*e[0]/z/t)*W; y=(.5-.5*e[1]/z/t*W/H)*H; r=(R/np.sqrt(max(z*z-R*R,.05))/t*W/2*(1+(e[0]/z)**2+(e[1]/z)**2)**.25)*grow+pad
    if -r<x<W+r and -r<y<H+r: cv2.circle(m,(int(x*16),int(y*16)),int(r*16),int(val),-1,cv2.LINE_8,4)
def mask(f,sel,grow,pad):
    m=np.zeros((H,W),'uint8')
    for l,i,e in shapes(f,sel):
        for q in e: disc(m,q,CAM[f],grow,pad,255)
    return m
def top(f):
    # who is seen: 1 a ball that stays, 2 one that goes
    m=np.zeros((H,W),'uint8')
    for l,i,e in shapes(f,np.ones(N,bool)):
        for q in e: disc(m,q,CAM[f],1.,.3 if KEEP[i] else 1.,1 if KEEP[i] else 2)
    return m
def stores():
    if not ok(Q+'raw_x.npy'):
        x=np.lib.format.open_memmap(Q+'raw_x.npy','w+','f2',(len(FR),H,W,3)); d=np.lib.format.open_memmap(Q+'raw_d.npy','w+','f4',(len(FR),H,W)); b=np.lib.format.open_memmap(Q+'raw_b.npy','w+','u1',(len(FR),H,W))
        for j,f in enumerate(FR):
            a,m=F.load(src(f)); assert a.shape[:2]==(H,W),(f,a.shape); x[j]=np.minimum(a,6e4); d[j]=np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m); b[j]=mask(f,np.ones(N,bool),1.10,5)
        x.flush(); d.flush(); b.flush()
    return [np.load(Q+n,mmap_mode='r') for n in ('raw_x.npy','raw_d.npy','raw_b.npy')]
_S=None;_K={}
def kmap(g):
    if g not in _K: p=next(q for q in (V+f'K_{g:04d}.exr',V+f'Kt_{g:04d}.exr') if ok(q)); x,m=F.load(p); _K[g]=(x,np.where(m>.995,FAR,NEAR+(FAR-NEAR)*m).astype('f'))
    return _K[g]
KG=[g for g in range(232,449,8) if ok(V+f'K_{g:04d}.exr') or ok(V+f'Kt_{g:04d}.exr')]
def one(f):
    global _S
    cv2.setNumThreads(1)
    if _S is None: _S=stores()
    x_,d_,b_=_S; j=FR.index(f); x=x_[j].astype('f'); D0=np.array(d_[j]); cam=CAM[f]; C=np.array(cam[:3],'f'); allm=b_[j]>0; go=mask(f,~KEEP,1.10,4)>0; t=top(f); need=go&(t!=1); area=allm|need
    ys,xs=np.where(area); D=rays(cam,W,H)[ys,xs]; best=np.full(len(ys),1e9,'f')
    for g in sorted(KG,key=lambda g:abs(g-f))[:3]:
        _,dm=kmap(g); todo=np.where(best>1e8)[0]
        if len(todo)==0: break
        z=np.zeros(dm.shape,'f'); b=np.full(len(todo),1e9,'f'); u,v,_e=to_px(C+D[todo]*60,CAM[g],1024,560); i0=px_remap(dm,u,v,cv2.INTER_NEAREST,FAR); 
        for init in (np.maximum(i0,.6),np.full(len(todo),FAR,'f'),np.maximum(i0*.55,.6)): r,k=land_on(C,D[todo],init.astype('f'),(CAM[g],dm,z),1024,560,FAR); b=np.where(k&(r<b),r,b)
        best[todo]=b
    lost=best>1e8
    if lost.any(): from bare import fill; q=1/np.sqrt(np.maximum(D0,.3)); h=np.zeros((H,W),bool); h[ys,xs]=True; tmp=q.copy(); tmp[ys[~lost],xs[~lost]]=1/np.sqrt(np.maximum(best[~lost],.3)); h2=np.zeros((H,W),bool); h2[ys[lost],xs[lost]]=True; tmp=fill(np.where(h2,0,tmp).astype('f'),~h2); best=np.where(lost,np.minimum(1/np.maximum(tmp[ys,xs]**2,1e-6),FAR),best)
    dn=D0.copy(); dn[ys,xs]=best
    # each ball that goes has an owner's right to its place, and a ring around it by which a neighbour frame is judged: the seats there must stand the way they stand now
    own=np.zeros((H,W),'i4'); ring=np.zeros((H,W),'i4'); big=shapes(f,~KEEP)
    for l,i,e in big:
        for q in e: disc(own,q,cam,1.10,4,i+1)
        disc(ring,e[1],cam,1.55,12,i+1)
    own=np.where(need,own,0); ring=np.where(need|(t==1)|allm,0,ring); zs=np.where((ring>0)|need); rs=need[zs]; oid=np.where(rs,own[zs],ring[zs])-1; Dz=rays(cam,W,H)[zs]; dz=dn[zs]; skyz=dz>FAR*.97; Pz=C+Dz*np.where(skyz,900.,dz)[:,None]
    ys,xs=zs[0][rs],zs[1][rs]; sky=skyz[rs]; P=Pz[rs]; Dn=Dz[rs]; col=np.zeros((len(ys),3),'f'); got=np.zeros(len(ys),bool)
    if sky.any(): q=Dn[sky].astype('f8'); n=len(q); q=np.concatenate([q,np.tile([[0,0,1.]],((-n)%4096,1))]); col[sky]=sky_dir(q.reshape(-1,4096,3)).reshape(-1,3)[:n]*.58; got|=sky
    cand=sorted([g for g in FR if g!=f and abs(g-f)<=REACH],key=lambda g:abs(g-f))[:NC]; Vv=np.zeros((len(cand),len(oid)),bool); Cc=np.zeros((len(cand),len(oid),3),'f2'); work=np.where(~skyz)[0]; Lx=np.log(x[zs]+.02)
    err=np.full((len(cand),N),9.,'f'); cov=np.zeros((len(cand),N),'f'); gain=np.zeros((len(cand),N,3),'f'); tot=np.maximum(np.bincount(oid[rs&~skyz],minlength=N),1)
    for k,g in enumerate(cand):
        c_=CAM[g]; kg=FR.index(g); Pw=Pz[work]; u,v,e=to_px(Pw,c_,W,H); w=np.where((u>1.5)&(u<W-2.5)&(v>1.5)&(v<H-2.5)&(((Pw-np.array(c_[:3],'f'))@rot(c_[3:7]).T.astype('f'))[:,2]<-.3))[0]
        if len(w)==0: continue
        w=w[px_remap(np.asarray(b_[kg]),u[w],v[w],cv2.INTER_NEAREST,255)==0]; dg=px_remap(np.asarray(d_[kg]),u[w],v[w],cv2.INTER_NEAREST,0.); w=w[np.abs(dg-e[w])<.035*e[w]+.12]
        if len(w)==0: continue
        a=np.asarray(x_[kg]).astype('f'); c=px_remap(a,u[w],v[w],cv2.INTER_CUBIC,0.); lo=px_remap(a,u[w],v[w],cv2.INTER_LINEAR,0.); c=np.clip(c,lo*.7,lo*1.4+.002); z=work[w]; Vv[k,z]=True; Cc[k,z]=c
        r_=~rs[z]; o=oid[z]; m_=np.abs(np.log(c+.02)-Lx[z]).mean(1); cnt=np.bincount(o[r_],minlength=N); err[k]=np.where(cnt>12,np.bincount(o[r_],m_[r_],minlength=N)/np.maximum(cnt,1),.8); cov[k]=np.bincount(o[~r_],minlength=N)/tot
        for ch in range(3): gain[k,:,ch]=np.where(cnt>40,np.clip(np.bincount(o[r_],(Lx[z]-np.log(c+.02))[r_,ch],minlength=N)/np.maximum(cnt,1),-1.,1.),0)
    sc=np.where(cov>.02,cov-1.6*err-.006*np.abs(np.array(cand)-f)[:,None],-99); order=np.argsort(-sc,0); on=oid[rs]; idx=np.where(rs)[0]
    for r in range(len(cand)):
        i=np.where(~got)[0]
        if len(i)<20: break
        k=order[r,on[i]]; good=Vv[k,idx[i]]&(sc[k,on[i]]>-50); i=i[good]; col[i]=Cc[k[good],idx[i]]*np.exp(gain[k[good],on[i]]); got[i]=True
    left=(~got).mean() if len(got) else 0
    if (~got).any():
        # never seen by anybody: the picture shot without balls, in the light of its neighbours
        i=np.where(~got)[0]; g=min(KG,key=lambda g:abs(g-f)); kx,_=kmap(g); u,v,_e=to_px(P[i],CAM[g],1024,560); y=x.copy(); y[ys[got],xs[got]]=col[got]; h=np.zeros((H,W),'f'); h[ys[i],xs[i]]=1; kf=px_remap(kx,u,v,cv2.INTER_LINEAR,0.); full=np.zeros((H,W,3),'f'); full[ys[i],xs[i]]=kf; b=lambda a:cv2.GaussianBlur(a,(0,0),24); s=b(h)+1e-4; near_=b((1-h)[...,None]*y)/(b(1-h)+1e-4)[...,None]; mean=b(full)/s[...,None]; col[i]=kf*np.clip(near_/(mean+1e-3),.35,1.6)[ys[i],xs[i]]
    y=x.copy(); y[ys,xs]=col; a=cv2.GaussianBlur(need.astype('f'),(0,0),.9)*(t!=1); a=np.where(need,np.maximum(a,.0),0); a=np.where(cv2.erode(need.astype('u1'),np.ones((3,3),'u1'))>0,1,a)[...,None]; y=x*(1-a)+y*a
    np.savez(Q+f'B2_{f:04d}.npz',x=np.minimum(y,6e4).astype('f2'),b=np.clip((dn-NEAR)/(FAR-NEAR),0,1).astype('f'),m=np.clip((np.where(need,dn,D0)-NEAR)/(FAR-NEAR),0,1).astype('f')); return f,round(float(need.mean()),3),round(float(left),4)
if __name__=='__main__':
    t=time.time(); print('stay',KEEP.sum(),'of',N,'lie in the last frame',LAST.sum()); meta=json.load(open(MP)); meta['few']=base64.b64encode(np.packbits(KEEP,bitorder='little').tobytes()).decode(); json.dump(meta,open(MP,'w'),separators=(',',':')); stores(); print('stores',round(time.time()-t),'s',flush=True); L=[f for f in FR if F0<=f<=F0+M_-1]; L=[int(q) for q in sys.argv[1:]] or L
    with Pool(2) as p:
        for i,r in enumerate(p.imap_unordered(one,L)): print(*r,round(time.time()-t),'s',flush=True) if i%6==0 else None
    print('done',round(time.time()-t),'s')
