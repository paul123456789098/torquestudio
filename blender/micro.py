"""Tileable micro surface: RG hairline normal, B wipe marks and prints, A fine grain. 1024 px."""
import numpy as np, cv2, sys
rng=np.random.default_rng(7); N=1024
def tile_line(img,p0,p1,val,th):
    for dx in (-N,0,N):
        for dy in (-N,0,N): cv2.line(img,(int((p0[0]+dx)*16),int((p0[1]+dy)*16)),(int((p1[0]+dx)*16),int((p1[1]+dy)*16)),val,th,cv2.LINE_AA,4)
H=np.zeros((N,N),np.float32)
for k in range(1500):
    l=np.zeros((N,N),np.float32) if False else None
    p=rng.uniform(0,N,2); a=rng.normal(0.6,.55) if rng.random()<.7 else rng.uniform(0,np.pi); L=rng.gamma(2.,38.); bend=rng.normal(0,.25); d=np.array([np.cos(a),np.sin(a)]); q=p.copy(); v=float(rng.uniform(.15,1.)**2)
    for s in range(6):
        d2=np.array([np.cos(a+bend*s/6),np.sin(a+bend*s/6)]); r=q+d2*L/6; tile_line(H,q,r,v,1); q=r
H=cv2.GaussianBlur(np.tile(H,(3,3)),(0,0),.7)[N:2*N,N:2*N]
gx=(np.roll(H,-1,1)-np.roll(H,1,1)); gy=(np.roll(H,-1,0)-np.roll(H,1,0)); s=.9
def fnoise(f,octs=5,seed=0,ani=(1,1)):
    r=np.random.default_rng(seed); fy=np.fft.fftfreq(N)[:,None]*N*ani[1]; fx=np.fft.fftfreq(N)[None]*N*ani[0]; k=np.sqrt(fx*fx+fy*fy); A=np.where(k>0,1/np.maximum(k,f)**1.7,0); x=np.fft.ifft2(np.fft.fft2(r.normal(size=(N,N)))*A).real; x=(x-x.min())/(x.max()-x.min()); return x
S=fnoise(3,seed=1); S2=fnoise(10,seed=2,ani=(1,3.2)); sm=np.clip((S-.48)*3.,0,1)*.55+np.clip((S2-.52)*3.,0,1)*.45
# two faint finger prints
def fprint(cx,cy,R,rot):
    y,x=np.mgrid[0:N,0:N].astype(np.float32); x=((x-cx+N/2)%N)-N/2; y=((y-cy+N/2)%N)-N/2; c,s_=np.cos(rot),np.sin(rot); u=x*c+y*s_; v=-x*s_+y*c; v*=.72; r=np.sqrt(u*u+v*v); a=np.arctan2(v,u); ph=(r+7*np.sin(a*2+r*.02)+u*.35)/6.2*2*np.pi; m=np.exp(-(r/R)**4)*(0.5+.5*np.sin(ph)); return m*(fnoise(14,seed=int(cx))>.42)
sm=np.clip(sm+.55*cv2.GaussianBlur(fprint(300,360,86,.5).astype(np.float32),(0,0),1.)+.35*cv2.GaussianBlur(fprint(770,700,74,-.7).astype(np.float32),(0,0),1.),0,1)
g=np.random.default_rng(5).normal(size=(N,N)); g=cv2.GaussianBlur(np.tile(g.astype(np.float32),(3,3)),(0,0),1.1)[N:2*N,N:2*N]; g=(g-g.min())/(g.max()-g.min())
out=np.stack([np.clip(.5+gx*s,0,1),np.clip(.5+gy*s,0,1),sm,g],2); out=(out*255+.5).astype(np.uint8)
cv2.imwrite(sys.argv[1],out[:,:,[2,1,0,3]]); print(out.reshape(-1,4).mean(0),out.reshape(-1,4).std(0))
