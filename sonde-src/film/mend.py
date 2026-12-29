# two edges of the desk's side plates poke through the panel: painted out on the plate itself
import numpy as np
def desk(a):
    a=a.copy(); H,W=a.shape[:2]; k=W/2880.; row=lambda y,x:np.stack([np.interp(x,np.arange(W),a[y,:,c]) for c in range(3)],-1); src=a.copy(); R=lambda y,x:np.stack([np.interp(x,np.arange(W),src[y,:,c]) for c in range(3)],-1)
    L=lambda y,p,q:p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])
    # right: panel on both sides of it
    for y in range(int(1171*k),int(1465*k)):
        Y=y/k; xl=L(Y,(2431.5,1174),(2453.5,1463)); xr=L(Y,(2449,1174),(2477,1463)); x=np.arange(int(np.floor(xl*k)),int(np.ceil(xr*k))+1); t=np.clip((x/k-xl)/(xr-xl),0,1)[:,None]; ya=y-int(44*k) if 1396<Y<1438 else y; d=xl*k-L(ya/k,(2431.5,1174),(2453.5,1463))*k; A=R(ya,2*xl*k-x-2-d); B=R(y,np.full(len(x),xr*k+2.)); a[y,x]=A*(1-t)+B*t*(A/np.maximum(R(ya,np.full(len(x),xl*k-2.-d)),1e-5)).clip(.8,1.25)
    # left: the dark gap goes on, the panel ends where it ended above
    p0=R(int(1160*k),np.linspace(410.5*k,424.*k,40))
    for y in range(int(1168*k),int(1462*k)):
        Y=y/k; xf=L(Y,(410.5,1160),(388.5,1442)); xe=L(Y,(424.,1160),(408.5,1442)); xr=max(L(Y,(430.5,1174),(409.,1455)),xe+.5); f=np.clip((Y-1440)/18,0,1); x=np.arange(int(xf*k),int(np.ceil(xr*k))+1); u=(x/k-xf)/(xe-xf); g=np.stack([np.interp(u,np.linspace(0,1,40),p0[:,c]) for c in range(3)],-1); q=R(y,2*xr*k-x+2); c=np.where((u<1)[:,None],g,q); a[y,x]=c*(1-f)+src[y,x]*f if f<1 else src[y,x]
    return a
if __name__=='__main__':
    import sys,cv2; sys.path.insert(0,'/tmp'); from grade import page; c=np.load('/tmp/s/dk.npy').astype(np.float32); m=desk(c); f=np.clip(page(m,2.2,1.1,1.05),0,1); b=(f[...,::-1]*255).astype(np.uint8); cv2.imwrite('/tmp/s/dk.jpg',np.hstack([cv2.resize(b[1130:1560,300:520],None,fx=3,fy=3),cv2.resize(b[1130:1560,2360:2580],None,fx=3,fy=3)]),[1,90])
