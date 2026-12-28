import sys; sys.argv=['','/tmp/grid_base.exr']; exec(open('mix.py').read()); LB=L
import json; cr=json.load(open('/tmp/grid_crop.json')); w={**{f'L{j}':1. for j in range(5)},**dict(D0=.25,D1=.12,K=1.6,B=1.,S=1.)}
X={}
for k in('white','g1','g2'):
    d=layers(f'/tmp/grid_{k}.exr'); print(k,{q:v.shape for q,v in d.items()} if k=='white' else ''); X[k]=clean(d)
def tot(L,c=None):
    a=sum(L[k]*w[k] for k in w if k in L); return a
B=tot(LB); o=[B]
for k in X:
    a=tot(X[k]); f=B.copy(); f[cr[1]:cr[1]+a.shape[0],cr[0]:cr[0]+a.shape[1]]=a; o.append(f)
G2=[G.out(G.curve(G.lens(np.maximum(q,0)),1.)) for q in o]; h=np.vstack([np.hstack(G2[:2]),np.hstack(G2[2:])]); cv2.imwrite('/tmp/m5.jpg',cv2.resize(h,None,fx=1.5,fy=1.5)[:,:,::-1],[1,90])
