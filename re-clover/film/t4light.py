# sunlight through the lifted clover, thrown on the marble: one map for each lifted frame
import numpy as np, math, sys, json
from caustics import Tracer
from vein import cavity,wave
Q=np.load('data/mould.npz'); n=int(Q['n']); phi=Q['phi'].astype(np.float32)/16000; gg=Q['g'].astype(np.float32)/1000; u=np.linspace(-1,1,n)*11; X,Y=np.meshgrid(u,u); R_=np.hypot(X,Y)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
cav=cavity(X,Y,phi); bot=-np.where(phi>0,cav,0)+.006-.05; top=np.minimum(-.035+wave(X,Y,phi),bot+9.); men=.055*np.exp(-np.clip(phi,0,1)/.035); top=np.minimum(top+men,-.004); mask=(phi>.004)&(top>bot+.002)
m=mask; idx=-np.ones((n,n),int); K=np.argwhere(m); N=len(K); idx[m]=np.arange(N); q=m[:-1,:-1]&m[:-1,1:]&m[1:,1:]&m[1:,:-1]; a,b=np.nonzero(q); qt=np.stack([idx[a,b],idx[a,b+1],idx[a+1,b+1],idx[a+1,b]],-1); V=np.concatenate([np.stack([X[m],Y[m],top[m]],-1),np.stack([X[m],Y[m],bot[m]],-1)]); F4=np.concatenate([qt,qt[:,::-1]+N]); F=np.vstack([F4[:,[0,1,2]],F4[:,[0,2,3]]])
def side(z):
    gy,gx=np.gradient(z,u[1]-u[0]); return gx,gy
gx,gy=side(np.where(m,top,-.035)); nt=np.stack([-gx,-gy,np.ones_like(gx)],-1); gx,gy=side(np.where(m,bot,top)); nb=-np.stack([-gx,-gy,np.ones_like(gx)],-1); nn=np.concatenate([nt[m],nb[m]]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
# the rim is closed by a wall
from collections import defaultdict
e=np.sort(np.vstack([F4[:len(qt)][:,[i,(i+1)%4]] for i in range(4)]),axis=1); ue,c=np.unique(e,axis=0,return_counts=True); rim=ue[c==1]; W=np.vstack([np.stack([rim[:,0],rim[:,1],rim[:,1]+N],1),np.stack([rim[:,0],rim[:,1]+N,rim[:,0]+N],1)]); F=np.vstack([F,W])
def rx(t): c,s=math.cos(t),math.sin(t); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(t): c,s=math.cos(t),math.sin(t); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def light(lf,az,el,up,tilt,spin,mx,my,sig,cnt=6_000_000):
    PV=np.array([.55,-1.2,-.3]); M=rz(math.radians(spin*lf))@rx(math.radians(tilt*lf)); v=(V-PV)@M.T+PV+np.array([mx*lf,my*lf,up*lf]); a,e=math.radians(az),math.radians(el); d=np.array((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); return Tracer(dict(v=v,f=F,n=nn@M.T)).run(d,cnt,sig=sig,box=(-11,11,-11,11),px=.025,plane=0.,soft=1.2)
if __name__=='__main__':
    P=json.loads(sys.argv[1])
    for i,p in enumerate(P): f=light(**p); np.savez_compressed(f"data/L{p.get('name',i) if 0 else i:02d}.npz",F=f.astype(np.float16)); print(i,f.max(),f.shape,flush=True)
