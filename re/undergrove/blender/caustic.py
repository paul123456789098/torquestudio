# light through a rippled surface: rays bent by a periodic wave field and counted where they land. tiles in both directions
import numpy as np, cv2, os
N=1024; M=3; rng=np.random.default_rng(11); n=N*M
ax=(np.arange(n)+.5)/n; X,Y=np.meshgrid(ax,ax); gx=np.zeros((n,n),np.float32); gy=np.zeros((n,n),np.float32)
for i in range(46):
    k=rng.integers(-9,10,2); l=np.hypot(*k)
    if l<1.5 or l>9.5: continue
    a=.030/(l**1.25)*rng.uniform(.6,1.3); ph=rng.uniform(0,6.283); q=np.cos(2*np.pi*(k[0]*X+k[1]*Y)+ph).astype(np.float32); gx+=a*q*k[0]; gy+=a*q*k[1]
s=np.sqrt((gx**2+gy**2).mean()); d=.030/s*1.0
px=((X+gx*d)%1)*N-.5; py=((Y+gy*d)%1)*N-.5; ix=np.floor(px).astype(int); iy=np.floor(py).astype(int); fx=px-ix; fy=py-iy; H=np.zeros(N*N)
for dx,dy,w in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): H+=np.bincount((((iy+dy)%N)*N+(ix+dx)%N).ravel(),weights=w.ravel(),minlength=N*N)
H=H.reshape(N,N)/(M*M); T=np.tile(H,(3,3)); T=cv2.GaussianBlur(T.astype(np.float32),(0,0),1.1)[N:2*N,N:2*N]; print(H.mean(),T.max(),np.percentile(T,[5,50,95,99.5]))
a=np.sqrt(np.clip(T/9,0,1)); a=cv2.resize(a,(768,768),interpolation=cv2.INTER_AREA); O='/home/claude/torquestudio/re/undergrove/assets/caustic.webp'; cv2.imwrite(O,(a*255).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]); print(os.path.getsize(O)//1024,'KB'); cv2.imwrite('/home/claude/work/out/ca.jpg',(np.tile(np.minimum(T/3,1),(1,2))*255).astype(np.uint8)[:700])
