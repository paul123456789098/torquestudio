# a cut through foam blown up with gas: closed cells of many sizes, thin walls between them -> height of the cut surface
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
r=np.random.default_rng(4); BX,BY,BZ=12.8,8.0,2.2; D=.46; n=int(BX*BY*BZ/(D**3*.66)); P=r.uniform([0,0,0],[BX,BY,BZ],(n,3)); R=np.clip(r.lognormal(0,.26,n),.60,1.75)*D*.5
for k in range(60): # let them push each other apart until they are packed
    t=cKDTree(P); q=t.query_pairs(D*1.5,output_type='ndarray'); d=P[q[:,0]]-P[q[:,1]]; l=np.linalg.norm(d,axis=1)+1e-9; o=np.maximum(0,(R[q[:,0]]+R[q[:,1]])*1.04-l); f=d/l[:,None]*(o*.42)[:,None]; m=np.zeros_like(P); np.add.at(m,q[:,0],f); np.add.at(m,q[:,1],-f); P=np.clip(P+m,[0,0,0],[BX,BY,BZ])
W,H=1840,1060; dx=11.6/W; X,Y=np.meshgrid((np.arange(W)-W/2+.5)*dx+BX/2,(np.arange(H)-H/2+.5)*dx+BY/2); x=X.ravel(); y=Y.ravel(); top=BZ-.55; z=np.full(x.size,top); T=cKDTree(P); live=np.arange(x.size); wall=.024; crest=np.zeros(x.size); end=-np.ones(x.size)
def gap(a,b,c):
    p=np.stack([a,b,c],1); d,i=T.query(p,k=7,workers=2); w=np.sqrt(np.maximum(d*d-R[i]**2+.5,0)); w.sort(1); return (w[:,1]-w[:,0])*.72 # how far to the wall between the two nearest cells
g0=gap(x,y,z); on=g0<wall; crest=np.where(on,-(g0/wall)**2*.020,0); live=np.where(~on)[0]; z[on]=top
zp=z.copy(); gp=g0.copy()
for k in range(90):
    if not len(live): break
    st=np.clip((gp[live]-wall*.5)*.8,.006,.06); zp[live]=z[live]; z[live]-=st; g=gap(x[live],y[live],z[live]); hit=g<wall*.9
    q=live[hit]; f=np.clip((gp[q]-wall*.9)/np.maximum(gp[q]-g[hit],1e-6),0,1); z[q]=zp[q]-(zp[q]-z[q])*f; gp[live]=g; live=live[~hit]; live=live[z[live]>top-.95]
h=(z-top+crest).reshape(H,W); h=np.maximum(h,-.95); h=gaussian_filter(h,1.0); print('cells',n,'open',(h<-.03).mean(),'depth',np.percentile(h,[1,25,50,75]))
np.savez('/home/claude/umbra/out/cells.npz',h=h.astype(np.float32),dx=dx,deep=1.03)
