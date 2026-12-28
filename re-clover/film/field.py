# a meadow of glass clovers on marble: three leaves everywhere, four leaves once
import numpy as np, math, time, sys, os
from clover import build
from caustics import Tracer
from terrain import height
import terrain
def variants(hh=.055):
    out=[]; r=np.random.default_rng(8)
    for k in range(6):
        b=r.uniform(-.9,.9,2); h=r.uniform(3.6,5.6); t=r.uniform(-1,1,2); n=(r.uniform(-.45,.45),r.uniform(-.95,-.10),r.uniform(.45,.9)); out.append(build(None,[(0,0,-1.0),(b[0]*.4,b[1]*.4,h*.35),(b[0],b[1],h*.72),(b[0]*.7+t[0]*.3,b[1]*.7+t[1]*.3,h)],N=n,up=(0,0,1),twist=r.uniform(0,2),g=1.0 if k<5 else .62,hh=hh,size=r.uniform(2.0,2.5),T=r.uniform(.22,.27),seed=40+k,m=3))
    return out
def hero(hh=.03,g=1.,tw=.12,N=(.02,-.86,.48)): return build(None,[(0,0,-1.6),(.35,.1,2.4),(-.55,.0,5.0),(.15,-.5,7.4)],N=N,up=(0,0,1),twist=tw,g=g,hh=hh)
HERO=(6.0,0.0)
def place(n=250,seed=12,az=9.):
    r=np.random.default_rng(seed); P=[]
    tries=0
    while len(P)<n and tries<60000:
        tries+=1; y=-20+80*r.random()**1.25; wd=np.interp(y,[-20,0,60],[13,22,56]); x=r.uniform(-wd,wd)+np.interp(y,[-20,60],[1,4]); s=r.uniform(.62,1.12)*np.interp(y,[-20,10,60],[.82,1.0,1.15])
        if math.hypot(x-HERO[0],y-HERO[1])<5.2: continue
        if y<-6 and -3<x<9.5: continue            # the lens looks through here
        if y<-9 and abs(x)<9: continue
        u=(x-HERO[0])*math.cos(math.radians(az))-(y-HERO[1])*math.sin(math.radians(az)); w=(x-HERO[0])*math.sin(math.radians(az))+(y-HERO[1])*math.cos(math.radians(az))
        if w>-3 and abs(u+.02*w*math.sin(w*.12))<3.2+.05*w: continue   # a bare strip toward the sun
        c=math.sin(x*.23+1.3)*math.cos(y*.19-.4)+.6*math.sin(x*.07-y*.11); 
        if r.random()>.35+.55*(c>.0): continue
        if x<3 and y<22: s*=np.interp(x,[-14,3],[.66,.92])      # lower on the side of the headline
        if any(math.hypot(x-p[0],y-p[1])<2.1*(s+p[3])/2 for p in P): continue
        P.append((x,y,r.uniform(0,2*math.pi) if r.random()<.35 else r.normal(0,.75),s,int(r.integers(0,6)),r.uniform(-.10,.10),r.uniform(-.10,.10)))
    # a few by hand, close to the lens
    for q in((-4.9,-21.0,.4,.80,1,.05,-.04),(-8.2,-14.5,-.5,.86,3,-.05,.03),(6.3,-22.5,2.1,.84,0,.03,.06),(9.6,-13.0,.9,.95,4,.02,-.06),(-2.4,-11.0,-.2,.66,5,-.04,.05),(1.6,-6.5,.7,.60,2,.05,.02)): P=[p for p in P if math.hypot(p[0]-q[0],p[1]-q[1])>2.2]+[q]
    P=np.array(P); z=height(P[:,0][None],P[:,1][None])[0]; return np.concatenate([P[:,:2],z[:,None],P[:,2:]],1)   # x y z rot scale var tiltx tilty
def rot(p):
    c,s=math.cos(p[3]),math.sin(p[3]); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); a,b=p[6],p[7]; Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); return Rz@Rx@Ry
def light(d,V,P,h,hz,sig,box=(-60,70,-34,66),px=.05,nh=8_000_000,nv=350_000,tv=None,tf=None):
    nx=int((box[1]-box[0])/px); ny=int((box[3]-box[2])/px); F=np.zeros((ny,nx,3),np.float32); hb=(-30,30,-34,30)
    H=dict(h); H['v']=h['v']+np.array([HERO[0],HERO[1],hz],np.float32); T=Tracer(H,tv,tf); f=T.run(d,nh,sig=sig,box=hb,px=px); y0=int((hb[2]-box[2])/px); x0=int((hb[0]-box[0])/px); F[y0:y0+f.shape[0],x0:x0+f.shape[1]]+=f
    for p in P:
        if p[1]>42: continue
        v=V[int(p[5])]; R=rot(p); m=dict(v=(v['v']@R.T*p[4]).astype(np.float32),n=(v['n']@R.T).astype(np.float32),f=v['f']); T=Tracer(m); R_=13.; q_=-np.array(d[:2])/math.hypot(*d[:2])*7.; b=(q_[0]-R_,q_[0]+R_,q_[1]-R_,q_[1]+R_); f=T.run(d,int(nv*(1.6 if p[1]<14 else .6)),sig=sig,box=b,px=px,plane=0.0,soft=1.3 if p[1]<14 else 2.); x0=int(round((p[0]+b[0]-box[0])/px)); y0=int(round((p[1]+b[2]-box[2])/px)); hh,ww=f.shape[:2]; e_=np.minimum(1,np.minimum(np.arange(hh),np.arange(hh)[::-1])/50.)[:,None]*np.minimum(1,np.minimum(np.arange(ww),np.arange(ww)[::-1])/50.)[None]; f=f*e_[...,None]; a0,a1=max(0,y0),min(ny,y0+hh); c0,c1=max(0,x0),min(nx,x0+ww)
        if a1>a0 and c1>c0: F[a0:a1,c0:c1]+=f[a0-y0:a1-y0,c0-x0:c1-x0]
    return F
if __name__=='__main__':
    t=time.time(); os.makedirs('data',exist_ok=True); q=float(sys.argv[1]) if len(sys.argv)>1 else .5; az,el=float(sys.argv[2]),float(sys.argv[3]); sig=(2.0,.85,.07)
    V=variants(); h=hero(); P=place(az=az); hz=float(height(np.array([[HERO[0]+1.1]]),np.array([[0.]]))[0,0])-.55; print('built',len(P),round(time.time()-t,1))
    tv,tf,_=terrain.build(q); np.savez('data/terr.npz',v=tv,f=tf); np.savez('data/hero.npz',v=h['v'],f=h['f'],n=h['n'],a=h['a']); np.savez('data/var.npz',**{f'{k}{i}':v[k] for i,v in enumerate(V) for k in 'vfna'}); np.savez('data/place.npz',P=P,hz=hz)
    a,e=math.radians(az),math.radians(el); d=(math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)); F=light(d,V,P,h,hz,sig,tv=tv,tf=tf); np.save('data/F.npy',F.astype(np.float16)); print('light',round(time.time()-t,1),F.shape)
    import cv2; x=(np.clip(F[::-1,:,::-1]/(1.2*math.sin(e)),0,1)**(1/2.2)*255).astype(np.uint8); cv2.imwrite('/tmp/F.png',cv2.resize(x,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
