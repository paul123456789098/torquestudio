import sys,math,numpy as np
from field import light,HERO
az,el,name=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; sig=tuple(float(x) for x in sys.argv[4].split(',')); q=float(sys.argv[5]) if len(sys.argv)>5 else 1.
v=np.load('data/var.npz'); V=[{k:v[f'{k}{i}'] for k in 'vfn'} for i in range(6)]; h=dict(np.load('data/hero.npz')); p=np.load('data/place.npz'); t=np.load('data/terr.npz'); a,e=math.radians(az),math.radians(el); d=(math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)); F=light(d,V,p['P'],h,float(p['hz']),sig,nh=int(8e6*q),nv=int(350000*q),tv=t['v'],tf=t['f']); np.save(f'data/{name}.npy',F.astype(np.float16)); print(name,F.max())
