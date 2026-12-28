# everything the casting needs from the workshop, as plain fields: the Mac only has numpy
import numpy as np, sys
from mould import base,fbm
n=int(sys.argv[1]); X,Y,raw,phi,g=base(n)
q=lambda a,s:np.clip(np.round(a*s),-32767,32767).astype(np.int16)
np.savez_compressed('data/mould.npz',n=n,raw=q(raw,8000),phi=q(phi,16000),g=q(np.minimum(g,30),1000),n1=q(fbm(X,Y,3.,3,.5,401,0),16000),n2=q(np.sin(Y*36+1.5*fbm(X,Y,.8,2,.5,403,0)*6),30000),n3=q(fbm(X,Y,2.6,3,.55,411,0),16000)); print('ok')
