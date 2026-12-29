import sys; sys.path.insert(0,'/home/claude/film')
import set as S; from set import *
import coins,time
S.start(); t=time.time(); P=coins.sim(n=int(sys.argv[-1])); print('sim %.0fs'%(time.time()-t)); import numpy as np
print('end z',np.percentile(P[-1,:,2],[0,5,50,95,100]),'spread',np.percentile(np.hypot(P[-1,:,0]+18.9,P[-1,:,1]+12.6),[5,50,95,100]))
