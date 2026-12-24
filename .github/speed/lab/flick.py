# a flash: a patch that differs from both neighbours in time while the neighbours agree. python3 flick.py <dir>
import sys,json,glob,numpy as np
from PIL import Image
for d in sys.argv[1:]:
    L=json.load(open(d+'/log.json')); G={}; out=[]
    def g(k):
        if k not in G:
            m=Image.open('%s/%05d.jpg'%(d,k)).convert('RGB'); w,h=m.size; G[k]=np.asarray(m.resize((w//10,h//10),Image.BOX)).astype(int)
            for o in [o for o in G if o<k-6]: del G[o]
        return G[k]
    for i in range(1,len(L)-1):
        a,b,c=L[i-1],L[i],L[i+1]
        if not(a[1]==b[1]==c[1]): continue
        A,B,C=g(a[0]),g(b[0]),g(c[0]); ac=np.abs(A-C).max(2); ab=np.minimum(np.abs(A-B).max(2),np.abs(B-C).max(2)); m=(ab>14)&(ac<6); n=int(m.sum())
        if n>=6: ys,xs=np.where(m); out.append((n,b[0],b[1],(int(xs.min())*20,int(ys.min())*20,int(xs.max())*20+20,int(ys.max())*20+20),int(ab[m].max())))
    out.sort(reverse=True); print(d,'frames',len(L),'flashes',len(out)); 
    for o in out[:25]: print('  cells %d frame %d y %d box %s strength %d'%o)
