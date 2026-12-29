# a window of a plate rendered again goes back into the whole frame. patch.py <old> <new window> <result> x0 y0 (pixels from the top left)
import sys,numpy as np,cv2,OpenEXR,shutil,os
sys.path.insert(0,'/home/claude/work/film'); from pack import parts,OUT
old,new,res=sys.argv[1:4]; x0,y0=int(sys.argv[4]),int(sys.argv[5]); F=int(os.environ.get('F','14'))
A=parts(old); B=parts(new); print({k:v.shape for k,v in A.items()},{k:v.shape for k,v in B.items()}); h,w=next(iter(B.values())).shape[:2]
H0,W0=next(iter(A.values())).shape[:2]; t,b_,l,r=[0 if e else F for e in(y0<=0,y0+h>=H0,x0<=0,x0+w>=W0)]; m=np.zeros((h+2*F,w+2*F),np.float32); m[(F+t if t else 0):(F+h-b_ if b_ else None),(F+l if l else 0):(F+w-r if r else None)]=1; m=cv2.GaussianBlur(m,(0,0),F/2.6)[F:F+h,F:F+w]; m=np.clip((m-.02)/.96,0,1)
for k,b in B.items():
    if k not in A: A[k]=np.zeros((H0,W0)+b.shape[2:],np.float32)
H=[]
for k,a in A.items():
    a=a.copy(); b=B.get(k)
    if b is not None:
        s=a[y0:y0+h,x0:x0+w]; q=m if a.ndim==2 else m[...,None]; e=np.abs(s-b)[(m<.9)&(m>.1)] if a.ndim==2 else np.abs(s-b).max(-1)[(m<.9)&(m>.1)]; print(k,'edge difference',float(np.median(e)),'level',float(np.median(s))); a[y0:y0+h,x0:x0+w]=s*(1-q)+b*q
    f=lambda c:np.ascontiguousarray(c.astype(np.float16)); H.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{k+'.V':f(a)} if a.ndim==2 else {k+'.'+c:f(a[...,i]) for i,c in enumerate('RGB')},k))
OpenEXR.File(H).write(OUT+res+'.exr'); shutil.copyfile(OUT+old+'.json',OUT+res+'.json'); print(res,os.path.getsize(OUT+res+'.exr')>>20,'MB')
