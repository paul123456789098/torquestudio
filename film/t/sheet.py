import sys,glob; sys.path.insert(0,'/home/claude/film')
from grade import *
pat,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]); ev=float(sys.argv[4]) if len(sys.argv)>4 else 0; I=[grade(comb(load(p))*np.array([.95,1,1.06],np.float32),ev,grain=.6)[...,::-1] for p in sorted(glob.glob(pat))]
while len(I)%cols: I.append(np.zeros_like(I[0]))
cv2.imwrite(out,np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),[1,90]); print(len(I),I[0].shape)
