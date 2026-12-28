# washed linen: soft rumples and a few sharper creases, 86 mm tile, seamless. R,G slope, B height
import numpy as np
from PIL import Image
N=512
def noise(n,lo,hi,seed,ax=1.0,ay=1.0):
    r=np.random.default_rng(seed); f=np.fft.fft2(r.normal(size=(n,n))); y=np.fft.fftfreq(n)[:,None]*n; x=np.fft.fftfreq(n)[None]*n; d=np.sqrt((x*ax)**2+(y*ay)**2); w=np.exp(-((np.log(np.maximum(d,1e-3))-np.log(np.sqrt(lo*hi)))/(np.log(hi/lo)/2))**2); a=np.real(np.fft.ifft2(f*w)); return a/a.std()
def warp(h,k,seed):
    y,x=np.mgrid[0:N,0:N].astype(float); x=(x+noise(N,1,4,seed)*k)%N; y=(y+noise(N,1,4,seed+1)*k)%N; i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; i1=(i+1)%N; j1=(j+1)%N; i%=N; j%=N
    return h[j,i]*(1-u)*(1-v)+h[j,i1]*u*(1-v)+h[j1,i]*(1-u)*v+h[j1,i1]*u*v
def ridge(h,s): return 1/(1+(h*s)**2)
def mask(seed,b): return np.clip(noise(N,2,6,seed)*.5+b,0,1)
soft=noise(N,3,9,71,1.4,.7)*.9+noise(N,6,16,72,.6,1.5)*.45
c1=warp(ridge(noise(N,2,6,73,1.5,.6),3.0),16,80)*mask(74,.45); c2=warp(ridge(noise(N,4,11,75,.6,1.6),2.6),12,84)*mask(76,.35); c3=ridge(noise(N,10,26,77),1.8)*mask(78,.35)
h=soft*.55+c1*2.2+c2*1.5+c3*.55+noise(N,30,90,79)*.05; h-=h.mean()
gx=(np.roll(h,-1,1)-np.roll(h,1,1)); gy=(np.roll(h,-1,0)-np.roll(h,1,0)); k=1/np.percentile(np.hypot(gx,gy),99.2)
a=np.stack([gx*k,gy*k,np.clip(h/np.abs(h).max()*1.3,-1,1)],-1); Image.fromarray((np.clip(a*.5+.5,0,1)*255+.5).astype(np.uint8)).save('/home/claude/work/site/assets/dcrease.webp',quality=88,method=6)
import os; print(os.path.getsize('/home/claude/work/site/assets/dcrease.webp')//1024,'KB',(gx*k).std(),(gy*k).std())
L=np.clip(.62+(-gx*k*.45+gy*k*.6),0,1); Image.fromarray((np.tile(L,(2,2))*255).astype(np.uint8)).save('/home/claude/work/shots/fin/crease.png')
