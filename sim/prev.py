import numpy as np, cv2, math, sys
F=np.fromfile(sys.argv[1],np.float32); gx,gy=56,151; n=len(F)//(gx*gy*3); P=F.reshape(n,gy,gx,3); W,H=756,413
cy=-1.80; C=np.array([0,cy-.80,.86]); pit=math.radians(-31); f=(H/2)/math.tan(math.radians(13.2)); fw=np.array([0,math.cos(pit),math.sin(pit)]); up=np.array([0,-math.sin(pit),math.cos(pit)]); rt=np.array([1,0,0]); L=np.array([-.45,.5,.75]); L/=np.linalg.norm(L)
def view(A):
    im=np.full((H,W,3),(70,20,150),np.uint8); d=A-C; z=d@fw; x=W/2+f*(d@rt)/np.maximum(z,.02); y=H/2-f*(d@up)/np.maximum(z,.02); a=A[1:,:-1]-A[:-1,:-1]; b=A[:-1,1:]-A[:-1,:-1]; N=np.cross(a,b); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12; N*=np.sign(N[...,2:]+1e-9); s=np.clip(N@L,0,1)
    zc=z[:-1,:-1]; o=np.dstack(np.unravel_index(np.argsort(-zc,axis=None),zc.shape))[0]
    for j,i in o:
        if min(z[j,i],z[j+1,i+1],z[j+1,i],z[j,i+1])<.05: continue
        q=np.array([(x[j,i],y[j,i]),(x[j,i+1],y[j,i+1]),(x[j+1,i+1],y[j+1,i+1]),(x[j+1,i],y[j+1,i])]); 
        if abs(q).max()>4000: continue
        c=.25+.95*s[j,i]; k=1.35 if ((i//4+j//4)&1) else 1.; cv2.fillConvexPoly(im,(q*16).astype(np.int32),(110*c*k,35*c*k,85*c*k),cv2.LINE_AA,4)
    return im
fr=[int(float(a)*(n-1)) for a in sys.argv[3:]]; I=[view(P[k]) for k in fr]; 
if len(I)&1: I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)])); print(n,P[-1].min((0,1)),P[-1].max((0,1)))
