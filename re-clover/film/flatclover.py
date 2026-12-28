import numpy as np
from clover import build
m=build(None,[(1.7,-6.9,.26),(1.0,-4.6,.24),(.15,-2.2,.34),(0,0,.46)],N=(.05,-.10,1.),up=(0,1,0),twist=.10,g=1.0,hh=.032,seed=9); v=m['v']; print(v.min(0),v.max(0)); v[:,2]-=v[:,2].min(); np.savez('data/flatc.npz',v=v,f=m['f'],n=m['n'],a=m['a'])
