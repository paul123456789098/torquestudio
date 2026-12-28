import sys; from dev import *
n,ks,out,c=sys.argv[1],[int(v) for v in sys.argv[2].split(',')],sys.argv[3],int(sys.argv[4]); ev=float(sys.argv[5]) if len(sys.argv)>5 else -1.05; T=[]
for k in ks: y=(develop(n,k,ev,0.)[...,::-1]*255).astype(np.uint8).copy(); cv2.putText(y,str(k),(8,22),0,.6,(255,255,255),2); T.append(y)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,88])
