import sys; sys.argv=['','/tmp/gr2_base.exr']; exec(open('mix.py').read()); LB=L; w={**{f'L{j}':1. for j in range(5)},**dict(D0=.26,D1=.12,K=1.6,B=.42,S=1.)}
import json; pc=json.load(open('/tmp/gr2_pcrop.json')); P=clean(layers('/tmp/gr2_paint.exr')); Fg=clean(layers('/tmp/gr2_fog.exr')); wr=layers('/tmp/gr2_wear.exr'); print({k:v.shape for k,v in wr.items()})
t=lambda L:sum(L[k]*w[k] for k in w if k in L)
B=t(LB); f=B.copy(); a=t(P); f[pc[1]:pc[1]+a.shape[0]]=a; W=wr['Combined'][:,:,:3]; g2=B*0; g2[pc[1]:pc[1]+W.shape[0]]=W*.5; fo=cv2.resize(t(Fg),(B.shape[1],B.shape[0]))
o=[G.out(G.curve(G.lens(np.maximum(q,0)),1.)) for q in(B,f,g2,fo)]; h=np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]); cv2.imwrite('/tmp/m6.jpg',cv2.resize(h,None,fx=1.4,fy=1.4)[:,:,::-1],[1,90])
