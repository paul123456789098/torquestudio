import sys,cv2,numpy as np,pickle,os
from plates import *; import grade as G
p=sys.argv[1]; c=p+'.mix.pkl'
if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(p): L=pickle.load(open(c,'rb'))
else: L=clean(layers(p)); pickle.dump(L,open(c,'wb'))
for k in L: print(k,np.round(np.percentile(L[k].mean(2),[50,90,99.5]),4).tolist(),end=' | ')
print()
def mix(w,exp=1.,up=2,g=1.,seed=0):
    a=sum(L[k]*np.array(v if hasattr(v,'__len__') else (v,)*3,np.float32) for k,v in w.items()); a=cv2.resize(a,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC) if up!=1 else a; a=np.maximum(a,0); return G.out(G.grain(G.curve(G.vign(G.lens(a)),exp),seed,g))
