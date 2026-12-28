import numpy as np,math,sys
from caustics import Tracer
h=np.load('data/flatc.npz'); az,el=float(sys.argv[1]),float(sys.argv[2]); CL=[(1.6,.6,-18),(-.9,1.1,24),(1.0,.7,-34),(.4,.5,12)]; a,e=math.radians(az),math.radians(el); d=np.array((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); o={}
for i,(gx,gy,gr) in enumerate(CL):
    c,s=math.cos(math.radians(gr)),math.sin(math.radians(gr)); R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); m=dict(v=(h['v']@R.T+np.array([gx,gy,.01])).astype(np.float32),n=(h['n']@R.T).astype(np.float32),f=h['f']); o[f'F{i}']=Tracer(m).run(d,14_000_000,sig=(1.15,.44,.04),box=(-16,16,-16,16),px=.025,plane=0.,soft=1.2).astype(np.float16)
np.savez_compressed('data/F8.npz',**o); print('ok')
