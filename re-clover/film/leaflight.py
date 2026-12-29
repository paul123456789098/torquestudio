# where the glass leaf sends the light that comes straight down on it: a direction and a colour for every small piece of the leaf. python3.13 leaflight.py
import numpy as np, zlib, json, cv2
from vein import cavity,wave
L=np.load('data/leaf2.npz'); h=float(L['h']); phi=L['phi'].astype(np.float32)/16000; x0,y0=float(L['x0']),float(L['y0']); ny,nx=phi.shape; X,Y=np.meshgrid(x0+h*np.arange(nx),y0+h*np.arange(ny)); ins=phi>.004
bot=-cavity(X,Y,phi)+.006; top=np.minimum(-.035+wave(X,Y,phi)+.055*np.exp(-np.clip(phi,0,1)/.035),-.004)
def nrm(z): gy,gx=np.gradient(z,h); n=np.stack([-gx,-gy,np.ones_like(gx)],-1); return n/np.linalg.norm(n,axis=-1,keepdims=True)
def refr(d,n,e):
    c=-(d*n).sum(-1,keepdims=True); s=e*e*(1-c*c); ok=s<1; t=np.sqrt(np.maximum(0,1-s)); r=e*d+(e*c-t)*n; rs=(e*c-t)/(e*c+t+1e-9); rp=(e*t-c)/(e*t+c+1e-9); return r,ok[...,0],(1-.5*(rs*rs+rp*rp))[...,0]
bs=np.where(ins,bot,top); N1,N2=nrm(np.where(ins,top,-.035)),nrm(cv2.GaussianBlur(bs.astype(np.float32),(0,0),1.1)); d0=np.zeros((ny,nx,3),np.float32); d0[...,2]=-1
d1,_,t1=refr(d0,N1,1/1.512); th=np.maximum(top-bot,0); d2,ok,t2=refr(d1,N2,1.512); ok&=ins&(d2[...,2]<-.25); ex=d1[...,:2]/-d1[...,2:]*th[...,None]; D=d2[...,:2]/np.maximum(-d2[...,2:],.05); tr=np.where(ok,t1*t2,0)
# two by two
k=2; ny2,nx2=ny//k,nx//k; m=lambda a:a[:ny2*k,:nx2*k].reshape(ny2,k,nx2,k,-1).mean((1,3)); w=m(tr.astype(np.float32))[...,0]; Dm=m(D*tr[...,None])/np.maximum(w,1e-4)[...,None]; Tm=m(th*tr)[...,0]/np.maximum(w,1e-4); w=np.where(w>.3,w,0); Dm[w==0]=0; print('grid',nx2,ny2,'step',h*k,'range of D',np.percentile(np.abs(Dm[w>0]),[50,95,99.8]),'thickness',Tm.max(),'alive',(w>0).mean())
np.savez('/tmp/leafl.npz',D=Dm,T=Tm,w=w,x0=x0+h*(k-1)/2,y0=y0+h*(k-1)/2,h=h*k)
q=np.clip(np.round(Dm*20000),-32700,32700).astype(np.int16); d=np.diff(q.astype(np.int32),axis=1,prepend=0).astype(np.int16); b=d.view(np.uint8).reshape(-1,2).T.tobytes(); u=np.stack([np.clip(w*255,0,255),np.clip(Tm/.8*255,0,255)]).round().astype(np.uint8); u=np.diff(u.astype(np.int16),axis=2,prepend=0).astype(np.uint8)
raw=b+u.tobytes(); z=zlib.compress(raw,9); open('/home/claude/w2/media/leaf.bin','wb').write(z); json.dump(dict(w=nx2,h=ny2,x=round(x0+h*(k-1)/2,5),y=round(y0+h*(k-1)/2,5),s=round(h*k,6)),open('/home/claude/w2/media/leaf.json','w')); print(len(raw)//1024,'KB ->',len(z)//1024,'KB')
