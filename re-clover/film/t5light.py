import numpy as np,math,sys
from caustics import Tracer
from terrain import height
import terrain
from noise import fbm
az,el=float(sys.argv[1]),float(sys.argv[2]); N=np.load('data/nums.npz'); a,e=math.radians(az),math.radians(el); d=np.array((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))
Y0=[0, 13.6, 30.4, 51.6, 78.5]; X0=[8.46, 9.06, 10.3, 13.36, 18.72]; R0=[3,-3,3,-3,2]; box=(-60,70,-34,106); px=.05; nx,ny=2600,2800; F=np.zeros((ny,nx,3),np.float32)
for i in range(5):
    v=N[f'v{i}'];n=N[f'n{i}'];c,s=math.cos(math.radians(R0[i])),math.sin(math.radians(R0[i])); R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); m=dict(v=(v@R.T).astype(np.float32),n=(n@R.T).astype(np.float32),f=N[f'f{i}']); T=Tracer(m); q=-d[:2]/np.hypot(*d[:2])*8; b=(-26+q[0]//.05*.05,26+q[0]//.05*.05,-18+q[1]//.05*.05,18+q[1]//.05*.05); f=T.run(d,5_000_000,sig=(1.15,.44,.04),box=b,px=px,plane=.35,soft=1.0); x0=int(round((X0[i]+b[0]-box[0])/px)); y0=int(round((Y0[i]+b[2]-box[2])/px)); h,w=f.shape[:2]; a0,a1=max(0,y0),min(ny,y0+h); c0,c1=max(0,x0),min(nx,x0+w); F[a0:a1,c0:c1]+=f[a0-y0:a1-y0,c0-x0:c1-x0]
np.savez_compressed('data/F5.npz',F=F.astype(np.float16)); print('light',F.max())
def hh(X,Y):
    H=.55*fbm(X,Y,.05,4,.5,501,0)+.10*fbm(X,Y,.4,4,.5,511,0)+.020*fbm(X,Y,2.4,5,.6,521,1)+.006*fbm(X,Y,14.,4,.6,531,0); from noise import facets; a,_,_=facets(X+.8*fbm(X,Y,.5,3,.5,541,0),Y+.8*fbm(X,Y,.5,3,.5,551,0),.10,561,1.); return (H+.10*a).astype(np.float32)
u=np.linspace(-1,1,1300); y=np.concatenate([np.linspace(-34,66,1300),np.linspace(67,160,120)]); Y,U=np.meshgrid(y,u,indexing='ij'); X=U*np.interp(y,[-34,0,66,160],[34,40,70,140])[:,None]; np.savez_compressed('data/flat.npz',v=np.stack([X,Y,hh(X,Y)],-1).reshape(-1,3).astype(np.float32),n=X.shape[0],m=X.shape[1])
