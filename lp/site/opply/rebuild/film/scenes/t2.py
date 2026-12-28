import sys; sys.argv=['x']; from b import *; import time
T=time.time(); S=Set(4,480,262,q=1.0); print('>> set',round(time.time()-T,1))
for f in (36,37): 
    T=time.time(); d=frame(S,f); a=time.time()-T; S.shot('/home/claude/work/film/out/t2.exr'); print('>> pose',round(a,1),'render',round(time.time()-T-a,1), 'M',matrices(S,f)[:4])
