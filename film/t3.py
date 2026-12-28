# one moment of the take as the worker would make it: W spp s out show
import sys; from exit import *; import time
W,spp,s,out=int(sys.argv[1]),int(sys.argv[2]),[float(v) for v in sys.argv[3].split(',')],sys.argv[4]; show=[int(k) for k in sys.argv[5].split(',')]
if '--sim' in sys.argv: q=simulate(ORDER,SIM,.052); np.save(os.path.join(H,'q_exit.npy'),q); print('sim',q.shape)
sh=Shot(dict(s=s,w=W,h=round(W*9/16),spp=spp,show=show),False)
for i in range(len(s)): t=time.time(); sh.frame(i,f'{out}_{i}.exr'); print('TIME',s[i],round(time.time()-t,1))
