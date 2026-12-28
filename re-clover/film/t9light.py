import numpy as np,math
from caustics import Tracer
h=np.load('data/flatc.npz'); az,el,gr=-52,36,-28; a,e=math.radians(az),math.radians(el); d=np.array((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); c,s=math.cos(math.radians(gr)),math.sin(math.radians(gr)); R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); m=dict(v=(h['v']@R.T+np.array([0,0,.01])).astype(np.float32),n=(h['n']@R.T).astype(np.float32),f=h['f']); F=Tracer(m).run(d,16_000_000,sig=(1.15,.44,.04),box=(-13,13,-13,13),px=.02,plane=0.,soft=1.2); np.savez_compressed('data/F9t.npz',F=F.astype(np.float16)); print(F.max())
