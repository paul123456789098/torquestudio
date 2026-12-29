# contact sheets of screens: python3 t/cs.py outprefix cols width files...
import sys,cv2,numpy as np
o,n,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; I=[]
for f in F:
    i=cv2.imread(f); i=cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(i,f.split('/')[-1][:6],(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,255,255),1,cv2.LINE_AA); I.append(cv2.copyMakeBorder(i,0,6,0,6,cv2.BORDER_CONSTANT,value=(255,255,255)))
h=max(i.shape[0] for i in I); I=[cv2.copyMakeBorder(i,0,h-i.shape[0],0,0,cv2.BORDER_CONSTANT,value=(255,255,255)) for i in I]
while len(I)%n: I.append(np.full_like(I[0],255))
R=[np.hstack(I[i:i+n]) for i in range(0,len(I),n)]; cv2.imwrite(o,np.vstack(R),[1,88]); print(np.vstack(R).shape)
