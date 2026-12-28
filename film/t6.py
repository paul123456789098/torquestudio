import sys,time,numpy as np,cv2; from flow import *; mod=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); import json
pl=[p for p in json.load(open('plan.json')) if p['name']==mod][0]; pl['spp']=4; m=__import__(pl['module']); sh=m.Shot(pl,False)
if mod=='exit': S=pl['s']; g=sh.set; sh.set=lambda f:g(S[f])
if mod=='fall': S=pl['u']; g=sh.set; sh.set=lambda f:g(S[f])
fl=Flow(sh); t=time.time(); f,z,z2=fl.go(a,b); print('time',time.time()-t); g_,zb,_=fl.go(b,a); print('time2',time.time()-t,'max',np.abs(f).max(),np.abs(g_).max(),'z',np.percentile(z[z<1e8],[1,50,99])); 
v=lambda f:np.clip(np.dstack([f[...,0]*2+128,f[...,1]*2+128,np.full(f.shape[:2],128)]),0,255).astype(np.uint8); d=lambda z:np.dstack([np.clip(255*(1-(np.log(z)-np.log(z[z<1e8].min()))/3),0,255).astype(np.uint8)]*3)
cv2.imwrite('out/fl.jpg',np.hstack([v(f),v(g_),d(z)]))
