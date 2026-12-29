# smoke that comes off the burning fuse
import numpy as np,time,sys,cv2
from pyro import *
FIRE=np.array([1.567,-1.23,.076]);N=(168,112,232);V=.0092;S=Sim(N,V,(FIRE[0]-1.15,FIRE[1]-.42,0.));rg=np.random.default_rng(2);c=S.cell(FIRE+np.array([0,0,.03]));dt=1/48
gust=[noise3(N,5,rg,2) for _ in range(3)];t0=time.time();NF=int(sys.argv[1]) if len(sys.argv)>1 else 130
for f in range(NF):
    t=f*dt;wob=np.array([math.sin(t*9.1)+math.sin(t*15.7+1),math.sin(t*11.3+2)+math.sin(t*7.9),0])*.9;q=[float(v) for v in c+wob]
    r=np.sqrt((S.x-q[0])**2+(S.y-q[1])**2+(S.z-q[2])**2);src=np.clip(1.25-r/3.4,0,1);puff=.65+.35*math.sin(t*23.)+.3*rg.random()
    S.d=np.maximum(S.d,src*1.0*puff);S.t=np.maximum(S.t,src*puff);S.w+=src*46*puff*dt*8
    S.w+=dt*(S.t*760.+S.d*70.);S.u+=dt*.8*(-26.*np.clip(S.z/90,0,1)-S.u*np.clip(1-S.d*4,0,1));S.v+=dt*.8*(8.-S.v*np.clip(1-S.d*4,0,1));S.w+=dt*.8*np.maximum(38.-S.w,0)
    m=np.clip(S.d*3,0,1);S.u+=dt*gust[0]*95*m;S.v+=dt*gust[1]*95*m;S.confine(9.,dt,m.astype(F));S.project(src*puff*2.0*dt*48/dt*.02);S.advect(dt,('d','t'));S.t*=1-dt*.85;S.d*=1-dt*.22;S.d[S.d<2e-4]=0
    if f%20==0: print(f,round(time.time()-t0,1),'max d',S.d.max(),'w',S.w.max(),flush=True)
np.savez_compressed('fuse_smoke.npz',d=S.d.astype(np.float16),org=S.org,vox=S.vox)
