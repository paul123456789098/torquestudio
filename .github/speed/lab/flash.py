# brightness jumps in the opening: for each cell the frames where it falls or rises sharply and comes back within 1.2 s. python3 flash.py <dir>...
import sys,json,numpy as np
from PIL import Image
for d in sys.argv[1:]:
    L=json.load(open(d+'/log.json')); t0=L[0][2]; T=[l[2]-t0 for l in L]; A=[]
    for l in L:
        m=Image.open('%s/%05d.jpg'%(d,l[0])).convert('RGB'); A.append(np.asarray(m.resize((30,18),Image.BOX)).astype(np.float32).mean(2))
    A=np.array(A); hits=[]
    for i in range(1,len(A)-1):
        dn=A[i]-A[i-1]
        for s in (1,-1):
            m=s*dn>22
            if m.sum()<4: continue
            j=i+1
            while j<len(A) and T[j]-T[i]<1.2:
                back=m&(np.abs(A[j]-A[i-1])<8)
                if back.sum()>=.6*m.sum(): hits.append((round(T[i],2),round(T[j]-T[i],2),int(m.sum()),'up' if s>0 else 'down',L[i][0])); break
                j+=1
    print(d,'frames',len(A),'flashes',len(hits)); 
    for h in hits[:14]: print('   at %.2f s for %.2f s, cells %d, %s, frame %d'%h)
