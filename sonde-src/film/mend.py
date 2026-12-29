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
# the side plates also stood up behind the top edge like two fins: the hall behind them is out of focus, so it is carried on in their place
import cv2
TOP=597; EDGE=(0.,0.,.01,.13)
def fin_mask(z):
    m=(z<40); m[TOP:]=False; m=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0; m[TOP:]=False; return m
def finz(z):
    z=z.copy(); m=z<40; m[TOP:]=False; r=np.median(z[:TOP,40:400],1); z[:TOP][m[:TOP]]=np.broadcast_to(r[:,None],(TOP,z.shape[1]))[m[:TOP]]; return z
def fins(a,z):
    """row by row from the hall on the left of a fin to the hall on its right"""
    m=fin_mask(z); a=a.copy(); H,W=m.shape; n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8))
    for i in range(1,n):
        x,y,w,h=st[i][:4]
        if w*h<400: continue
        r=lab==i; Y=np.arange(y,y+h); x0=np.array([np.argmax(r[k]) for k in Y]); x1=np.array([W-np.argmax(r[k][::-1]) for k in Y]); L=np.stack([a[k,max(0,p-14):p].mean(0) for k,p in zip(Y,x0)]); R=np.stack([a[k,q:q+14].mean(0) for k,q in zip(Y,x1)]); g=lambda v:cv2.GaussianBlur(v.astype(np.float32),(1,0),0,sigmaY=5,borderType=cv2.BORDER_REPLICATE) if False else np.stack([np.convolve(np.pad(v[:,c],12,mode='edge'),np.exp(-np.linspace(-2.4,2.4,25)**2/2)/np.exp(-np.linspace(-2.4,2.4,25)**2/2).sum(),'valid') for c in range(3)],-1); c_=max(0,len(Y)-6); L[c_:]=L[c_-1]; R[c_:]=R[c_-1]; L=g(L); R=g(R); f=a.copy()
        for k,p,q,l,o in zip(Y,x0,x1,L,R): t=np.linspace(0,1,q-p)[:,None]; t=t*t*(3-2*t); f[k,p:q]=l*(1-t)+o*t
        e=cv2.GaussianBlur(cv2.dilate(r.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),2.5); e=np.where(r,1.,e); e[TOP:]=0; b=cv2.GaussianBlur(f,(0,0),3.); b[TOP-10:TOP]=f[TOP-10:TOP]; f=np.where(r[...,None],b,b*.5+a*.5); e=e[...,None]; keep=a[TOP-4:TOP].copy(); a[:]=a*(1-e)+f*e
        for j,c in enumerate(EDGE): a[TOP-4+j]=np.where(r[TOP-4+j][:,None],f[TOP-6]*(1-c)+a[TOP+1]*c,keep[j])
    return a
if __name__=='__main__':
    import sys,cv2; sys.path.insert(0,'/tmp'); from grade import page; c=np.load('/tmp/s/dk.npy').astype(np.float32); m=desk(c); f=np.clip(page(m,2.2,1.1,1.05),0,1); b=(f[...,::-1]*255).astype(np.uint8); cv2.imwrite('/tmp/s/dk.jpg',np.hstack([cv2.resize(b[1130:1560,300:520],None,fx=3,fy=3),cv2.resize(b[1130:1560,2360:2580],None,fx=3,fy=3)]),[1,90])
