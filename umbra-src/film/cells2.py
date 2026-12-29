# the same cut through the foam, three times as far across: the middle is cell for cell the one from cells.py
import numpy as np,time
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
t0=time.time(); r=np.random.default_rng(4); BX,BY,BZ=12.8,8.0,2.2; D=.46; n=int(BX*BY*BZ/(D**3*.66)); P=r.uniform([0,0,0],[BX,BY,BZ],(n,3)); R=np.clip(r.lognormal(0,.26,n),.60,1.75)*D*.5
def push(P,R,steps,lo,hi,free=None):
    for k in range(steps):
        t=cKDTree(P); q=t.query_pairs(D*1.5,output_type='ndarray'); d=P[q[:,0]]-P[q[:,1]]; l=np.linalg.norm(d,axis=1)+1e-9; o=np.maximum(0,(R[q[:,0]]+R[q[:,1]])*1.04-l); f=d/l[:,None]*(o*.42)[:,None]; m=np.zeros_like(P); np.add.at(m,q[:,0],f); np.add.at(m,q[:,1],-f); P=np.clip(P+(m if free is None else m*free[:,None]),lo,hi)
    return P
P=push(P,R,60,[0,0,0],[BX,BY,BZ]); keep=(np.abs(P[:,0]-BX/2)<5.7)&(np.abs(P[:,1]-BY/2)<3.4); P0,R0=P[keep],R[keep]
lo,hi=np.array([-BX,-BY,0]),np.array([2*BX,2*BY,BZ]); r=np.random.default_rng(14); n=int(np.prod(hi-lo)/(D**3*.66)); Q=r.uniform(lo,hi,(n,3)); q=np.clip(r.lognormal(0,.26,n),.60,1.75)*D*.5; o=~((np.abs(Q[:,0]-BX/2)<5.7)&(np.abs(Q[:,1]-BY/2)<3.4)); P=np.concatenate([P0,Q[o]]); R=np.concatenate([R0,q[o]]); free=np.r_[np.zeros(len(P0)),np.ones(int(o.sum()))]; P=push(P,R,60,lo,hi,free); print('cells',len(P),round(time.time()-t0),flush=True)
W,H=2240,1290; dx=11.6*3/W; X,Y=np.meshgrid((np.arange(W)-W/2+.5)*dx+BX/2,(np.arange(H)-H/2+.5)*dx+BY/2); x=X.ravel(); y=Y.ravel(); top=BZ-.55; z=np.full(x.size,top); T=cKDTree(P); wall=.024
def gap(a,b,c):
    out=np.empty(len(a),np.float32)
    for i in range(0,len(a),400000): p=np.stack([a[i:i+400000],b[i:i+400000],c[i:i+400000]],1); d,j=T.query(p,k=6,workers=2); w=np.sqrt(np.maximum(d*d-R[j]**2+.5,0)); w.sort(1); out[i:i+400000]=(w[:,1]-w[:,0])*.72
    return out
g0=gap(x,y,z); on=g0<wall; crest=np.where(on,-(g0/wall)**2*.020,0); live=np.where(~on)[0]; zp=z.copy(); gp=g0.copy()
for k in range(90):
    if not len(live): break
    st=np.clip((gp[live]-wall*.5)*.8,.008,.07); zp[live]=z[live]; z[live]-=st; g=gap(x[live],y[live],z[live]); hit=g<wall*.9; q=live[hit]; f=np.clip((gp[q]-wall*.9)/np.maximum(gp[q]-g[hit],1e-6),0,1); z[q]=zp[q]-(zp[q]-z[q])*f; gp[live]=g; live=live[~hit]; live=live[z[live]>top-.95]
    if k%10==0: print(k,len(live),round(time.time()-t0),flush=True)
h=np.maximum((z-top+crest).reshape(H,W),-.95); h=gaussian_filter(h,.6); print('open',(h<-.03).mean()); np.savez_compressed('/home/claude/umbra/out/cells2.npz',h=h.astype(np.float32),dx=dx,deep=1.03)
