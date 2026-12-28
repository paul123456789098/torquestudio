import numpy as np,subprocess,sys,os
from glb import *
P={'rim_0.75':.062,'nut_0.5':.09,'axle_0.7':.09,'disc_0.65':.075,'bell_0.6':.11,'bobbins_0.5':.13,'caliper_0.75':.15}
for k,s in P.items():
    d=np.load(k+'.npz'); n=k.split('_')[0]; write('/tmp/_i.glb',[(n,d['v']*.001,d['n'],d['f'],np.stack([d['c']]*3,1))])
    subprocess.run(['../site/node_modules/.bin/gltfpack','-i','/tmp/_i.glb','-o',f'lo_{n}.glb','-si',str(s),'-noq','-kv','-kn','-km'],check=True,stdout=subprocess.DEVNULL)
    q=read(f'lo_{n}.glb'); print(n,[(a[0],len(a[1]),len(a[3])) for a in q],os.path.getsize(f'lo_{n}.glb')//1024,'KB',flush=True)
