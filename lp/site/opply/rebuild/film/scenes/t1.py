import sys; sys.argv=['x']; from b import *
S=Set(16,800,438,q=.7); S.wall.default_value=.5; D='/home/claude/work/film/out/an2/'; os.makedirs(D,exist_ok=True); import time
T=time.time(); S.pose(0,.25,TF+.45,1,.5); print('>> tip',[round(x,3) for x in S.tip],'lid',[round(x,3) for x in S.lid.location])
tp=S.tip
for n,(l,t,mm,f,fp,sh) in {1:(tp+V3((-.95,-4.7,.30)),tp+V3((.0,.2,.17)),100,2.4,tp,(-.18,0)),2:((-.2,-21.6,1.95),(0,0,1.95),104,1.6,V3((0,-.6,2)),(0,.03))}.items():
    S.view(l,t,mm,f,(V3(fp)-V3(l)).length,sh); S.shot(D+'%04d.exr'%n); print('>>',n,time.time()-T)
