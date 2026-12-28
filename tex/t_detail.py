# fine grain of concrete: 0.56 m tile, 1024 px. left half of the sheet: brightness, right half: height
import numpy as np,cv2
from PIL import Image
N=1024; r=np.random.default_rng(17); fy=np.fft.fftfreq(N)[:,None]; fx=np.fft.rfftfreq(N)[None]; f=np.hypot(fx,fy)+1e-9
def band(lo,hi,seed,ax=1.):                 # noise with wavelengths lo..hi px, periodic
    q=np.random.default_rng(seed).standard_normal((N,N)); F=np.fft.rfft2(q); g=np.hypot(fx*ax,fy/ax)+1e-9; w=1/g; m=np.exp(-.5*(np.log(w/np.sqrt(lo*hi))/(np.log(hi/lo)/2.2))**2); a=np.fft.irfft2(F*m,s=(N,N)); return (a/a.std()).astype(np.float32)
def splat(n,r0,r1,seed,soft,shape=1.35,pw=2.2):          # periodic scatter of soft blobs, returns coverage and a random value per blob
    q=np.random.default_rng(seed); cov=np.zeros((N,N),np.float32); val=np.zeros((N,N),np.float32)
    for _ in range(n):
        x,y=q.uniform(0,N,2); R=r0*(r1/r0)**(q.random()**pw); a=q.uniform(0,np.pi); e=q.uniform(1,shape); v=q.uniform(-1,1); k=int(np.ceil(R*e+soft+2)); X,Y=np.meshgrid(np.arange(-k,k+1),np.arange(-k,k+1)); fx_,fy_=x%1,y%1; X=X-fx_; Y=Y-fy_; u=X*np.cos(a)+Y*np.sin(a); w=-X*np.sin(a)+Y*np.cos(a); wob=1+.16*np.sin(3*np.arctan2(w,u)+v*9)+.10*np.sin(5*np.arctan2(w,u)+v*23); d=np.hypot(u/e,w*e)/wob; c=np.clip((R-d)/soft+.5,0,1).astype(np.float32)
        ix=(int(x)+np.arange(-k,k+1))%N; iy=(int(y)+np.arange(-k,k+1))%N; g=np.ix_(iy,ix); val[g]=val[g]*(1-c)+v*c; cov[g]=np.maximum(cov[g],c)
    return cov,val
sand=band(1.8,4.5,1); fine=band(4,11,2); mott=band(14,46,3); blot=band(60,170,4); veil=np.clip(band(40,120,5)*.7+.45,0,1)
st,sv=splat(1500,1.6,7.5,6,1.5,1.45,2.6); po,_=splat(520,.7,3.0,7,.9,1.5,3.0)
A=.23*sand+.24*fine+.20*mott+.20*blot; A+=st*(sv*.95-.10)*(.35+.65*veil); A=A*(1-po)-1.9*po
# faint arcs left by the trowel
ar=np.zeros((N*2,N*2),np.uint8); q=np.random.default_rng(9)
for _ in range(90):
    cx,cy=q.uniform(-N,3*N,2); R=q.uniform(500,1500); a0=q.uniform(0,360); cv2.ellipse(ar,(int(cx),int(cy)),(int(R),int(R*q.uniform(.9,1.1))),0,a0,a0+q.uniform(8,34),int(q.uniform(70,255)),1,cv2.LINE_AA)
ar=ar.astype(np.float32)/255; ar=ar[:N,:N]+ar[N:,:N]+ar[:N,N:]+ar[N:,N:]; ar=np.clip(ar,0,1)*np.clip(band(20,70,10)*.5+.4,0,1); A+=.34*ar
H=.30*sand+.42*fine+.30*mott+.55*st*(sv*.4+.35)*veil-2.6*po-.35*ar
def u8(a,k): a=a-a.mean(); return (np.clip(.5+a*k,0,1)*255+.5).astype(np.uint8)
print('A std',A.std(),'H std',H.std()); a=u8(A,.17); h=u8(H,.15); s=np.hstack([a,h]); Image.fromarray(s).save('/home/claude/og/tex/detail.png')
import io
for qq in (60,70,80,88): b=io.BytesIO(); Image.fromarray(s).save(b,'WEBP',quality=qq,method=6); print(qq,len(b.getvalue())//1024,'KB')
cv2.imwrite('/home/claude/og/out/c.jpg',s[:700],[1,92])
