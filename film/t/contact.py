# contact sheets of a walk: python3 t/contact.py prefix cols width -> prefix_sheetN.jpg
import sys,glob,cv2,numpy as np
p,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=[f for f in sorted(glob.glob(p+'_[0-9]*.jpg'))]; I=[]
for f in F: a=cv2.imread(f); a=cv2.resize(a,(w,a.shape[0]*w//a.shape[1]),interpolation=cv2.INTER_AREA); cv2.putText(a,f.split('_')[-1][:-4],(8,a.shape[0]-8),0,.5,(0,0,0),3); cv2.putText(a,f.split('_')[-1][:-4],(8,a.shape[0]-8),0,.5,(255,255,255),1); I.append(a)
n=c*3
for k in range(0,len(I),n):
    q=I[k:k+n]
    while len(q)%c: q.append(np.zeros_like(q[0]))
    cv2.imwrite('%s_sheet%d.jpg'%(p,k//n),np.vstack([np.hstack(q[i:i+c]) for i in range(0,len(q),c)]),[1,86])
print(len(F),'->',(len(I)+n-1)//n)
