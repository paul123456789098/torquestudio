import numpy as np
from scipy.ndimage import zoom, gaussian_filter, map_coordinates
from leaf import *
z=np.load('leaf.npz'); d2=z['d2']; b=z['b']; H,W=d2.shape
# poisson at half res
f=2; ds=d2[::f,::f]; h=(b[1]-b[0])/W*f; u=poisson(ds<0,h); u/=u.max(); print('u',u.shape)
u=zoom(u,f,order=3)[:H,:W]; u=np.clip(u,0,1); u=gaussian_filter(u,2.0)
px=(b[1]-b[0])/W
gy,gx=np.gradient(d2,px); uy,ux=np.gradient(u,px)
A=np.stack([d2,gx,gy,u],-1).astype(np.float16); B=np.stack([ux,uy],-1).astype(np.float16)
A.tofile('leafA.bin'); B.tofile('leafB.bin'); print(A.shape,B.shape,b.tolist())
# veins: midrib + laterals engraved lines, chevron band ; mask 0..1
X,Y=z['X'],z['Y']
S=1.0
def seg(a,bz,c,n=60):
    t=np.linspace(0,1,n)[:,None]; a,bz,c=map(np.array,(a,bz,c)); return (1-t)**2*a+2*(1-t)*t*bz+t*t*c
lines=[(seg((.10,0),(.5,0),(.865,0)),.0062,.0022)]
xs=np.linspace(.17,.80,13)
for i,x in enumerate(xs):
    L=.17+.38*np.sin(np.pi*(x-.02)/1.05)**1.1; ang=np.radians(47-20*(x-.17)/.63)
    for s in(1,-1):
        o=.012*s*(1 if i%2 else -1)
        p0=(x+o,0); p2=(x+o+L*np.cos(ang)*.98,s*L*np.sin(ang)*1.05); p1=(x+o+L*.62*np.cos(ang),s*L*.42*np.sin(ang)); lines.append((seg(p0,p1,p2),.0036,.0012))
m=np.zeros((H,W),np.float32)
for P,w0,w1 in lines:
    n=len(P)
    for k in range(n-1):
        a=P[k];c=P[k+1]; w=w0+(w1-w0)*k/(n-1); r=w*3+.004
        i0=int((min(a[1],c[1])-r-b[2])/px); i1=int((max(a[1],c[1])+r-b[2])/px)+2; j0=int((min(a[0],c[0])-r-b[0])/px); j1=int((max(a[0],c[0])+r-b[0])/px)+2
        i0,j0=max(i0,0),max(j0,0); xx=X[i0:i1,j0:j1]-a[0]; yy=Y[i0:i1,j0:j1]-a[1]; e=c-a; t=np.clip((xx*e[0]+yy*e[1])/(e@e),0,1); d=np.hypot(xx-t*e[0],yy-t*e[1])
        m[i0:i1,j0:j1]=np.maximum(m[i0:i1,j0:j1],np.clip((w-d)/px+.5,0,1)*min(1,(1-(k/(n-1))**3)*1.2))
m*=np.clip((-d2-.05)/.03,0,1)
# chevron: pale V band, soft frosted
r=np.hypot(X-.02,Y*1.0); cv=X-.62+1.05*np.abs(Y)**1.15; ch=np.exp(-(cv/.045)**2)*np.clip((-d2-.055)/.05,0,1)
np.stack([m,ch],-1).astype(np.float16).tofile('leafC.bin')
from PIL import Image
Image.fromarray(np.uint8(np.clip(np.dstack([m,ch*.6,u*(d2<0)]),0,1)*255)).save('veins.png')
